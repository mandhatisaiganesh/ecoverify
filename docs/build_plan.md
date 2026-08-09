# EcoVerify — Build Plan & Technical Readiness

## Pre-Hackathon Setup (Aug 9–14)

### 1. API Key Acquisition

| API | Sign Up URL | Free Tier Limits | Priority |
|-----|------------|-----------------|----------|
| **Google Gemini** | https://aistudio.google.com/apikey | 15 RPM, 1M tokens/day | 🔴 Critical |
| **NewsAPI** | https://newsapi.org/register | 100 requests/day | 🔴 Critical |
| **EPA ECHO** | https://echo.epa.gov/tools/web-services | Unlimited (public) | 🟢 No key needed |
| **SEC EDGAR** | https://www.sec.gov/edgar/sec-api-documentation | Unlimited (public, header-based) | 🟢 Email header only |

### 2. Environment Setup Commands

```bash
# Clone the project (after hackathon starts)
mkdir ecoverify && cd ecoverify

# Backend setup
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn httpx beautifulsoup4 chromadb \
  google-generativeai python-dotenv pydantic slowapi \
  websockets jinja2 weasyprint lxml

# Frontend setup
npm create vite@latest frontend -- --template react
cd frontend
npm install
npm install chart.js react-chartjs-2 lucide-react
cd ..
```

### 3. Environment Variables (.env)

```env
# LLM
GEMINI_API_KEY=your_gemini_api_key_here

# External APIs
NEWS_API_KEY=your_newsapi_key_here
SEC_EDGAR_USER_AGENT=YourName your@email.com

# App Config
APP_ENV=development
APP_PORT=8000
FRONTEND_URL=http://localhost:5173

# Rate Limiting
RATE_LIMIT_PER_HOUR=10

# Caching
CACHE_TTL_HOURS=24
```

---

## Dependencies

### Backend (requirements.txt)
```
fastapi==0.115.0
uvicorn[standard]==0.30.0
httpx==0.27.0
beautifulsoup4==4.12.3
lxml==5.2.0
chromadb==0.5.0
google-generativeai==0.8.0
python-dotenv==1.0.1
pydantic==2.8.0
slowapi==0.1.9
websockets==12.0
jinja2==3.1.4
weasyprint==62.0
```

### Frontend (package.json dependencies)
```json
{
  "dependencies": {
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "chart.js": "^4.4.0",
    "react-chartjs-2": "^5.2.0",
    "lucide-react": "^0.400.0"
  }
}
```

---

## Database Schema

