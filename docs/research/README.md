# Research Reproducibility & Evaluation Framework

**Document**: `docs/research/README.md`  

---

## 1. Research Questions
- **RQ1**: Can a multi-agent RAG pipeline accurately identify discrepancies between public corporate green claims and official EPA/SEC records?
- **RQ2**: Does authority tier weighting reduce verdict false-positive rates compared to unweighted retrieval?

## 2. Evaluation & Benchmark Methodology
- **Benchmark Dataset**: 50 corporate test cases (25 verified greenwashing cases litigated by FTC/regulators; 25 verified compliant companies).
- **Evaluation Metrics**:
  - Claim Extraction Recall (>85%)
  - Evidence Retrieval Precision (>90%)
  - Verdict Concordance with regulatory rulings (>85%)
  - Zero Memory Hallucinations (100% cited URL validation)

## 3. Experiment Logging Policy
All benchmark evaluation runs will log metrics in JSON format to `data/examples/eval_logs.json` for independent peer verification.
