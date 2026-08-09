# EcoVerify — Round 1 Concept Proposal

## AI Agents That Fact-Check Corporate Green Claims

**Team**: [Team Name] | **Theme**: GreenTech & Climate Action
**Hackathon**: 2nd NextGen Hackathon 2026 — ACM Fremont Chapter × SCRS

---

## 1. Project Title

**EcoVerify** — AI-Powered Corporate Greenwashing Detection & Verification Platform

## 2. Tagline

> *"AI agents that fact-check what corporations won't — turning greenwashing opacity into evidence-backed transparency."*

## 3. Theme

**GreenTech & Climate Action** — Combating greenwashing to redirect capital toward genuine sustainability efforts.

---

## 4. Executive Summary

Greenwashing — the practice of making misleading environmental claims — misdirects over **$500 billion annually** in green investment capital and erodes consumer trust in genuine sustainability efforts. Despite the EU Green Claims Directive and SEC climate disclosure rules, consumers and investors have no accessible way to independently verify corporate environmental promises.

**EcoVerify** is an agentic AI platform that autonomously investigates corporate sustainability claims by deploying specialized AI agents to: (1) extract green claims from company communications, (2) cross-reference them against authoritative public data sources (EPA compliance records, SEC filings, independent reporting), (3) evaluate claim veracity using evidence-based reasoning, and (4) generate a transparent **GreenCheck Report Card** with trust scores and evidence trails.

Unlike enterprise ESG tools that rely on voluntary self-reporting, EcoVerify performs **external, adversarial verification** — checking claims from the outside, not the inside.

---

## 5. Problem Statement

### The Greenwashing Crisis

- **1,500+ unverified** environmental claims appear in corporate communications daily
- **$500B+/year** in investment capital is misdirected toward greenwashed companies
- **53% of green claims** in the EU were found to be vague, misleading, or unfounded (EU Commission, 2024)
- **Zero consumer-accessible tools** exist for independently verifying specific corporate claims
- **Manual ESG audits** cost $50,000+ and take months to complete

### The Verification Gap

Existing ESG tools are designed for companies measuring their **own** footprint. No tool enables consumers or investors to fact-check claims from the **outside** — creating an accountability gap that allows greenwashing to persist unchecked.

---

## 6. Why This Problem Matters

| Stakeholder | Impact of Greenwashing |
|------------|----------------------|
| **Consumers** | Pay premium prices for falsely "green" products; lose trust in genuine sustainable brands |
| **Investors** | $500B+/year misdirected to non-sustainable companies; portfolio ESG risk |
| **Genuine Green Companies** | Lose market share to cheaper greenwashers; undermined competitive advantage |
| **Planet** | Delayed real climate action; false sense of progress |
| **Regulators** | EU Green Claims Directive enforcement begins 2026; need verification tools |

Greenwashing isn't just a marketing problem — it's a **climate action bottleneck**. When consumers can't distinguish real sustainability from marketing spin, capital flows to the wrong places, and genuine climate solutions are starved of resources.

---

## 7. Existing Solutions & Their Limitations

| Solution | What It Does | Critical Limitation |
|---------|-------------|-------------------|
| **CO2 AI** (BCG) | Enterprise carbon footprint measurement | Self-reporting tool — companies measure themselves |
| **Watershed** | Carbon management platform | Voluntary disclosure — no external verification |
| **Sustainalytics** | ESG ratings for investors | Manual analysis; $100K+/year; opaque methodology |
| **RepRisk** | ESG risk intelligence via news | News-based, not claim-specific verification |
| **CDP** | Environmental disclosure platform | Voluntary participation — companies opt in |
| **Climate TRACE** | Global emissions tracking | Tracks aggregate emissions, not specific company claims |

**Critical Gap**: Every existing solution relies on companies voluntarily providing or disclosing data. None perform autonomous, external verification of specific claims against independent evidence.

---

## 8. Proposed Solution

### EcoVerify: A Multi-Agent AI Verification System

EcoVerify deploys **four specialized AI agents** that work in coordination to investigate corporate sustainability claims:

```
┌─────────────────────────────────────────────────────┐
│                    USER INPUT                       │
│              "Verify: Company X"                    │
└──────────────────────┬──────────────────────────────┘
                       │
         ┌─────────────▼──────────────┐
         │   🔍 CLAIM EXTRACTOR AGENT │
         │   Scans company website,   │
         │   sustainability reports,  │
         │   press releases for       │
         │   environmental claims     │
         └─────────────┬──────────────┘
                       │
         ┌─────────────▼──────────────┐
         │   📊 EVIDENCE INVESTIGATOR │
         │   Cross-references claims  │
         │   against EPA ECHO, SEC    │
         │   EDGAR, news sources,     │
         │   emissions databases      │
         └─────────────┬──────────────┘
                       │
         ┌─────────────▼──────────────┐
         │   🧠 ANALYSIS AGENT       │
         │   Evaluates claim vs.      │
         │   evidence using LLM       │
         │   reasoning chains with    │
         │   confidence scoring       │
         └─────────────┬──────────────┘
                       │
         ┌─────────────▼──────────────┐
         │   📋 REPORT GENERATOR      │
         │   Creates GreenCheck       │
         │   Report Card with trust   │
         │   scores & evidence trail  │
         └────────────────────────────┘
```

