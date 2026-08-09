# EcoVerify — Round 1 Presentation Specification

**Hackathon**: 2nd NextGen Hackathon 2026 (ACM Fremont Chapter × SCRS)  
**Document**: `docs/EcoVerify_Round1_Presentation.md`  

---

## Slide 1: Title Slide

### Exact Slide Text (Visible Text: 22 words)
```
ECOVERIFY
AI Agents That Fact-Check Corporate Green Claims

Theme: GreenTech & Climate Action
2nd NextGen Hackathon 2026 | ACM Fremont × SCRS
Team Name: [TEAM NAME PLACEHOLDER]
Team Members: [TEAM MEMBERS PLACEHOLDER]
```

### Visual Recommendation
- Dark background (`#0D1117`) with vibrant emerald green gradient accent (`#22C55E`).
- Centered title with high-contrast typography (Inter / Outfit).
- Minimalist leaf + magnifying glass vector icon above the title. Placeholder for [TEAM LOGO PLACEHOLDER].

### Architecture / Diagram Recommendation
- Subtle animated grid background representing data nodes.

### Presenter Notes
> "Judges, every day corporations make thousands of environmental promises. We built EcoVerify—an autonomous multi-agent AI system that independently fact-checks corporate green claims using public government data."

---

## Slide 2: THE PROBLEM

### Exact Slide Text (Visible Text: 34 words)
```
The $500 Billion Greenwashing Problem

• 1,500+ unverified corporate green claims made daily
• 53% of EU claims found vague, misleading, or unfounded
• $500B+ misdirected annually away from real climate solutions
```

### Visual Recommendation
- Three prominent metric callout boxes side-by-side with large green/red figures (`1,500+`, `53%`, `$500B+`).
- Dark theme with alert icons.

### Architecture / Diagram Recommendation
- Icon flow showing capital moving from investors → greenwashing claims → false progress.

### Presenter Notes
> "Greenwashing isn't just bad marketing—it misdirects half a trillion dollars a year. Over half of all corporate green claims are unverified or misleading, stealing capital from genuine climate innovations."

---

## Slide 3: WHY EXISTING APPROACHES FALL SHORT

### Exact Slide Text (Visible Text: 36 words)
```
The Self-Reporting & High-Cost Barrier

┌────────────────────────────┐    ┌────────────────────────────┐
│   INTERNAL CARBON TOOLS    │    │     ENTERPRISE ESG RATINGS │
│   Persefoni / Watershed    │    │   Sustainalytics / RepRisk │
│   • Companies measure      │    │   • Opaque 3-digit scores  │
│     themselves (bias)      │    │   • $50,000+/year cost     │
└────────────────────────────┘    └────────────────────────────┘
```

### Visual Recommendation
- Two-column comparison cards displaying current market offerings with clear failure flags (Red badges: `SELF-REPORTED`, `OPAQUE / $50K+`).

### Architecture / Diagram Recommendation
- Positioning matrix showing Enterprise vs. Public and Internal vs. External verification.

### Presenter Notes
> "Existing ESG tools let companies grade their own exams through self-reported questionnaires, or charge $50,000 a year for opaque scores. Nobody performs external, public claim verification."

---

## Slide 4: OUR SOLUTION

### Exact Slide Text (Visible Text: 31 words)
```
EcoVerify: External Multi-Agent Fact-Checking

Enter Company URL ──► 7 Specialized AI Agents ──► GreenCheck Report Card

• 100% External Data (EPA ECHO, SEC EDGAR, News)
• Grounded RAG Reasoning
• Transparent Evidence Trails
```

### Visual Recommendation
- Clean 3-step linear flow with glowing green arrows.
- Highlighting input → multi-agent process → verified output.

### Architecture / Diagram Recommendation
- Input search mock → Agent Processing Node → Visual Report Card icon.

### Presenter Notes
> "EcoVerify changes the paradigm. We investigate from the outside in. Submit any company URL, and our 7 specialized AI agents query federal databases to generate a transparent, evidence-backed GreenCheck Report Card."

---

## Slide 5: HOW ECOVERIFY WORKS

### Exact Slide Text (Visible Text: 28 words)
```
Four Standardized Claim Verdicts

🟢 SUPPORTED     │ Verified by official regulatory data
🟡 MISLEADING    │ Omits negative context or cherry-picks data
⚪ UNVERIFIED    │ Insufficient public regulatory records
🔴 CONTRADICTED  │ Direct conflict with EPA/SEC records
```

