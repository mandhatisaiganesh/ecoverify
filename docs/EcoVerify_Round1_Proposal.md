# EcoVerify — Round 1 Proposal

**Project Title**: EcoVerify — Multi-Agent Corporate Environmental Claim Verification Platform  
**Hackathon**: 2nd NextGen Hackathon 2026 (ACM Fremont Chapter × SCRS)  
**Theme**: GreenTech & Climate Action  
**Submission Date**: August 12, 2026  

---

## 1. Title
**EcoVerify**: Autonomous Multi-Agent AI Platform for Corporate Environmental Claim Verification

## 2. One-Line Value Proposition
> *"AI agents that fact-check corporate green claims by cross-referencing web marketing against authoritative government and regulatory compliance databases."*

---

## 3. Problem Statement
Greenwashing—the practice of publishing unsubstantiated or misleading environmental claims—misdirects over **$500 billion annually** in green investment capital and erodes public trust in climate action. 
- **Scale of Misinformation**: More than 1,500 unverified environmental claims appear daily in corporate marketing and ESG disclosures.
- **Regulatory Scrutiny**: The European Commission reported that **53% of corporate green claims** contain vague, misleading, or unfounded assertions.
- **Verification Bottleneck**: Manual ESG auditing costs $50,000 to $100,000 per company and takes months, leaving consumers, journalists, and retail investors with zero accessible tools for rapid claim-by-claim verification.

---

## 4. Why Existing Approaches Fail
Existing solutions fall into three main categories, all lacking consumer-accessible, external claim verification:
1. **Enterprise Carbon Accounting (Persefoni, Watershed, CO2 AI)**: Focus on internal reporting (helping companies measure themselves). They rely on self-reported data and do not audit public statements from the outside.
2. **ESG Risk Ratings (Sustainalytics, RepRisk)**: Produce aggregate financial risk scores ($50K+/year subscriptions) tailored for institutional funds, lacking line-item claim verification or evidence transparency for general public use.
3. **AI Compliance Scanners (Manifest Climate)**: Parse reports for regulatory framework alignment (CSRD/TCFD structure) without cross-checking text assertions against external government databases (like EPA compliance records).

---

## 5. Solution Overview
**EcoVerify** is an open, agentic AI platform that investigates public corporate green claims from the **outside in**. When a user inputs a company name or website URL, EcoVerify deploys **7 specialized AI agents** that extract claims, retrieve external regulatory evidence (EPA ECHO, SEC EDGAR, NewsAPI), evaluate source credibility, detect numerical/logical contradictions, synthesize evidence using RAG reasoning, and publish a visual **GreenCheck Report Card** with transparent evidence trails.

---

## 6. How EcoVerify Works
1. **Search & Extraction**: The user submits a company name or sustainability URL. The system crawls public communications to isolate discrete environmental claims.
2. **Evidence Harvesting**: Agents query official databases (EPA ECHO compliance records, SEC EDGAR 10-K filings, independent news APIs) to gather factual context.
3. **Contradiction Analysis & RAG Reasoning**: Evidence is indexed in ChromaDB. RAG-grounded LLM agents compare claims against retrieved data chunks, identifying numerical discrepancies or omissions.
4. **Report Generation**: EcoVerify renders an interactive GreenCheck Report Card displaying an overall Trust Score (0-100), per-claim verdicts (`SUPPORTED`, `MISLEADING`, `UNVERIFIED`, `CONTRADICTED`), confidence ratings, and clickable source links.

---

## 7. Multi-Agent Architecture

EcoVerify uses a 7-agent pipeline designed to ensure operational separation, determinism, and zero hallucinated citations.

