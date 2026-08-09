# EcoVerify — 3-Minute Live Demo Script

## Demo Storyline & Timing

---

### 0:00–0:20 — THE HOOK (20 seconds)

**Screen**: Dark screen → EcoVerify logo animates in

**Say**:
> "Last year, a major fashion brand claimed to be '100% carbon neutral.' Investors poured in $2 billion. Six months later, regulators discovered their actual emissions had INCREASED by 40%. The problem? Nobody had a way to check."
>
> "Today, we fix that."

**Action**: Click to reveal the EcoVerify landing page

---

### 0:20–0:45 — THE PROBLEM (25 seconds)

**Screen**: Problem statistics animate on screen (pre-built slide/section on landing page)

**Say**:
> "Every day, companies make 1,500 unverified green claims. Over $500 billion in investment capital goes to greenwashed companies each year. Consumers and investors have NO way to independently verify these promises."
>
> "Enterprise ESG tools cost $50,000 a year — and they rely on companies voluntarily reporting their OWN data. That's like letting students grade their own exams."

**Visual**: Show the competitive landscape diagram (self-reporting tools vs. EcoVerify's external position)

---

### 0:45–1:00 — THE SOLUTION (15 seconds)

**Screen**: Transition to the search interface

**Say**:
> "EcoVerify deploys four specialized AI agents that investigate corporate green claims from the OUTSIDE — cross-referencing against EPA records, SEC filings, and independent reporting. Think of it as an AI investigative journalist for sustainability."

**Action**: Type a company name into the search bar (use a pre-selected company with known issues)

---

### 1:00–2:20 — LIVE DEMONSTRATION (80 seconds)

**1:00–1:10 — Start Analysis**

**Action**: Click "Verify" → Analysis begins

**Say**:
> "Watch — I'm entering [Company Name]. Our agents are now working."

**Screen**: Real-time agent feed appears, showing:
- 🔍 "Claim Extractor scanning sustainability page..."
- 🔍 "Found 6 environmental claims..."

---

**1:10–1:30 — Agent Activity (Evidence Gathering)**

**Screen**: Agent feed shows evidence gathering in real-time:
- 📊 "Evidence Investigator querying EPA ECHO database..."
- 📊 "Found 3 EPA compliance records for this company..."
- 📊 "Querying SEC EDGAR for climate disclosures..."
- 📊 "Analyzing 12 relevant news articles..."

**Say**:
> "Our Evidence Investigator is now cross-referencing their claims against three authoritative sources — EPA compliance records, SEC filings, and independent news reporting. All public data. All verifiable."

---

**1:30–1:50 — Analysis Results Appear**

**Screen**: Report Card materializes with animated trust score gauge

**Say**:
> "And here's the verdict. [Company Name] scores a [X] out of 100 on our GreenCheck Report Card."
>
> "Let me show you the breakdown..."

**Action**: Scroll through individual claim cards:
- **Claim 1**: "Carbon neutral operations" → ❌ CONTRADICTED — "EPA records show 23% increase in facility emissions"
- **Claim 2**: "100% renewable energy" → ✅ VERIFIED — "SEC filing confirms renewable energy certificates"
- **Claim 3**: "Zero waste to landfill" → ⚠️ PARTIALLY VERIFIED — "News reports indicate 15% landfill diversion, not zero"

---

**1:50–2:05 — Evidence Trail Deep Dive**

**Action**: Click on the contradicted claim to expand evidence

**Screen**: Evidence panel shows:
- Direct link to EPA ECHO record
- Excerpt from SEC filing
- Relevant news article excerpt
- AI reasoning chain explaining the contradiction

**Say**:
> "Every single finding is backed by evidence you can click and verify yourself. This isn't a black box — it's a transparent investigation."

---

**2:05–2:20 — Comparison Feature (Optional, if time permits)**

**Action**: Click "Compare" → add a second company

**Screen**: Side-by-side report cards

**Say**:
> "And you can compare companies head-to-head. Here, [Company A] scores 34 while [Company B] scores 82. Now investors and consumers can make informed decisions."

---

### 2:20–2:40 — TECHNICAL INNOVATION (20 seconds)

**Screen**: Quick architecture slide showing the 4-agent pipeline

**Say**:
> "Under the hood, EcoVerify runs four specialized AI agents — built with Google Gemini, ChromaDB for retrieval-augmented generation, and FastAPI for real-time WebSocket updates. Each agent has a distinct role: extract claims, gather evidence, analyze veracity, and generate reports."
>
> "The key innovation? External adversarial verification. We don't ask companies to report — we INVESTIGATE from the outside."

---

### 2:40–3:00 — IMPACT + CLOSING (20 seconds)

**Screen**: Impact statistics + call to action

**Say**:
> "Greenwashing misdirects $500 billion annually from genuine climate solutions. EcoVerify creates accountability — and it's free for consumers."
>
> "We're not asking companies to be honest. We're making it impossible to hide."
>
> "EcoVerify — AI agents that fact-check what corporations won't."

**Screen**: Logo + team name + "Thank you"

---

## Demo Preparation Checklist

- [ ] Pre-test with 3 companies: one with poor score, one good, one mixed
- [ ] Cache API responses for demo companies (backup in case of API issues)
- [ ] Test WebSocket connection stability for 5 minutes continuous
- [ ] Prepare fallback: pre-recorded 30-second video of agent activity in case of live failure
- [ ] Time the full demo 3 times — ensure it fits in 3:00
- [ ] Test screen share at demo resolution (1920×1080)
- [ ] Have a second browser tab with backup report card ready
- [ ] Ensure dark mode looks good on screen share

## Demo Company Selection Criteria

Choose companies where:
1. At least one claim is clearly contradicted by EPA/SEC data (creates the "aha" moment)
2. At least one claim is verified (shows the system is fair, not just negative)
3. The company is well-known enough for judges to care
4. Data is readily available in EPA ECHO and SEC EDGAR