```sql
-- Run this in backend/database/init.sql

CREATE TABLE IF NOT EXISTS analyses (
    id TEXT PRIMARY KEY,
    company_name TEXT NOT NULL,
    company_url TEXT,
    status TEXT DEFAULT 'pending',
    trust_score REAL,
    data_coverage TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS claims (
    id TEXT PRIMARY KEY,
    analysis_id TEXT REFERENCES analyses(id),
    claim_text TEXT NOT NULL,
    source_url TEXT,
    category TEXT,
    verdict TEXT,
    confidence REAL,
    reasoning TEXT
);

CREATE TABLE IF NOT EXISTS evidence (
    id TEXT PRIMARY KEY,
    claim_id TEXT REFERENCES claims(id),
    source_type TEXT,
    source_url TEXT,
    title TEXT,
    content TEXT,
    relevance_score REAL,
    retrieved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS agent_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    analysis_id TEXT REFERENCES analyses(id),
    agent_name TEXT NOT NULL,
    action TEXT NOT NULL,
    detail TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## API Endpoints Specification

### POST /api/v1/analyze
Start a new company analysis.

**Request:**
```json
{
  "company_name": "Company X",
  "company_url": "https://companyx.com"  // optional
}
```

**Response (202 Accepted):**
```json
{
  "analysis_id": "uuid-here",
  "status": "running",
  "websocket_url": "/ws/analyze/uuid-here"
}
```

### GET /api/v1/analyze/{analysis_id}
Get analysis status and results.

**Response (200):**
```json
{
  "id": "uuid-here",
  "company_name": "Company X",
  "status": "completed",
  "trust_score": 42,
  "data_coverage": {
    "epa": true,
    "sec": true,
    "news": true,
    "website": true
  },
  "claims": [
    {
      "id": "claim-uuid",
      "text": "Carbon neutral operations by 2025",
      "source_url": "https://companyx.com/sustainability",
      "category": "emissions",
      "verdict": "contradicted",
      "confidence": 0.87,
      "reasoning": "EPA ECHO records show 23% increase in facility emissions...",
      "evidence": [
        {
          "source_type": "epa",
          "source_url": "https://echo.epa.gov/...",
          "title": "Facility Compliance Report",
          "content": "Emissions increased from..."
        }
      ]
    }
  ],
  "created_at": "2026-08-15T10:00:00Z",
  "completed_at": "2026-08-15T10:01:30Z"
}
```

### WS /ws/analyze/{analysis_id}
Real-time agent activity feed.

**Messages (server → client):**
```json
{
  "type": "agent_update",
  "agent": "claim_extractor",
  "action": "scanning",
  "detail": "Found 6 environmental claims on sustainability page",
  "timestamp": "2026-08-15T10:00:15Z"
}
```

```json
{
  "type": "analysis_complete",
  "trust_score": 42,
  "claims_count": 6,
  "timestamp": "2026-08-15T10:01:30Z"
}
```

---

## Frontend Pages

| Page | Route | Purpose |
|------|-------|---------|
| **Home** | `/` | Landing page with hero section, search bar, "How It Works" |
| **Analysis** | `/analyze/:id` | Real-time agent feed + loading state |
| **Report** | `/report/:id` | Full GreenCheck Report Card |
| **Compare** | `/compare` | Side-by-side company comparison |

---

## AI Prompts

### Claim Extraction Prompt
```
You are an expert environmental claim analyst. Given the text content 
from a company's website, identify ALL specific environmental or 
sustainability claims.

For each claim, extract:
1. The exact claim text (quoted from the source)
2. The category (emissions, materials, energy, waste, water, biodiversity, general)
3. Whether it's quantitative (has numbers) or qualitative (vague)
4. The source URL where the claim was found

Rules:
- Only extract SPECIFIC claims, not general mission statements
- Include claims about targets/goals (e.g., "net zero by 2030")
- Include claims about current state (e.g., "100% renewable energy")
- Exclude disclaimers and legal language
- If a claim is vague (e.g., "we care about the environment"), mark it as "qualitative"

Source text:
{website_content}
```

### Evidence Analysis Prompt
```
You are an environmental fact-checker. Given a corporate environmental 
claim and evidence from public databases, determine whether the evidence 
SUPPORTS, PARTIALLY SUPPORTS, CONTRADICTS, or is INSUFFICIENT to verify 
the claim.

CLAIM: {claim_text}
CLAIM SOURCE: {claim_url}

EVIDENCE:
{evidence_documents}

Analyze step by step:
1. What specific assertion does the claim make?
2. What relevant data exists in the evidence?
3. Does the evidence directly address the claim?
4. Are there any contradictions between claim and evidence?
5. What is the confidence level based on evidence quality?

Provide your assessment in this format:
- VERDICT: [verified | partially_verified | contradicted | insufficient_data]
- CONFIDENCE: [0.0 to 1.0]
- REASONING: [2-3 sentence explanation citing specific evidence]
- KEY_EVIDENCE: [the single most relevant piece of evidence]

Rules:
- ONLY use information from the provided evidence
- Do NOT use your training data to make assessments
- If evidence is insufficient, say so — never guess
- Be precise about what the evidence does and does not show
```

### Report Synthesis Prompt
```
Generate a concise executive summary for this company's GreenCheck 
Report Card.

Company: {company_name}
Overall Trust Score: {trust_score}/100
Claims Analyzed: {claims_count}
Verified: {verified_count}
Contradicted: {contradicted_count}
Partial: {partial_count}
Insufficient Data: {insufficient_count}

Claim Details:
{claim_summaries}