### Visual Recommendation
- Four vertical or horizontal color-coded verdict cards (Green, Yellow, Gray, Red) matching the UI.

### Architecture / Diagram Recommendation
- Mockup snippet of the UI showing a claim card expanding to reveal an EPA ECHO citation.

### Presenter Notes
> "Every claim receives a transparent verdict—Supported, Misleading, Unverified, or Contradicted. Every single rating is backed by a clickable citation directly to official government records."

---

## Slide 6: 7-AGENT ARCHITECTURE

### Exact Slide Text (Visible Text: 33 words)
```
7 Specialized Agents for Zero Hallucinations

Extraction ──► Evidence Harvesting ──► Credibility ──► Contradiction
                                                             │
Report Output ◄── Trust Scoring ◄── RAG Environmental Reasoning ◄┘
```

### Visual Recommendation
- 7-node pipeline diagram connected by data streams.
- Highlight "Zero Hallucinations" badge via RAG context constraints.

### Architecture / Diagram Recommendation
- Detailed 7-agent pipeline flowchart with input/output tags for each agent node.

### Presenter Notes
> "Why 7 agents? Single LLM prompts hallucinate citations. Our pipeline strictly separates claim extraction, API retrieval, credibility weighting, contradiction checking, and RAG reasoning, guaranteeing deterministic outputs."

---

## Slide 7: THE VERIFICATION REPORT

### Exact Slide Text (Visible Text: 29 words)
```
Key Innovations in the Verification Report

1. Adversarial Investigation │ Verifies from outside government databases
2. Line-Item Citation        │ Links claims directly to EPA/SEC records
3. Public & Democratized    │ Free web access for public accountability
```

### Visual Recommendation
- 3 distinct feature cards with sleek green borders and custom icons (Shield, Link, Globe).

### Architecture / Diagram Recommendation
- Side-by-side: Black-Box ESG Score (Old) vs. EcoVerify Interactive Evidence Trail (New).

### Presenter Notes
> "Our core differentiation: We don't ask companies for data. We cross-reference marketing against regulatory databases, providing line-item evidence trails accessible to everyone."

---

## Slide 8: IMPACT + TARGET USERS

### Exact Slide Text (Visible Text: 32 words)
```
Empowering 3 Core User Groups

• Consumers        │ Verify sustainability claims before buying
• Journalists & NGOs │ Research corporate compliance records rapidly
• Retail Investors │ Conduct claim-level ESG due diligence
```

### Visual Recommendation
- 3 horizontal user profile cards with persona avatars and primary impact metrics.

### Architecture / Diagram Recommendation
- Impact funnel showing how transparent data redirects capital toward genuinely sustainable companies.

### Presenter Notes
> "EcoVerify serves conscious consumers, investigative journalists, and retail investors. By turning corporate opacity into evidence-backed transparency, we help redirect capital to genuine climate solutions."

---

## Slide 9: TECHNOLOGY + 48-HOUR BUILD PLAN

### Exact Slide Text (Visible Text: 35 words)
```
Tech Stack & 2-Day Execution

Stack: React • FastAPI • Google Gemini • ChromaDB • EPA/SEC APIs

Day 1: Agent Pipeline + FastAPI Backend + Real-time WebSockets
Day 2: Report Card UI + Evidence Deep-Dive + PDF Export
```

### Visual Recommendation
- Tech stack logos/pills on the left; clean 2-day timeline roadmap on the right.

### Architecture / Diagram Recommendation
- Gantt-style 48-hour execution blocks (H0-H12 Foundation/Backend, H12-H24 UI/Polish).

### Presenter Notes
> "Our stack is fast, modern, and free-tier ready. Over the 48-hour hackathon, Day 1 delivers the multi-agent backend and WebSocket feed, while Day 2 completes the interactive UI and PDF generator."

---

## Slide 10: THE CLOSING

### Exact Slide Text (Visible Text: 24 words)
```
ECOVERIFY

"Green claims deserve more than trust.
They deserve evidence."

[TEAM NAME PLACEHOLDER] | [TEAM MEMBERS PLACEHOLDER]
2nd NextGen Hackathon 2026 | ACM Fremont × SCRS
```

### Visual Recommendation
- Impactful closing layout. Bold white & green typography against deep dark background.
- Clean QR code placeholder linking to the live repository. Placeholder for [TEAM LOGO PLACEHOLDER].

### Architecture / Diagram Recommendation
- EcoVerify logo with glowing green ring.

### Presenter Notes
> "Green claims deserve more than trust. They deserve evidence. EcoVerify creates true public accountability. Thank you."
