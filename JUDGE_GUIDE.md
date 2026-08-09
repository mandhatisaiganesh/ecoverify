# EcoVerify — Judge's Quick Reference Guide

## What is EcoVerify?

**One-liner**: AI agents that autonomously fact-check corporate sustainability claims against public evidence.

**30-second pitch**: Companies make thousands of green claims daily, but nobody checks. EcoVerify deploys four AI agents to investigate: extract claims from company websites, cross-reference against EPA records, SEC filings, and news reports, then generate a transparent trust score with clickable evidence trails. Free for consumers. Evidence-backed, not opinion-based.

---

## Key Differentiators

| Question | Answer |
|----------|--------|
| **What's new?** | First consumer-facing tool for EXTERNAL verification of corporate green claims |
| **Why AI?** | Corporate claims use infinite linguistic variations requiring semantic understanding |
| **What data?** | EPA ECHO, SEC EDGAR, NewsAPI — all authoritative, public, free |
| **Why not rule-based?** | Claims aren't standardized; AI agents adapt investigation strategy per claim |
| **Hallucination risk?** | RAG-grounded: every conclusion cites retrieved evidence, not training data |
| **Business model?** | Freemium consumer → B2B API for ESG platforms ($1.3B market) |

---

## Technical Architecture Summary

```
User → React Frontend → FastAPI Backend → 4 AI Agents:
  1. Claim Extractor (web scraping + NLP)
  2. Evidence Investigator (EPA + SEC + News APIs)
  3. Analysis Agent (RAG + LLM reasoning)
  4. Report Generator (scoring + PDF)
→ GreenCheck Report Card with evidence trails
```

**Stack**: React, FastAPI, Google Gemini, ChromaDB, SQLite, WebSocket

---

## Impact Numbers

- $500B+/year misdirected by greenwashing
- 53% of EU green claims found misleading
- EU Green Claims Directive enforcement: 2026
- ESG data market: $1.3B, growing 20%/year

---

## Demo Quick Test

Enter any large company name → see report card in ~90 seconds.

**Pre-tested companies available**: [Listed during demo]

---

*Built for the 2nd NextGen Hackathon 2026*
