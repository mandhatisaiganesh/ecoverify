# Research Documentation — Competitive Analysis

**Document**: `docs/research/competitive-analysis.md`  

---

## Market Landscape Comparison

EcoVerify is positioned as an **external multi-agent verification tool** rather than an internal carbon reporting suite or generic ESG score provider.

| Tool / Category | Positioning | Data Source | Primary Limitation in Verification | EcoVerify Value Addition |
|-----------------|-------------|-------------|------------------------------------|--------------------------|
| **Persefoni / Watershed / CO2 AI** | Enterprise Carbon Accounting | Internal enterprise ERP & self-reports | Designed for self-reporting (inside-out bias). | Audits public claims from the outside in using government data. |
| **Sustainalytics / RepRisk** | Institutional ESG Risk Ratings | Media & macro ESG indices | Opaque 3-digit score; $50K+/yr cost. | Line-item claim verification with transparent URL citations. |
| **Manifest Climate / SustainAI** | AI Disclosure Scanners | Corporate PDF reports | Document-bound; checks CSRD structure only. | Cross-references text claims against external EPA ECHO records. |
| **Climate TRACE** | Satellite Emission Tracking | Remote sensing | Tracks physical plumes; doesn't parse text claims. | Parses natural language claims and pairs with compliance data. |

---

## Technical Differentiation
1. **Multi-Agent RAG Context Isolation**: Prevents LLM memory hallucinations.
2. **Authority Tier Weighting**: EPA/SEC records weighted at 1.0; PR weighted at 0.2.
3. **Public Democratized Access**: Open web portal for consumers and retail investors.
