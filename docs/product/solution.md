# Product Specification — Solution Overview

**Document**: `docs/product/solution.md`  

---

## EcoVerify Platform Solution

EcoVerify is an autonomous multi-agent platform that investigates corporate sustainability claims from the **outside in**.

### Core Product Capabilities
1. **Automated Claim Extraction**: Scans company web text to isolate specific, quantitative environmental statements.
2. **Authoritative Data Harvesting**: Queries EPA ECHO, SEC EDGAR 10-K filings, and news feeds for compliance data.
3. **Evidence-Grounded RAG Reasoning**: Evaluates claims strictly against retrieved context chunks.
4. **GreenCheck Report Card**: Delivers an interactive Trust Score (0-100), claim-by-claim verdicts (`SUPPORTED`, `MISLEADING`, `UNVERIFIED`, `CONTRADICTED`), and clickable source links to official government records.