Write a 3-4 sentence summary that:
1. States the overall finding clearly
2. Highlights the most significant finding (positive or negative)
3. Notes any data gaps honestly
4. Uses professional, neutral language (not accusatory)
```

---

## Agent Responsibilities

| Agent | Input | Process | Output |
|-------|-------|---------|--------|
| **Claim Extractor** | Company name/URL | Scrape website, parse text, use LLM to identify claims | List of claims with categories |
| **Evidence Investigator** | List of claims | Query EPA ECHO, SEC EDGAR, NewsAPI in parallel | Evidence documents indexed in ChromaDB |
| **Analysis Agent** | Claim + retrieved evidence | RAG retrieval + LLM chain-of-thought analysis | Verdict, confidence, reasoning per claim |
| **Report Generator** | All verdicts + evidence | Aggregate scores, generate summary, format report | GreenCheck Report Card JSON |

---

## Test Plan

### Unit Tests
```bash
# Run from project root
pytest tests/ -v

# Test categories:
# tests/test_claim_extractor.py    — claim extraction accuracy
# tests/test_evidence_service.py   — API integration responses
# tests/test_analysis_agent.py     — verdict correctness
# tests/test_api_endpoints.py      — REST API contracts
```

### Integration Tests
- [ ] End-to-end: company name → report card (3 test companies)
- [ ] WebSocket: agent updates stream correctly
- [ ] Graceful degradation: disable one API, verify partial results
- [ ] Rate limiting: verify limit enforcement

### Demo Validation
- [ ] Test with Company A (known greenwasher) — expect low score
- [ ] Test with Company B (genuinely green) — expect high score
- [ ] Test with Company C (mixed) — expect nuanced results
- [ ] Time the analysis — must complete in <120 seconds
- [ ] Test on slow internet connection
- [ ] Test screen share at 1080p resolution

---

## Hour-by-Hour Hackathon Schedule

### Day 1

| Hour | Task | Owner | Deliverable |
|------|------|-------|-------------|
| 0 | Project init, git setup, env vars | All | Working dev environment |
| 1 | FastAPI boilerplate, DB init, health endpoint | Backend | `/api/v1/health` returns 200 |
| 2 | Claim Extractor Agent v1 | AI | Extracts claims from sample URL |
| 3 | React app scaffold, landing page UI | Frontend | Landing page renders |
| 4 | EPA ECHO API integration | Backend | Fetches facility data by company |
| 5 | SEC EDGAR API integration | Backend | Fetches 10-K filings |
| 6 | Evidence Investigator Agent v1 | AI | Gathers evidence from 3 sources |
| 7 | WebSocket setup, agent feed endpoint | Backend | Agent updates stream to client |
| 8 | Agent Feed UI component | Frontend | Real-time feed renders updates |
| 9 | ChromaDB setup, RAG retrieval pipeline | AI | Evidence indexed and retrievable |
| 10 | Analysis Agent v1 | AI | Produces verdicts with reasoning |
| 11 | Report Card UI component | Frontend | Renders trust score + claim cards |
| 12 | **Integration test with real company** | **All** | **End-to-end flow works** |

### Day 2

| Hour | Task | Owner | Deliverable |
|------|------|-------|-------------|
| 13 | Report Generator Agent | AI | PDF export works |
| 14 | Evidence Panel UI + deep dive | Frontend | Click claim → see evidence |
| 15 | Company comparison feature | Backend + FE | Side-by-side view |
| 16 | UI polish: animations, transitions | Frontend | Smooth, premium feel |
| 17 | Error handling, edge cases | Backend | Graceful degradation |
| 18 | Demo company selection & caching | AI + Backend | 5 companies pre-cached |
| 19 | Deploy frontend (Vercel) | Frontend | Live URL |
| 20 | Deploy backend (Railway) | Backend | Live API |
| 21 | **Full demo rehearsal #1** | **All** | **Timing < 3:00** |
| 22 | **Full demo rehearsal #2 + fixes** | **All** | **Smooth flow** |
| 23 | **Pitch rehearsal + Q&A prep** | **All** | **Confident delivery** |
| 24 | **Final check, sleep backup alarm** | **All** | **Ready** |
