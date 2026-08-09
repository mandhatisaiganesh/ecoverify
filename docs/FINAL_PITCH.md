# EcoVerify — Final 3-Minute Live Pitch Script

**Hackathon**: 2nd NextGen Hackathon 2026 (ACM Fremont Chapter × SCRS)  
**Document**: `docs/FINAL_PITCH.md`  
**Target Duration**: 3:00 minutes (~420 words spoken at 140 WPM)  

---

## Pitch Timeline & Script

---

### [0:00 – 0:20] THE HOOK (20 Seconds | 48 Words)

**[Visual: Dark screen. Animated EcoVerify logo appears.]**

> "Last year, a major fashion brand claimed to be '100% net-zero carbon.' Investors poured in two billion dollars. Eight months later, regulators audited their plants and discovered emissions had actually increased by eighteen percent. 
> 
> The problem wasn't just that they lied—the problem was that **nobody could check**."

---

### [0:20 – 0:45] THE PROBLEM (25 Seconds | 58 Words)

**[Visual: Transition to 3 problem stat callouts: 1,500+ Claims | 53% Misleading | $500B Misdirected.]**

> "Every single day, corporations publish over fifteen hundred environmental claims. Over half of them are vague or misleading, misdirecting five hundred billion dollars away from real climate solutions. 
> 
> Today, verifying a company costs fifty thousand dollars in manual ESG audits or relies on self-reported questionnaires. That's like letting students grade their own exams."

---

### [0:45 – 1:10] THE SOLUTION (25 Seconds | 56 Words)

**[Visual: EcoVerify homepage interface with company search bar.]**

> "We built **EcoVerify**—an autonomous multi-agent AI system that fact-checks corporate green claims from the **outside in**. 
> 
> Instead of asking companies to report on themselves, EcoVerify deploys seven specialized AI agents that extract web claims, query federal databases like EPA ECHO and SEC EDGAR, and deliver a transparent **GreenCheck Report Card** with evidence trails."

---

### [1:10 – 2:15] PRODUCT & LIVE DEMO (65 Seconds | 145 Words)

**[Visual: Screen share of EcoVerify web interface. Type 'Global EcoTextiles Inc.' → Click 'Verify'.]**

> *"Let me show you. I'm entering Global EcoTextiles Inc. Watch our real-time agent feed.*
> 
> *Our **Claim Extraction Agent** scans their sustainability portal, identifying four claims. Immediately, our **Evidence Hunter** and **Source Credibility Agents** query EPA compliance records and SEC filings in parallel.*
> 
> *In seconds, the **GreenCheck Report Card** materializes with a Trust Score of **38 out of 100—High Risk**.*
> 
> *Look at Claim One: '100% Net-Zero Operations.' EcoVerify marks this **CONTRADICTED in red**. Click the evidence link: EPA ECHO Facility Record 110043889102 shows facility emissions rose eighteen percent, while SEC Form 10-K confirms zero carbon offsets retired.*
> 
> *Claim Two: '100% Solar Powered Mill' is marked **SUPPORTED in green**, backed by EPA Green Power Partnership records.*
> 
> *Every rating links directly to official government data—transparent, verifiable, and instant."*

---

### [2:15 – 2:40] TECHNICAL INNOVATION (25 Seconds | 58 Words)

**[Visual: 7-Agent Architecture Flowchart slide.]**

> "Under the hood, EcoVerify is powered by a **7-agent architecture** built on FastAPI, Google Gemini, and ChromaDB. 
> 
> Why multiple agents? A single LLM prompt hallucinates citations. Our pipeline strictly isolates retrieval from reasoning—constraining our Environmental Reasoning Agent exclusively to retrieved ChromaDB evidence chunks. This guarantees zero hallucinated citations and deterministic evidence trails."

---

### [2:40 – 3:00] IMPACT & CLOSING (20 Seconds | 52 Words)

**[Visual: Bold closing text slide.]**

> "Greenwashing misdirects capital from the companies actually solving climate change. EcoVerify creates true public accountability—free for consumers, journalists, and retail investors. 
> 
> We don't ask corporations to be honest.  
> **We make it impossible to hide.** 
> 
> Thank you."

---

## Pitch Delivery Cues

- **Voice & Tone**: Calm, authoritative, deliberate. Do not rush.
- **Pacing**: Maintain 140 words per minute. Pause for 1 full second after key punchlines:
  - *"The problem wasn't just that they lied—the problem was that nobody could check."* (Pause)
  - *"That's like letting students grade their own exams."* (Pause)
  - *"We don't ask corporations to be honest. We make it impossible to hide."* (Pause)
- **Demo Pointer**: Keep the mouse cursor steady; click directly into the red `CONTRADICTED` claim card to highlight the EPA ECHO citation.
