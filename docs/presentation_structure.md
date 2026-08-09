# EcoVerify — Round 1 Presentation Structure (8–10 Slides)

---

## Slide 1: Title Slide

**Title**: EcoVerify
**Subtitle**: AI Agents That Fact-Check Corporate Green Claims

**Exact Text**:
```
EcoVerify
━━━━━━━━
AI Agents That Fact-Check Corporate Green Claims

Theme: GreenTech & Climate Action
Team: [Team Name] | [Member Names]
2nd NextGen Hackathon 2026 — ACM Fremont × SCRS
```

**Visual**: Clean, dark-mode design with a green accent. EcoVerify logo (leaf + magnifying glass motif). Subtle animated gradient background if PPT supports it.

**Presenter Says**: "Hi, we're [Team Name] and we're building EcoVerify — an AI agent system that independently fact-checks corporate sustainability claims."

**Judges Should Remember**: The name "EcoVerify" and the one-liner.

---

## Slide 2: The Problem

**Title**: The $500 Billion Greenwashing Problem

**Exact Text**:
```
• 1,500+ unverified green claims made by companies EVERY DAY
• 53% of EU green claims found vague, misleading, or unfounded
• $500B+/year in investment capital misdirected to greenwashed companies
• 91% of consumers say they can't verify sustainability promises

The Result: Real green companies lose funding.
Climate action is delayed.
```

**Visual**: Large "$500B" in green with downward arrow. Three stat callouts with icons. Before/after visual: opaque claim → question mark.

**Presenter Says**: "Companies make thousands of green claims daily, and consumers and investors have no way to check. Over half a billion dollars flows to greenwashers every year — money that should be funding real climate solutions."

**Judges Should Remember**: The $500B figure and the verification gap.

---

## Slide 3: Why Existing Solutions Fail

**Title**: The Self-Reporting Problem

**Exact Text**:
```
Current ESG tools ask companies to GRADE THEMSELVES

┌──────────────────┐          ┌──────────────────┐
│  CO2 AI          │          │  CDP             │
│  Watershed       │   ALL    │  Sustainalytics  │
│  Climate TRACE   │   rely   │  RepRisk         │
│                  │   on     │                  │
│  SELF-REPORTED   │◄────────▶│  VOLUNTARY       │
│  DATA            │          │  DISCLOSURE      │
└──────────────────┘          └──────────────────┘

💡 EcoVerify verifies from the OUTSIDE.
```

**Visual**: Two-column layout showing competitors. Arrow pointing down to EcoVerify positioned uniquely as "External Verification + Consumer Accessible."

**Presenter Says**: "Every ESG tool on the market relies on companies voluntarily sharing data. That's like letting students grade their own exams. EcoVerify is fundamentally different — we verify from the outside using public evidence."

**Judges Should Remember**: The "grading their own exams" analogy and EcoVerify's unique position.

---

## Slide 4: Our Solution

**Title**: How EcoVerify Works

**Exact Text**:
```
4 AI Agents. 90 Seconds. Verified Results.

1️⃣ CLAIM EXTRACTOR    → Scans company website for green claims
2️⃣ EVIDENCE HUNTER    → Queries EPA, SEC, and news databases
3️⃣ ANALYSIS ENGINE    → RAG-powered claim vs. evidence reasoning
4️⃣ REPORT GENERATOR   → Creates GreenCheck Report Card

Input:  Company name
Output: Evidence-backed trust score + per-claim verdicts
```

**Visual**: Horizontal pipeline diagram showing the 4 agents as connected nodes with data flowing left to right. Each agent has a distinct icon.

**Presenter Says**: "Enter a company name. In ninety seconds, four specialized AI agents extract claims, gather evidence, analyze veracity, and generate a transparent report card — all backed by public data you can verify yourself."

**Judges Should Remember**: Four agents, ninety seconds, evidence-backed.

---

## Slide 5: The GreenCheck Report Card

**Title**: What You Get

**Exact Text**:
```
┌─────────────────────────────────────────────┐
│  GreenCheck Report Card: [Company X]        │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  │
│  Overall Trust Score: 42/100  ⬤⬤⬤⬤⬤⬤⬤⬤○○  │
│                                             │
│  ✅ "100% renewable energy"    VERIFIED     │
│  ❌ "Carbon neutral ops"       CONTRADICTED │
│  ⚠️ "Zero waste to landfill"  PARTIAL      │
│  ❌ "Net zero by 2030"         CONTRADICTED │
│                                             │
│  📎 Evidence: EPA ECHO | SEC EDGAR | News   │
│  📊 Confidence: High (4/5 sources matched) │
└─────────────────────────────────────────────┘
```

**Visual**: Mockup of the actual report card UI. Colorful, clean, with traffic-light indicators (green/yellow/red) for each claim.

**Presenter Says**: "This is what the output looks like. Each claim gets a verdict backed by evidence. Users can click any finding to see the exact source — EPA records, SEC filings, news articles. Complete transparency."

**Judges Should Remember**: The visual report card format and evidence transparency.

---

## Slide 6: Technical Architecture

**Title**: Under the Hood