---

## 9. How It Works

### Step 1 — Claim Extraction
User enters a company name. The Claim Extractor Agent crawls the company's website, sustainability reports, and press releases to identify specific environmental claims (e.g., "carbon neutral by 2030," "100% recycled packaging," "net zero supply chain").

### Step 2 — Evidence Gathering
For each extracted claim, the Evidence Investigator Agent queries authoritative public databases:
- **EPA ECHO**: Environmental compliance records, violations, emissions data
- **SEC EDGAR**: Mandatory corporate filings and climate risk disclosures
- **News API**: Independent reporting, investigations, lawsuits
- **Open Emissions Data**: Publicly available carbon/pollution datasets

### Step 3 — Evidence-Based Analysis
The Analysis Agent uses retrieval-augmented generation (RAG) to compare each claim against retrieved evidence. It produces:
- A **veracity assessment** (Verified / Partially Verified / Contradicted / Insufficient Data)
- A **confidence score** (0-100%) based on evidence quality and coverage
- A **reasoning chain** explaining the assessment logic

### Step 4 — Report Card Generation
The Report Generator synthesizes findings into a visual **GreenCheck Report Card** featuring:
- Overall Trust Score (0-100)
- Individual claim assessments with evidence links
- Data coverage indicator (which sources contributed)
- Clickable evidence trail for transparency

---

## 10. Core Innovation / USP

### What makes EcoVerify fundamentally different:

1. **External adversarial verification** — not self-reporting. We check FROM THE OUTSIDE.
2. **Autonomous agentic investigation** — AI agents independently research, not just process user-provided documents.
3. **Claim-specific, evidence-linked** — verifies SPECIFIC claims with SPECIFIC evidence, not generic ESG scores.
4. **Consumer-accessible** — free for end users, not $50K enterprise software.
5. **Transparent evidence trails** — every score is explainable and independently verifiable.

---

## 11. Key Features

| Feature | Description |
|---------|-------------|
| **Multi-Agent Pipeline** | Four specialized agents working in coordination for comprehensive analysis |
| **Real-Time Agent Feed** | Watch agents work in real-time — see what they're finding as they investigate |
| **GreenCheck Report Card** | Visual trust score with per-claim breakdown |
| **Evidence Trail** | Every finding links to its source — full transparency |
| **Confidence Levels** | Clear indicators: Verified / Partially Verified / Contradicted / Insufficient Data |
| **Data Gap Transparency** | System explicitly shows what it CANNOT verify |
| **Company Comparison** | Side-by-side verification of two companies |
| **PDF Export** | Downloadable report for sharing/archiving |

---

## 12. Target Users

| User Segment | Use Case | Frequency |
|-------------|----------|-----------|
| **Conscious Consumers** | Verify product/brand green claims before purchasing | Weekly |
| **ESG Investors** | Due diligence on portfolio companies' environmental claims | Daily |
| **Investigative Journalists** | Research tool for greenwashing exposés | Per investigation |
| **Sustainability Researchers** | Systematic analysis of corporate environmental communications | Ongoing |
| **NGOs/Watchdog Orgs** | Monitoring corporate accountability | Continuous |
| **Students/Educators** | Learning about corporate sustainability and critical analysis | As needed |

---

## 13. User Journey

```
┌────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│  LAND  │───▶│  SEARCH  │───▶│  WATCH   │───▶│  REVIEW  │───▶│  SHARE   │
│  PAGE  │    │ Company  │    │ Agents   │    │ Report   │    │ Report   │
│        │    │ Name     │    │ Work     │    │ Card     │    │ Card     │
└────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘
  5 sec        10 sec         60-90 sec        Explore          Action
```

1. **Land**: User arrives at EcoVerify → sees clean hero section with search bar
2. **Search**: Types company name → clicks "Verify"
3. **Watch**: Sees real-time agent feed showing investigation progress
4. **Review**: Report Card appears with trust score, per-claim analysis, evidence links
5. **Share**: Downloads PDF or shares report card link

---

