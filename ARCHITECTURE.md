# EcoVerify — Technical Architecture & 7-Agent System Specification

**Hackathon**: 2nd NextGen Hackathon 2026 (ACM Fremont Chapter × SCRS)  
**Document**: `ARCHITECTURE.md`  
**Date**: August 9, 2026  

---

## 1. System Overview & Monorepo Architecture

EcoVerify is built as a stateless, event-driven multi-agent platform designed for claim-level environmental verification.

```
┌──────────────────────────────────────────────────────────────────────────┐
│                             FRONTEND LAYER                               │
│                  React 18 + Vite + Vanilla CSS Dark System               │
│     ┌────────────┐   ┌────────────┐   ┌────────────┐   ┌────────────┐    │
│     │ Search Bar │   │ Agent Feed │   │ Report Card│   │ Evidence   │    │
│     │ Component  │   │ Component  │   │ Component  │   │ Deep-Dive  │    │
│     └─────┬──────┘   └─────▲──────┘   └─────▲──────┘   └─────▲──────┘    │
└───────────┼────────────────┼────────────────┼────────────────┼───────────┘
            │                │                │                │
            │ REST HTTP      │ WebSocket Feed │ REST HTTP      │ REST HTTP
            ▼                │                │                │
┌────────────────────────────┴────────────────┴────────────────┴───────────┐
│                             BACKEND LAYER                                │
│                         FastAPI (Python 3.11+)                           │
│  ┌───────────────────────┐  ┌───────────────────────┐  ┌──────────────┐  │
│  │ REST Endpoint Router  │  │ WebSocket Manager     │  │ SlowAPI Rate │  │
│  │ (/api/v1/analyze)     │  │ (/ws/analyze/{id})    │  │ Limiter      │  │
│  └───────────┬───────────┘  └───────────▲───────────┘  └──────────────┘  │
└──────────────┼──────────────────────────┼────────────────────────────────┘
               │                          │
┌──────────────▼──────────────────────────┴────────────────────────────────┐
│                        7-AGENT ORCHESTRATION ENGINE                      │
│                                                                          │
│  ┌───────────────────┐    ┌───────────────────┐    ┌───────────────────┐ │
│  │ 1. Claim Extractor│───►│ 2. Evidence Hunter│───►│ 3. Source Credib. │ │
│  │    Agent          │    │    Agent          │    │    Evaluator      │ │
│  └───────────────────┘    └───────────────────┘    └─────────┬─────────┘ │
│                                                              │           │
│  ┌───────────────────┐    ┌───────────────────┐    ┌─────────▼─────────┐ │
│  │ 6. Trust Scoring  │◄───│ 5. RAG Reasoner   │◄───│ 4. Contradiction  │ │
│  │    Engine         │    │    Agent          │    │    Detector       │ │
│  └─────────┬─────────┘    └───────────────────┘    └───────────────────┘ │
│            │                                                             │
│  ┌─────────▼─────────┐                                                   │
│  │ 7. Report Gener.  │                                                   │
│  │    Agent          │                                                   │
│  └───────────────────┘                                                   │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Formal 7-Agent Functional Specifications

### Agent 1: Claim Extractor Agent
- **Purpose**: Parse unstructured corporate HTML/text to isolate discrete, verifiable environmental assertions.
- **Input**: Raw text / HTML from company websites, ESG portals, or press releases.
- **Processing**: HTML parsing, sentence boundary detection, NLP entity & metric extraction via Gemini 2.0 Flash few-shot prompts.
- **Output**: JSON list of structured claim objects:
  `{ claim_id, company_name, claim_text, category, metric_value, target_year, raw_quote, source_url }`
- **Validation**: Pydantic schema validation; check that extracted claim contains an environmental entity or metric.
- **Failure Mode**: If web page is anti-scraping protected, fall back to parsing user-submitted claim text directly.
- **Dependencies**: `BeautifulSoup4`, `lxml`, `google-generativeai`.

### Agent 2: Evidence Hunter Agent
- **Purpose**: Query official regulatory compliance databases and news APIs in parallel to retrieve relevant evidence documents.
- **Input**: Array of structured claim objects from Agent 1.
- **Processing**: Query construction for EPA ECHO (by company/facility name), SEC EDGAR (full-text search), and NewsAPI; chunking & embedding document snippets into ChromaDB.
- **Output**: Array of raw evidence objects indexed in ChromaDB vector store:
  `{ evidence_id, claim_id, source_type, source_url, title, content_snippet, relevance_score }`
- **Validation**: HTTP response status validation; cosine similarity check (>0.65 threshold) in ChromaDB embeddings.
- **Failure Mode**: If external APIs experience throttling, fall back to local benchmark evidence corpus (`data/examples/demo_corpus.json`).
- **Dependencies**: `httpx` async client, `chromadb`, EPA ECHO REST API, SEC EDGAR Search API.

### Agent 3: Source Credibility Evaluator Agent
- **Purpose**: Assign authoritative tier weights (1.0 to 0.2) to each retrieved evidence item based on origin domain and document type.
- **Input**: Array of raw evidence objects from Agent 2.
- **Processing**: Domain regex matching against an authoritative whitelist (Tier 1: Government EPA/SEC = 1.0; Tier 2: Statutory Corporate Filings = 0.9; Tier 3: Independent News = 0.6; Tier 4: Unverified PR = 0.2).
- **Output**: Weighted evidence objects with credibility metadata:
  `{ evidence_id, credibility_tier, tier_weight: 0.2-1.0, is_verified_domain: bool }`
- **Validation**: Domain registrar and SSL certificate status lookup rules.
- **Failure Mode**: Default unlisted domains to Tier 4 (0.2 weight).
- **Dependencies**: Custom domain matcher module, Python `urllib.parse`.

### Agent 4: Contradiction Detector Agent
- **Purpose**: Perform deterministic cross-referencing between quantitative claim metrics and retrieved evidence numbers to flag numerical or logical conflicts.
- **Input**: Claim object + weighted evidence objects.
- **Processing**: Metric delta computation, date timeline alignment, Gemini 2.0 Flash Chain-of-Thought contradiction prompting.
- **Output**: Contradiction record:
  `{ claim_id, has_contradiction: bool, contradiction_type: "metric_conflict" | "timeline_mismatch" | "none", delta_value, reasoning_snippet }`
- **Validation**: Deterministic numerical sign checking (e.g., claim says -20%, EPA data shows +18% -> Flagged Contradiction).
- **Failure Mode**: If metrics are purely qualitative, pass evidence to Agent 5 without numerical delta.
- **Dependencies**: `google-generativeai`, custom numerical parser.

### Agent 5: RAG Reasoner Agent
- **Purpose**: Synthesize overall claim veracity using context strictly retrieved from ChromaDB, outputting a standardized verdict and confidence score.
- **Input**: Claim object + weighted evidence + contradiction records.
- **Processing**: Prompt execution constrained strictly to retrieved ChromaDB context chunks; classification into `SUPPORTED`, `MISLEADING`, `UNVERIFIED`, or `CONTRADICTED`.
- **Output**: Verdict object:
  `{ claim_id, verdict: "SUPPORTED"|"MISLEADING"|"UNVERIFIED"|"CONTRADICTED", confidence_score: 0.0-1.0, reasoning_chain, primary_citation_url }`
- **Validation**: Context presence check; if retrieved evidence is empty, force verdict to `UNVERIFIED` (Confidence <= 0.40).
- **Failure Mode**: Never guess or use internal LLM pre-trained memory.
- **Dependencies**: `google-generativeai`, `chromadb`.

### Agent 6: Trust Scorer Engine
- **Purpose**: Aggregate individual claim verdicts into a company-level GreenCheck Trust Score (0-100) and overall risk level.
- **Input**: Array of verdict objects for the target company.
- **Processing**: Weighted mathematical formula:
  `Trust Score = 100 * Σ(Verdict_Weight * Credibility_Weight * Confidence) / Total_Claims`
  where `SUPPORTED=1.0`, `MISLEADING=0.4`, `UNVERIFIED=0.5`, `CONTRADICTED=0.0`.
- **Output**: Score object:
  `{ overall_trust_score: 0-100, risk_level: "LOW"|"MODERATE"|"HIGH"|"CRITICAL", category_scores: { emissions, energy, waste }, data_coverage_percent }`
- **Validation**: Mathematical bounds check (`0 <= overall_trust_score <= 100`).
- **Failure Mode**: Deterministic fallback to 50 if zero claims are extracted.
- **Dependencies**: Standard Python math module.

### Agent 7: Report Generator Agent
- **Purpose**: Format structured verification data into interactive WebSocket streams, REST JSON, and exportable PDF artifacts.
- **Input**: Company score object + claim verdicts + evidence trails + log events.
- **Processing**: WebSockets event streaming, Jinja2 HTML rendering, WeasyPrint PDF binary generation.
- **Output**: UI State payloads + downloadable `GreenCheck_Report.pdf` artifact.
- **Validation**: Output schema completeness check; PDF layout rendering check.
- **Failure Mode**: Fall back to raw JSON output if PDF rendering engine encounters missing fonts.
- **Dependencies**: `jinja2`, `weasyprint`, FastAPI WebSocket Manager.

---

## 3. Technical Justification: Multi-Agent Pipeline vs. Single-Prompt LLM

```
┌──────────────────────────────────────────────────────────────────────────┐
│ WHY 7 SPECIALIZED AGENTS BEAT A SINGLE LLM PROMPT                        │
├───────────────────────────────────┬──────────────────────────────────────┤
│ Single-Prompt LLM Approach        │ EcoVerify 7-Agent Architecture       │
├───────────────────────────────────┼──────────────────────────────────────┤
│ ❌ Hallucinates fake URLs/sources │ ✅ Constrained strictly to ChromaDB  │
│ ❌ Context window clutter         │ ✅ Isolated task-specific contexts   │
│ ❌ Non-deterministic math scoring │ ✅ Deterministic Python code math    │
│ ❌ All-or-nothing timeout risk    │ ✅ Graceful per-agent degradation    │
│ ❌ Static opaque UI loading state │ ✅ Real-time agent activity feed     │
└───────────────────────────────────┴──────────────────────────────────────┘
```
