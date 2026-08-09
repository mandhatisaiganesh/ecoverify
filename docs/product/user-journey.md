# Product Specification — User Journey & Experience

**Document**: `docs/product/user-journey.md`  

---

## Target User Personas

1. **Conscious Consumers**: Want to check if product packaging claims (e.g., "100% recycled material") are backed by official records before making a purchase.
2. **Investigative Journalists & NGOs**: Need to research corporate compliance records rapidly to fact-check press releases.
3. **Retail & ESG Investors**: Conduct claim-level due diligence on portfolio companies.

## End-to-End User Journey

```
┌───────────┐      ┌───────────┐      ┌───────────┐      ┌───────────┐
│ 1. LAND   │ ───► │ 2. SEARCH │ ───► │ 3. WATCH  │ ───► │ 4. REVIEW │
│ Hero Page │      │ Enter Name│      │ Real-Time │      │ Report    │
│ & Search  │      │ / URL     │      │ Agent Feed│      │ Card      │
└───────────┘      └───────────┘      └───────────┘      └───────────┘
```

1. **Land**: User arrives at EcoVerify home page, presented with a clean search bar and hero introduction.
2. **Search**: User types company name (e.g., "Global EcoTextiles Inc.") or pastes a sustainability URL.
3. **Watch**: Real-time agent feed displays live activity updates (`Claim Extractor active...`, `EPA ECHO queried...`).
4. **Review**: Interactive GreenCheck Report Card loads, displaying overall score, claim verdicts, and clickable evidence links.