```
┌──────────────────────────────────────────────────────────────────────────┐
│                           7-AGENT PIPELINE                               │
│                                                                          │
│  ┌────────────────────┐      ┌────────────────────┐      ┌────────────┐  │
│  │ 1. Claim Extractor │────► │ 2. Evidence Hunter │────► │ 3. Source  │  │
│  │    Agent           │      │    Agent           │      │Credibility │  │
│  └────────────────────┘      └────────────────────┘      └─────┬──────┘  │
│                                                                │         │
│  ┌────────────────────┐      ┌────────────────────┐      ┌─────▼──────┐  │
│  │ 6. Verification &  │◄──── │ 5. Environmental   │◄──── │ 4. Contrad.│  │
│  │    Scoring Agent   │      │    Reasoning Agent │      │ Detection  │  │
│  └─────────┬──────────┘      └────────────────────┘      └────────────┘  │
│            │                                                             │
│  ┌─────────▼──────────┐                                                  │
│  │ 7. Report Gen.     │                                                  │
│  │    Agent           │                                                  │
│  └────────────────────┘                                                  │
└──────────────────────────────────────────────────────────────────────────┘
```

### Agent Specifications

| Agent | Input | Primary Responsibility | Tools / Data Sources | Output | Validation Method |
|-------|-------|------------------------|----------------------|--------|-------------------|
| **1. Claim Extraction Agent** | Raw HTML/text from company web pages | Identify discrete environmental claims, target metrics, and years | BeautifulSoup, Gemini 2.0 Flash, NLP Few-Shot Prompts | JSON list of structured claims `{claim_id, text, category, metric}` | Pydantic schema validation & entity checking |
| **2. Evidence Retrieval Agent** | Structured claim objects | Query regulatory databases and news feeds; store context in vector DB | EPA ECHO API, SEC EDGAR API, NewsAPI, ChromaDB | Array of evidence chunks `{evidence_id, source_type, content}` | HTTP status checks & Cosine similarity threshold (>0.65) |
| **3. Source Credibility Agent** | Evidence documents | Evaluate authoritative weight based on tier classification | Domain whitelist, tier-weight lookup engine | Weighted evidence objects (Tier 1: EPA/SEC = 1.0; Tier 3: News = 0.6) | Domain regex matching & SSL/registrar verification |
| **4. Contradiction Detection Agent** | Claim + Evidence chunks | Compare quantitative metrics and dates to flag direct conflicts | Gemini 2.0 Flash Chain-of-Thought prompts | Contradiction flags `{has_contradiction, metric_delta}` | Numerical sign/delta verification logic |
| **5. Environmental Reasoning Agent** | Claim + Evidence + Credibility + Contradictions | Synthesize claim veracity using RAG context only; assign verdict | Gemini 2.0 Flash (RAG-constrained prompt) | Verdict `{verdict: SUPPORTED/MISLEADING/UNVERIFIED/CONTRADICTED, confidence}` | RAG context validation; fallback if context < min threshold |
| **6. Verification & Scoring Agent** | Array of claim verdicts | Compute weighted company GreenCheck Trust Score (0-100) | Deterministic scoring algorithm | Score object `{trust_score, risk_level, category_scores}` | Mathematical range verification (0 <= score <= 100) |
| **7. Report Generation Agent** | Score object + Verdicts + Logs | Format UI JSON, stream WebSocket updates, generate PDF | Jinja2, WeasyPrint, WebSocket Manager | Interactive UI state + PDF artifact | Schema completeness check & PDF rendering validation |

### Technical Justification: Multi-Agent Pipeline vs. Single-Prompt LLM
- **Context Integrity**: Large context windows suffer from "lost-in-the-middle" retrieval degradation. Distributing tasks prevents context clutter.
- **Deterministic Tool Control**: API fetching, vector indexing, domain weighting, and mathematical scoring must be executed by code, not LLM guesswork.
- **Zero Hallucinated Citations**: Constraining Agent 5 strictly to retrieved ChromaDB chunks guarantees that every cited link exists.
- **Real-Time UX**: Multi-agent state machine enables real-time progress streaming via WebSockets.

---

## 8. Unique Innovation
1. **Adversarial External Verification**: Operates from the outside using government data (EPA ECHO, SEC filings), unlike self-reporting tools.
2. **Transparent Evidence Trails**: Replaces opaque 3-digit ESG ratings with clickable citations directly to official government records.
3. **Democratized Access**: Provides a free, public web interface for consumers, journalists, and retail investors.

---

