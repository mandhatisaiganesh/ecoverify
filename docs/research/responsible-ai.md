# Research Documentation — Responsible AI & Defamation Safety

**Document**: `docs/research/responsible-ai.md`  

---

## Ethics & Responsible AI Guarantees

1. **Hallucination Prevention**: Reasoning is strictly constrained to retrieved ChromaDB context chunks.
2. **Uncertainty & Data Gaps**: Claims lacking public evidence are marked `UNVERIFIED` (Confidence: 0-40%) rather than falsely judged.
3. **Defamation Safety**: EcoVerify outputs factual citations (*"Contradicted by EPA ECHO Facility Record #110043889102"*) rather than subjective personal accusations.
4. **Honest Fallback Disclosure**: Pre-indexed demo datasets explicitly display `DATA SOURCE: PRE-INDEXED DEMONSTRATION CORPUS`.
