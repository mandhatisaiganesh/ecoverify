# EcoVerify Product & Technical Roadmap

## Phase 1: Round 1 Strategy & Submission (Aug 9–12, 2026)
- [x] Round 1 Submission Proposal & 10-slide deck
- [x] 7-Agent Architecture specification
- [x] Competitive positioning & responsible AI framework
- [x] Demo flow specification with benchmark fallback corpus design
- [x] PDF & PPTX asset generation for submission portal

## Phase 2: 48-Hour Hackathon Prototype Execution (Aug 15–16, 2026)
- [ ] **Day 1 (H0–H12)**:
  - Initialize FastAPI backend & SQLite database schema
  - Implement Claim Extractor Agent (BeautifulSoup + Gemini 2.0 Flash)
  - Implement Evidence Hunter Agent (EPA ECHO + SEC EDGAR APIs)
  - Implement Source Credibility Evaluator & Contradiction Detector Agents
  - Set up WebSockets for real-time agent activity feed
- [ ] **Day 2 (H12–H24)**:
  - Implement RAG Reasoner, Trust Scorer & Report Generator Agents
  - Build React + Vite dark mode frontend dashboard
  - Build interactive GreenCheck Report Card component
  - Deploy frontend (Vercel) and backend (Railway)
  - Perform live demo run-throughs and pitch rehearsal

## Phase 3: Post-Hackathon Roadmap (Q3–Q4 2026)
- [ ] **Phase 3.1: Browser Extension**: Chrome/Firefox extension detecting green claims on e-commerce sites.
- [ ] **Phase 3.2: Mobile Product Scanner**: Scan product barcodes to verify packaging claims.
- [ ] **Phase 3.3: B2B Verification API**: White-label API for retail investment apps and ESG funds.