## 9. Target Users
- **Conscious Consumers**: Verify product sustainability claims prior to purchase.
- **Investigative Journalists & NGOs**: Research corporate environmental compliance records for reporting.
- **Retail & ESG Investors**: Conduct claim-level due diligence on corporate ESG disclosures.

---

## 10. Expected Impact
- **Redirecting Capital**: Exposing greenwashing helps direct capital toward genuinely sustainable enterprises.
- **Corporate Accountability**: Public evidence trails increase reputational risk for ungrounded marketing claims.
- **Regulatory Alignment**: Supports emerging global standards (EU Green Claims Directive, SEC Climate Rules) with automated verification tools.

---

## 11. Technology Stack
- **Frontend**: React, Vite, Vanilla CSS (Dark Mode Design System), Lucide Icons, Chart.js.
- **Backend**: Python 3.11+, FastAPI, Uvicorn, WebSockets, Pydantic, SlowAPI (Rate Limiting).
- **AI / RAG Layer**: Google Gemini 2.0 Flash (Free Tier), ChromaDB Vector Store, Async HTTP (`httpx`).
- **Database & Storage**: SQLite (Metadata & Analysis Cache), ChromaDB (Vector Embeddings).
- **External Public APIs**: EPA ECHO REST API, SEC EDGAR Full-Text Search API, NewsAPI.

---

## 12. Prototype Development Plan (48-Hour Hackathon Execution)

```
┌──────────────────────────────────────────────────────────────────────────┐
│ DAY 1 (Hours 0-12): FOUNDATION & AGENT PIPELINE                          │
│ • H0-H2: Project setup, database schema init, environment validation     │
│ • H2-H5: Claim Extraction Agent + Evidence Retrieval Agent (EPA/SEC APIs)│
│ • H5-H8: FastAPI backend + WebSocket real-time agent feed                │
│ • H8-H12: Contradiction & Environmental Reasoning Agents + RAG pipeline │
├──────────────────────────────────────────────────────────────────────────┤
│ DAY 2 (Hours 12-24): FRONTEND & POLISH                                   │
│ • H12-H15: Report Generation Agent + React Report Card UI                │
│ • H15-H18: Evidence Trail deep-dive UI + Controlled Benchmark Corpus     │
│ • H18-H21: PDF generation export + UI visual polish                      │
│ • H21-H24: End-to-end testing, pitch rehearsal, deployment verification  │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## 13. Scalability & System Architecture
- **Stateless Agent Execution**: FastAPI endpoints run asynchronously; agent workers scale horizontally.
- **Smart Caching**: Analysis results are cached in SQLite for 24 hours to reduce API call overhead.
- **Graceful Degradation**: If an external API is slow or offline, the system falls back to cached data or marks missing metrics as `UNVERIFIED` without crashing.

---

## 14. Security, Privacy & Compliance
- **Public Data Only**: EcoVerify exclusively analyzes public corporate data—zero Personal Identifiable Information (PII) is collected.
- **API Security**: Keys stored securely in `.env`; CORS restricted to frontend domain; rate limiting via SlowAPI (10 analyses/hour per IP).
- **Non-Defamatory Framing**: Output verdicts represent evidence-backed classifications (`CONTRADICTED BY EPA RECORD #X`), avoiding unsubstantiated personal accusations.

---

## 15. Success Metrics
- **Verification Speed**: Complete 4-claim company audit in under 90 seconds.
- **Citation Precision**: 100% of generated verdicts cite at least one verifiable public record.
- **User Comprehension**: 30-second understanding of company trust rating via visual Report Card.

---

## 16. Future Scope
- **Browser Extension**: Real-time pop-up verification when shopping on e-commerce websites.
- **Bar-Code Product Scanner**: Mobile app for scanning physical product packaging in retail stores.
- **B2B Verification API**: Enterprise API for financial platforms and ESG index funds.

---

*Declared Dependencies & Open Source Libraries: React, Vite, FastAPI, ChromaDB, Google Gemini API, BeautifulSoup4, httpx, WeasyPrint, Chart.js. EcoVerify is a NEW concept designed specifically for the 2nd NextGen Hackathon 2026.*