**Exact Text**:
```
Frontend          Backend           AI Layer          Data Sources
─────────         ───────           ────────          ────────────
React + Vite      FastAPI           Gemini 2.0        EPA ECHO API
WebSocket         Async Agents      ChromaDB (RAG)    SEC EDGAR
Real-time Feed    SQLite Cache      Custom Prompts     NewsAPI
                  Rate Limiting     Confidence Scoring Web Scraping

Key: RAG-grounded reasoning ensures every conclusion
     is cited from retrieved evidence — not hallucinated.
```

**Visual**: Clean 4-column architecture diagram. Arrows showing data flow from left (user) to right (output). Highlight RAG pipeline.

**Presenter Says**: "We use Google Gemini for reasoning, ChromaDB for retrieval-augmented generation, and FastAPI with WebSockets for real-time updates. The critical design choice: every LLM conclusion is grounded in retrieved evidence, not the model's training data."

**Judges Should Remember**: RAG-grounded reasoning, not hallucinated; real-time WebSocket updates.

---

## Slide 7: AI Innovation Deep Dive

**Title**: Why AI Agents — Not Rules

**Exact Text**:
```
Corporate claims are expressed in INFINITE variations:

   "We've reduced our environmental impact"
   "Our carbon intensity decreased 15% per unit"
   "We are committed to science-based targets"

Each requires a DIFFERENT investigation strategy.

Rule-based systems break. AI agents ADAPT.

Our agents:
  • Understand semantic meaning of claims
  • Determine what evidence to seek
  • Reason about whether evidence supports or contradicts
  • Report confidence levels honestly
```

**Visual**: Three example claims with arrows pointing to different investigation strategies. Contrast with rule-based approach showing "FAILS" for complex claims.

**Presenter Says**: "Companies don't make claims in a standard format. 'We reduced our impact' and 'Our carbon intensity decreased 15% per unit' require completely different verification strategies. Rules can't handle this diversity — agents can."

**Judges Should Remember**: AI is genuinely necessary, not a bolt-on feature.

---

## Slide 8: Impact & Scalability

**Title**: From Hackathon to Impact

**Exact Text**:
```
IMMEDIATE (Hackathon MVP)
  • Consumer web app — verify any company in 90 seconds
  • Free and open-source

6-MONTH ROADMAP
  • Browser extension: detect claims while browsing
  • API platform: integrate into ESG tools
  • 10,000+ users, 5,000+ companies analyzed

MARKET OPPORTUNITY
  • ESG data market: $1.3B and growing 20% annually
  • EU Green Claims Directive enforcement: 2026
  • SEC climate disclosure rules in effect
```

**Visual**: Timeline arrow from "Hackathon" through "Beta" to "Scale." Market size callout.

**Presenter Says**: "Today it's a hackathon MVP. In six months, it's a browser extension and API. The ESG data market is $1.3 billion and growing 20% annually. And with the EU Green Claims Directive enforcing in 2026, the timing is perfect."

**Judges Should Remember**: $1.3B market, regulatory tailwind, clear growth path.

---

## Slide 9: 2-Day Development Plan

**Title**: Build Plan

**Exact Text**:
```
DAY 1 (12 hours)                    DAY 2 (12 hours)
─────────────────                    ─────────────────
✅ Project setup & API verification  ✅ Report generator + PDF export
✅ Claim Extractor Agent             ✅ UI polish & animations
✅ Evidence Investigator Agent       ✅ Company comparison feature
✅ Analysis Agent + RAG pipeline     ✅ Demo preparation (5 companies)
✅ Frontend: search + live feed      ✅ Pitch rehearsal (5 runs)
✅ End-to-end integration test       ✅ Final testing & deployment

Tech: React | FastAPI | Gemini 2.0 | ChromaDB | EPA/SEC/News APIs
```

**Visual**: Two-column day-by-day breakdown with checkboxes. Clean, confidence-inspiring.

**Presenter Says**: "We've planned every hour. Day 1: core agent pipeline and frontend. Day 2: polish, demo prep, and rehearsal. All technologies are free-tier — no paid services required."

**Judges Should Remember**: Realistic plan, free-tier stack, structured execution.

---

## Slide 10: Closing

**Title**: EcoVerify

**Exact Text**:
```
We don't ask companies to be honest.
We make it impossible to hide.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

EcoVerify — AI Agents That Fact-Check
        What Corporations Won't

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Team: [Names]
Thank you.
```

**Visual**: Clean, impactful. Company name large. Tagline prominent. Dark mode with green accent.

**Presenter Says**: "Greenwashing steals funding from real climate solutions. EcoVerify creates accountability. We don't ask companies to be honest — we make it impossible to hide. Thank you."

**Judges Should Remember**: The closing line. The team name.

---

## Presentation Design Guidelines

| Element | Guideline |
|---------|-----------|
| **Font** | Inter or Outfit (Google Fonts) — clean, modern |
| **Colors** | Dark background (#0d1117), Green accent (#22c55e), White text |
| **Max words/slide** | 50 words of body text (excluding diagrams) |
| **Diagrams** | Use boxes + arrows, not paragraphs |
| **Animations** | Minimal — fade in only, no flying text |
| **Images** | No stock photos — use diagrams, mockups, data |
| **Slide count** | 10 slides maximum |