## 14. AI/ML Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      ORCHESTRATOR                           │
│            (Agent Coordination & State Management)          │
├──────────┬──────────┬──────────────┬───────────────────────┤
│  Claim   │ Evidence │  Analysis    │  Report               │
│ Extractor│ Investi- │  Agent       │  Generator            │
│  Agent   │  gator   │              │                       │
├──────────┼──────────┼──────────────┼───────────────────────┤
│ Web      │ EPA ECHO │ RAG Engine   │ Template              │
│ Scraper  │ SEC API  │ + LLM        │ Engine                │
│ + NLP    │ News API │ Reasoning    │ + Scoring             │
└──────────┴──────────┴──────────────┴───────────────────────┘
                          │
                ┌─────────▼──────────┐
                │    Vector Store    │
                │  (Evidence Index)  │
                └────────────────────┘
```

### AI Components:
- **LLM**: Google Gemini 2.0 Flash (free tier) — claim extraction, evidence analysis, report generation
- **RAG**: ChromaDB vector store indexing retrieved evidence for grounded reasoning
- **NLP**: Claim classification and entity extraction from unstructured corporate text
- **Agentic Framework**: Custom lightweight agent orchestrator (or LangGraph)
- **Confidence Scoring**: Multi-factor scoring based on evidence quality, source count, and consistency

---

## 15. System Architecture

See [ARCHITECTURE.md](file:///Users/mandhatisaiganesh/.gemini/antigravity-ide/scratch/ecoverify/ARCHITECTURE.md) for detailed production-style architecture.

---

## 16. Technology Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| **Frontend** | React + Vite | Fast, modern, component-based |
| **Styling** | Vanilla CSS | Full control, no dependency overhead |
| **Backend** | FastAPI (Python) | Async, fast, great for AI workloads |
| **AI/LLM** | Google Gemini 2.0 Flash | Free tier, strong reasoning, fast |
| **Agent Framework** | Custom / LangGraph | Lightweight multi-agent orchestration |
| **Vector Store** | ChromaDB | Lightweight, embeddable, free |
| **Database** | SQLite (MVP) → PostgreSQL | Zero-config for hackathon |
| **Web Scraping** | BeautifulSoup + httpx | Reliable, lightweight |
| **APIs** | EPA ECHO, SEC EDGAR, NewsAPI | Free, authoritative data sources |
| **Deployment** | Vercel (FE) + Railway (BE) | Free tier, instant deploy |

---

## 17. Data Sources / APIs

| Source | Data Available | Access | Cost |
|--------|---------------|--------|------|
| **EPA ECHO** | Facility compliance, violations, emissions, inspections | REST API | Free |
| **SEC EDGAR** | Corporate filings, 10-K, sustainability disclosures | REST API | Free |
| **NewsAPI** | News articles, investigations, press coverage | REST API | Free (100 req/day) |
| **Company Websites** | Sustainability pages, press releases, annual reports | Web scraping | Free |
| **Google Gemini** | LLM reasoning, text analysis, generation | API | Free tier (15 RPM) |

---

## 18. Security & Privacy

- **No personal data collected** — we analyze publicly available corporate data only
- **Stateless sessions** — user queries not persisted beyond the session
- **API keys secured** in environment variables, never exposed to frontend
- **LLM data policy** — no corporate data used for model training (Gemini API terms)
- **Rate limiting** — prevents abuse and API exhaustion
- **CORS configured** — frontend-backend communication secured
- **Input sanitization** — prevents injection attacks in company name search

---

## 19. Expected Impact

| Metric | Target |
|--------|--------|
| **Claims verified** | 1,000+ company claims analyzed within first month of launch |
| **User awareness** | Expose greenwashing patterns to 10,000+ consumers in year 1 |
| **Capital impact** | Influence even 0.1% of ESG investment decisions = $500M redirected |
| **Regulatory support** | Provide evidence tools for EU Green Claims Directive enforcement |
| **Corporate accountability** | Create public pressure for transparency via shareable report cards |

---

## 20. Success Metrics

| Metric | MVP Target | 6-Month Target |
|--------|-----------|----------------|
| Companies analyzed | 50 | 5,000 |
| Analysis accuracy (verified claims) | 80%+ | 90%+ |
| Average analysis time | <120 sec | <60 sec |
| User satisfaction score | 4.0/5.0 | 4.5/5.0 |
| Report cards shared | 100 | 10,000 |

---

## 21. Scalability

```
MVP (Hackathon)          →  Beta (Month 1-3)        →  Scale (Month 4-12)
─────────────────────────────────────────────────────────────────────────
Single-server             →  Containerized           →  Kubernetes
SQLite                    →  PostgreSQL               →  Managed DB
Free API tiers            →  Paid API tiers           →  Custom data pipeline
Manual analysis           →  Automated monitoring     →  Real-time alerts
Web app only              →  + Browser extension      →  + API platform
Consumer only             →  + Journalist tools       →  + B2B ESG API
```

---

## 22. Future Scope

1. **Browser Extension**: Detect and verify green claims while browsing any website
2. **Product Scanner**: Scan product barcodes to verify packaging environmental claims
3. **Real-Time Monitoring**: Alert users when companies change or remove claims
4. **Supply Chain Analysis**: Extend verification to upstream supplier claims
5. **Multi-Language**: Support for EU, Asian, and Latin American markets
6. **API Platform**: Enable ESG platforms to integrate EcoVerify verification
7. **Claim Database**: Build world's largest verified corporate environmental claims database

---

## 23. 2-Day Development Plan

### Day 1 (Hours 0–12): Foundation & Core Pipeline

| Time | Task | Owner |
|------|------|-------|
| 0–2h | Project setup, API key verification, boilerplate | Full team |
| 2–5h | Claim Extractor Agent + web scraping pipeline | AI Engineer |
| 2–5h | Frontend: Landing page, search bar, real-time feed UI | Frontend Dev |
| 5–8h | Evidence Investigator Agent + EPA/SEC API integration | AI Engineer |
| 5–8h | Backend: FastAPI endpoints, WebSocket for real-time updates | Backend Dev |
| 8–10h | Analysis Agent with RAG + LLM reasoning chain | AI Engineer |
| 8–10h | Frontend: Report Card component, evidence display | Frontend Dev |
| 10–12h | End-to-end integration test with 3 real companies | Full team |

### Day 2 (Hours 12–24): Polish & Demo Prep

| Time | Task | Owner |
|------|------|-------|
| 12–15h | Report Generator Agent + PDF export | AI Engineer |
| 12–15h | UI polish: animations, responsive design, loading states | Frontend Dev |
| 15–18h | Company comparison feature, error handling | Backend + Frontend |
| 18–20h | Demo data preparation: select 5 compelling company examples | Full team |
| 20–22h | Pitch rehearsal (5+ run-throughs), timing optimization | Full team |
| 22–24h | Final testing, bug fixes, deployment verification | Full team |

---

## 24. Team Responsibilities

| Role | Responsibilities |
|------|-----------------|
| **AI/ML Engineer** (Lead) | Agent architecture, LLM integration, RAG pipeline, prompt engineering |
| **Backend Developer** | FastAPI server, API integrations, WebSocket, database, deployment |
| **Frontend Developer** | React UI, real-time feed, report card visualization, responsive design |
| **Product/Pitch Lead** | Demo preparation, pitch script, slide deck, Q&A preparation |

---

## 25. Risks & Mitigations

| Risk | Probability | Impact | Mitigation |
|------|:-:|:-:|-----------|
| LLM hallucination on claim analysis | Medium | High | RAG grounding + confidence scores + evidence-only conclusions |
| EPA/SEC API rate limits or downtime | Low | High | Cache responses + fallback to pre-loaded sample data for demo |
| Company websites block scraping | Medium | Medium | Rotate user agents + fallback to cached sustainability reports |
| Analysis takes too long (>2 min) | Medium | Medium | Parallel agent execution + progress indicators + timeout handling |
| Free API tier limits hit during demo | Low | High | Pre-cache demo company data + have backup examples ready |
| Complex claim language confuses extraction | Medium | Low | Prompt engineering + few-shot examples in claim extractor |

---

## 26. Open-Source Components Declaration

| Component | License | Purpose |
|-----------|---------|---------|
| React | MIT | Frontend framework |
| Vite | MIT | Frontend build tool |
| FastAPI | MIT | Backend framework |
| ChromaDB | Apache 2.0 | Vector store for RAG |
| BeautifulSoup4 | MIT | Web scraping |
| httpx | BSD | Async HTTP client |
| LangGraph | MIT | Agent orchestration (if used) |
| Google Gemini API | Google API Terms | LLM reasoning |
| Chart.js | MIT | Data visualization |

---

## 27. Final Competitive Advantage

EcoVerify occupies a **unique position** in the market:

```
                    EXTERNAL VERIFICATION
                           ▲
                           │
                    ┌──────┼──────┐
                    │  EcoVerify  │  ← Only player here
                    │  (Consumer) │
                    └──────┼──────┘
                           │
    CONSUMER ◄─────────────┼──────────────► ENTERPRISE
    ACCESSIBLE             │               ($50K+/year)
                           │
                    ┌──────┼──────┐
                    │  CO2 AI     │
                    │  Watershed  │
                    │  CDP        │
                    └─────────────┘
                    SELF-REPORTING
```

**No existing tool is both consumer-accessible AND performs external verification.**

EcoVerify doesn't just fill a gap — it creates an entirely new category: **Consumer Greenwashing Intelligence**.

---

*Built with ♻️ for the 2nd NextGen Hackathon 2026*
*ACM Fremont Chapter × Soft Computing Research Society*
