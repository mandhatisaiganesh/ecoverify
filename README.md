# EcoVerify

> **Evidence-grounded AI agents for verifying corporate environmental claims.**  
> *"Turn corporate green claims into auditable evidence trails."*

[![Status](https://img.shields.io/badge/Status-Round%201%20%2F%20Pre--development-yellow)](#project-status)
[![Theme](https://img.shields.io/badge/Theme-GreenTech%20%26%20Climate%20Action-22c55e)](#hackathon-disclosure)
[![Hackathon](https://img.shields.io/badge/Hackathon-2nd%20NextGen%202026-blue)](#hackathon-disclosure)
[![License](https://img.shields.io/badge/License-Apache%202.0%20%2F%20MIT-green)](#license)

---

## 📢 Hackathon Notice & Project Status

> ⚠️ **STATUS: Round 1 / Pre-development**
> 
> **EcoVerify is being developed as a new project for the 2nd NextGen Hackathon 2026 (ACM Fremont Chapter × SCRS).**
> Per official hackathon rules prohibiting pre-existing projects, **functional software implementation begins during the official hackathon development period (15–16 August 2026)**.
> Current contents represent architecture definitions, documentation, schemas, and submission specifications.

---

## Executive Overview

Greenwashing misdirects over **$500 billion annually** in green investment capital. When corporations publish unverified environmental claims—such as *"100% net-zero operations"* or *"70% reduced plastic footprint"*—consumers, journalists, and retail investors lack accessible tools to cross-reference marketing language against actual regulatory compliance filings.

**EcoVerify** is an open-source, evidence-grounded AI verification platform. Instead of relying on corporate self-reporting, EcoVerify deploys **seven specialized AI agents** that extract web marketing claims, harvest official government records (EPA ECHO compliance databases, SEC EDGAR 10-K filings, independent news), evaluate source credibility, detect numerical contradictions, and generate a transparent **GreenCheck Report Card** with auditable evidence trails.

---

## The Verification Workflow

```mermaid
flowchart TD
    A[User Enters Claim / URL] --> B[1. Claim Extractor Agent]
    B --> C[2. Evidence Hunter Agent]
    C --> D[3. Source Credibility Evaluator]
    D --> E[4. Contradiction Detector Agent]
    E --> F[5. RAG Reasoner Agent]
    F --> G[6. Trust Scorer Engine]
    G --> H[7. Report Generator Agent]
    H --> I[Visual GreenCheck Report Card]

    subgraph Data Sources
        C1[(EPA ECHO API)]
        C2[(SEC EDGAR API)]
        C3[(NewsAPI Feed)]
    end

    C <--> Data Sources
```

---

## Standardized Verdict Model

Every extracted claim is evaluated against retrieved regulatory context and classified into one of four standardized verdicts:

| Verdict | Indicator | Meaning |
|---------|-----------|---------|
| **`SUPPORTED`** | 🟢 Green | Verified directly by official public regulatory records. |
| **`MISLEADING`** | 🟡 Yellow | Omits negative operational context or uses cherry-picked metrics. |
| **`UNVERIFIED`** | ⚪ Gray | Insufficient public regulatory records exist to confirm or deny. |
| **`CONTRADICTED`** | 🔴 Red | Direct metric or factual conflict with official government records. |

---

## 7-Agent Architecture

EcoVerify avoids single-prompt LLM failures by separating responsibilities across 7 specialized logical agents:

1. **Claim Extractor Agent**: Parses unstructured corporate HTML/text to isolate discrete environmental claims and metrics.
2. **Evidence Hunter Agent**: Queries EPA ECHO, SEC EDGAR, and NewsAPI in parallel; indexes context chunks into ChromaDB.
3. **Source Credibility Evaluator Agent**: Assigns Tier 1–4 authority weights (EPA/SEC = 1.0; PR = 0.2) using domain verification rules.
4. **Contradiction Detector Agent**: Performs deterministic cross-referencing between quantitative claim metrics and retrieved evidence numbers.
5. **RAG Reasoner Agent**: Synthesizes claim veracity constrained strictly to retrieved ChromaDB context chunks (zero memory-based hallucinated citations).
6. **Trust Scorer Engine**: Computes weighted company GreenCheck Trust Score (0–100) and risk levels.
7. **Report Generator Agent**: Formats real-time WebSocket activity feeds, REST payloads, and exportable PDF report cards.

See [`docs/architecture/agent-architecture.md`](docs/architecture/agent-architecture.md) for detailed agent input/output specifications.

---

## Example Verification Case

```
CLAIM: "We achieved 100% net-zero carbon operations across all manufacturing plants in 2025."
COMPANY: Global EcoTextiles Inc.

[1. CLAIM EXTRACTION]  ➔ Extracted: Scope 1 emissions net-zero claim for 2025.
[2. EVIDENCE HARVEST]  ➔ EPA ECHO Record #110043889102 retrieved; SEC 10-K filing retrieved.
[3. CREDIBILITY EVAL] ➔ EPA ECHO (Tier 1, Weight: 1.0); SEC 10-K (Tier 1, Weight: 1.0).
[4. CONTRADICTION]    ➔ EPA Record shows +18% emissions YoY; SEC filing shows zero offsets retired.
[5. RAG REASONING]    ➔ Context directly conflicts with net-zero statement.
[6. TRUST SCORING]    ➔ Claim Score: 0/100 (Contradicted).
[7. REPORT OUTPUT]    ➔ VERDICT: CONTRADICTED 🔴
                         EVIDENCE: EPA ECHO Facility Report #110043889102
```

---

## Technology Stack

- **Frontend**: React 18, Vite, Vanilla CSS (Dark Theme), Lucide Icons, Chart.js.
- **Backend**: Python 3.11+, FastAPI, Uvicorn, Async WebSockets, Pydantic, SlowAPI.
- **AI & RAG**: Google Gemini 2.0 Flash, ChromaDB Vector Store, Async HTTP (`httpx`).
- **Data Sources**: EPA ECHO REST API, SEC EDGAR Search API, NewsAPI.

---

## Responsible AI & Ethics

- **Evidence Grounding**: Reasoning is strictly constrained to retrieved ChromaDB context.
- **Uncertainty Transparency**: Claims lacking public evidence are marked `UNVERIFIED` rather than falsely judged.
- **Non-Defamatory Framing**: Outputs cite objective public records rather than subjective personal accusations.
- **Fallback Disclosure**: Pre-indexed demo datasets explicitly display `DATA SOURCE: PRE-INDEXED DEMONSTRATION CORPUS`.

See [`docs/research/responsible-ai.md`](docs/research/responsible-ai.md) for full principles.

---

## Repository Structure

```
ecoverify/
├── README.md                  # Project overview & index
├── LICENSE                    # License guidelines
├── CONTRIBUTING.md            # Guidelines for contributors
├── CODE_OF_CONDUCT.md         # Community code of conduct
├── SECURITY.md                # Security disclosure policy
├── GOVERNANCE.md              # Decision-making model
├── ROADMAP.md                 # Project timeline & phases
├── CHANGELOG.md               # Version history
├── AUTHORS.md                 # Contributors list
├── .gitignore / .editorconfig # Developer configuration
│
├── docs/                      # Comprehensive Documentation
│   ├── architecture/          # Architecture & Agent Specifications
│   ├── product/               # Product Requirements & User Journeys
│   ├── research/              # Competitive Analysis & Responsible AI
│   ├── decisions/             # Architecture Decision Records (ADRs)
│   └── hackathon/             # Round 1 Submission Proposal & Pitch
│
├── apps/                      # Monorepo Applications (Post-Aug 15)
│   ├── web/                   # React Frontend App
│   └── api/                   # FastAPI Backend Server
│
├── packages/                  # Shared Monorepo Packages
│   ├── ai/                    # LLM Prompt Templates & Embeddings
│   ├── agents/                # Agent Base Interfaces
│   ├── retrieval/             # ChromaDB Vector Store Services
│   ├── verification/          # Trust Scoring Logic
│   └── shared/                # Common Types & Utilities
│
├── data/                      # Schemas & Demonstration Datasets
│   ├── schemas/               # JSON Schema Definitions
│   └── examples/              # Benchmark Demonstration Corpus
│
├── tests/                     # Test Suites (Post-Aug 15)
├── scripts/                   # Utility Scripts & Asset Generator
└── .github/                   # Workflows & Templates
```

---

## Development & Contributing

Contributions are welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

Prior to August 15, 2026, contributions are strictly limited to documentation, architecture refinements, and research schemas.

---

## License

Recommended under Apache License 2.0 / MIT. See [`LICENSE`](LICENSE) for details.

---

## Hackathon Disclosure

EcoVerify is built for the **2nd NextGen Hackathon 2026** organized by ACM Fremont Chapter × SCRS.
Functional application build starts on August 15, 2026.
