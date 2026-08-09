# EcoVerify — 7-Agent Architecture Specification

**Document**: `docs/architecture/agent-architecture.md`  

---

## Agent Specifications Matrix

### 1. Claim Extractor Agent
- **Purpose**: Parse unstructured corporate web text/HTML to isolate discrete environmental claims and quantitative metrics.
- **Inputs**: Raw HTML/text string, company URL.
- **Outputs**: Array of structured claim JSON objects `{ claim_id, text, category, metric, target_year }`.
- **Dependencies**: `BeautifulSoup4`, `google-generativeai`.
- **Failure Handling**: Fall back to user-provided text if web crawling is blocked.
- **Validation**: Pydantic schema validation.
- **Human Oversight**: Extracted raw quotes are displayed alongside claims for user verification.

### 2. Evidence Hunter Agent
- **Purpose**: Harvest public compliance records (EPA ECHO, SEC EDGAR, NewsAPI) and index context in ChromaDB.
- **Inputs**: Array of claim objects from Agent 1.
- **Outputs**: Array of evidence documents embedded in ChromaDB vector store.
- **Dependencies**: `httpx`, `chromadb`, EPA ECHO API, SEC EDGAR Search API, NewsAPI.
- **Failure Handling**: Switch to pre-indexed benchmark corpus if APIs time out.
- **Validation**: HTTP status validation & Cosine similarity check (>0.65 threshold).
- **Human Oversight**: All retrieved document links are exposed directly in the UI.

### 3. Source Credibility Evaluator Agent
- **Purpose**: Assign authoritative tier weights (1.0 to 0.2) based on domain registry and document classification.
- **Inputs**: Retrieved evidence items.
- **Outputs**: Weighted evidence records with authority metadata.
- **Dependencies**: Domain whitelist matching engine.
- **Failure Handling**: Assign Tier 4 (0.2 weight) to unverified external domains.
- **Validation**: Domain regex matching & SSL validation.
- **Human Oversight**: Display credibility tier badges (e.g., `Tier 1: EPA Government Record`).

### 4. Contradiction Detector Agent
- **Purpose**: Perform deterministic cross-referencing between claim metrics and evidence metrics.
- **Inputs**: Claim object + weighted evidence objects.
- **Outputs**: Contradiction record `{ has_contradiction: bool, delta_value, reasoning }`.
- **Dependencies**: Gemini 2.0 Flash Chain-of-Thought prompting, numerical parser.
- **Failure Handling**: If claim is purely qualitative, bypass numerical delta logic.
- **Validation**: Numerical sign check (e.g., claim says -20%, EPA says +18% -> Flagged Contradiction).
- **Human Oversight**: Highlight conflicting numbers in red on the UI.

### 5. RAG Reasoner Agent
- **Purpose**: Synthesize overall claim veracity using context strictly retrieved from ChromaDB.
- **Inputs**: Claim object + evidence chunks + contradiction record.
- **Outputs**: Verdict object `{ verdict: SUPPORTED/MISLEADING/UNVERIFIED/CONTRADICTED, confidence_score }`.
- **Dependencies**: Gemini 2.0 Flash with RAG-grounded prompt constraints.
- **Failure Handling**: Force `UNVERIFIED` verdict if ChromaDB context is empty.
- **Validation**: RAG context match validation.
- **Human Oversight**: Provide full reasoning chain text to end user.

### 6. Trust Scorer Engine
- **Purpose**: Compute weighted company GreenCheck Trust Score (0-100) and risk level.
- **Inputs**: Array of claim verdicts.
- **Outputs**: Company score object `{ trust_score: 0-100, risk_level }`.
- **Dependencies**: Python standard math library.
- **Failure Handling**: Output score 50 (Neutral) if zero claims extracted.
- **Validation**: Mathematical bounds check (`0 <= score <= 100`).
- **Human Oversight**: Break down score by category (emissions, energy, waste).

### 7. Report Generator Agent
- **Purpose**: Stream real-time agent updates via WebSockets and generate PDF report cards.
- **Inputs**: Trust score + claim verdicts + evidence trails + log events.
- **Outputs**: WebSocket JSON stream, REST JSON, PDF artifact.
- **Dependencies**: FastAPI WebSocket Manager, `jinja2`, `weasyprint`.
- **Failure Handling**: Fall back to raw JSON if PDF engine fails.
- **Validation**: PDF rendering validation.
- **Human Oversight**: Downloadable PDF report card for independent archiving.
