# EcoVerify — System Architecture Specification

**Document**: `docs/architecture/system-architecture.md`  
**Status**: Architecture Design (Pre-development)  

---

## 1. System Overview

EcoVerify is a decoupled, event-driven multi-agent platform designed for claim-level environmental verification.

```mermaid
graph TD
    Client[React + Vite Web App] -->|HTTP REST / WS| API[FastAPI Backend Server]
    API -->|Orchestrates| Pipeline[7-Agent Pipeline Engine]
    
    subgraph Agents
        A1[1. Claim Extractor Agent]
        A2[2. Evidence Hunter Agent]
        A3[3. Source Credibility Evaluator]
        A4[4. Contradiction Detector Agent]
        A5[5. RAG Reasoner Agent]
        A6[6. Trust Scorer Engine]
        A7[7. Report Generator Agent]
    end

    Pipeline --> A1 --> A2 --> A3 --> A4 --> A5 --> A6 --> A7

    A2 <-->|Embeddings / Retrieval| VectorDB[(ChromaDB Vector Store)]
    A2 <-->|External REST| EPA[EPA ECHO API]
    A2 <-->|External REST| SEC[SEC EDGAR API]
    A2 <-->|External REST| News[NewsAPI]

    A7 -->|State Streaming| WS[WebSocket Manager] --> Client
    A7 -->|PDF Artifact| Storage[(Report Cache)]
```

---

## 2. Component Specifications

### 2.1 Web Application (`apps/web`)
- **Technology**: React 18, Vite, Vanilla CSS.
- **Responsibilities**: User input handling, real-time agent activity feed via WebSockets, rendering interactive GreenCheck Report Cards, side-by-side claim/evidence deep dives.

### 2.2 API Server (`apps/api`)
- **Technology**: FastAPI, Uvicorn, SlowAPI, WebSockets.
- **Responsibilities**: Request validation, rate limiting (10 requests/hour per IP), WebSocket session lifecycle management, async background task spawning for agent execution.

### 2.3 Vector Database (`packages/retrieval`)
- **Technology**: ChromaDB (local embedded mode).
- **Responsibilities**: Vector embedding storage for retrieved EPA, SEC, and news documents; cosine similarity search for RAG reasoning context.

---

## 3. Interfaces & API Contracts

### REST Request: `POST /api/v1/analyze`
```json
{
  "company_name": "Global EcoTextiles Inc.",
  "company_url": "https://globalecotextiles-demo.com/sustainability"
}
```

### WebSocket Event Stream: `WS /ws/analyze/{analysis_id}`
```json
{
  "event_type": "agent_state_update",
  "agent_id": "evidence_hunter",
  "status": "querying_epa_echo",
  "message": "Querying EPA ECHO Facility Compliance Records...",
  "timestamp": "2026-08-15T10:00:15Z"
}
```

---

## 4. Failure Modes & Graceful Degradation

| Layer | Potential Failure | Degradation Strategy |
|-------|-------------------|----------------------|
| **External APIs** | EPA/SEC API throttling (429) | Automatic fallback to local benchmark corpus (`data/examples/demo_corpus.json`) + UI badge `DATA SOURCE: PRE-INDEXED DEMONSTRATION CORPUS`. |
| **Web Scraper** | Target URL blocks scraping | Fallback to user-entered claim text processing. |
| **Vector DB** | ChromaDB retrieval empty | Agent 5 outputs `UNVERIFIED` verdict (Confidence: 0%) rather than guessing. |
| **PDF Renderer** | WeasyPrint font dependency error | Fallback to raw JSON & printable HTML output. |

---

## 5. Security & Isolation Boundaries

- **Input Sanitization**: Pydantic schema validation on all inputs before vector embedding.
- **Stateless Execution**: User search queries are not retained in global memory.
- **Prompt Injection Defense**: Scraped text is sanitized and tagged as unverified external content prior to LLM insertion.

---

## 6. Observability & Scalability Plan

- **Observability**: Structured JSON logging via Python `logging` module tracking agent execution duration and API response status codes.
- **Scalability**: Stateless FastAPI containerization allowing horizontal scaling across container pods; SQLite analysis result caching for 24 hours.
