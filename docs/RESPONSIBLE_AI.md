# EcoVerify — Responsible AI & Ethics Framework

**Hackathon**: 2nd NextGen Hackathon 2026 (ACM Fremont Chapter × SCRS)  
**Document**: `docs/RESPONSIBLE_AI.md`  

---

## 1. Core Principles

EcoVerify is engineered to adhere to strict Responsible AI guidelines:

1. **Evidence Grounding**: The Environmental Reasoning Agent evaluates claims strictly using context retrieved from public records in ChromaDB. The system does not attempt to "guess" or generate unverified assertions.
2. **Standardized Verdicts**: Verdicts are categorized strictly into four objective classes:
   - `SUPPORTED`: Direct validation in retrieved public records.
   - `MISLEADING`: Omission of negative context or metric cherry-picking.
   - `UNVERIFIED`: Insufficient public regulatory records exist to confirm or deny.
   - `CONTRADICTED`: Direct metric or factual conflict with official government records.
3. **Data Gap Transparency**: When public data is insufficient, EcoVerify explicitly marks the claim `UNVERIFIED` (Confidence: 0–40%) rather than hallucinating a judgment.
4. **Non-Defamatory Framing**: EcoVerify outputs factual citations (e.g., *"Contradicted by EPA ECHO Facility Record #110043889102"*) rather than subjective personal accusations.
5. **No Synthetic Misrepresentation**: If external APIs are unavailable and a pre-indexed fallback corpus is used, the system prominently displays `DATA SOURCE: PRE-INDEXED DEMONSTRATION CORPUS`.

---

## 2. Hallucination Mitigation & RAG Safety

- **System Prompt Constraints**: The LLM prompt explicitly restricts the model from relying on internal memory for corporate emissions data.
- **Citation Verification**: Every generated verdict must link to a verified URL in the retrieved context chunks.
- **Confidence Calibration**: Multi-factor scoring factors in source credibility tier, document recency, and evidence coverage.
