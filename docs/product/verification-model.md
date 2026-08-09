# Product Specification — Verification & Verdict Model

**Document**: `docs/product/verification-model.md`  

---

## Verdict Taxonomy & Scoring Formula

Every analyzed claim is assigned one of four standardized verdicts:

### 1. 🟢 `SUPPORTED`
- **Definition**: Public evidence directly validates the claim statement and metrics.
- **Score Weight**: `1.0`

### 2. 🟡 `MISLEADING`
- **Definition**: Claim omits negative context, uses cherry-picked baselines, or exaggerates impact.
- **Score Weight**: `0.4`

### 3. ⚪ `UNVERIFIED`
- **Definition**: Insufficient public regulatory records exist in EPA/SEC/news databases to confirm or deny.
- **Score Weight**: `0.5`

### 4. 🔴 `CONTRADICTED`
- **Definition**: Official government compliance records or SEC filings directly conflict with claim metrics.
- **Score Weight**: `0.0`

---

## Overall Trust Score Formula

The overall GreenCheck Trust Score (0–100) is calculated deterministically:

$$\text{Trust Score} = 100 \times \frac{\sum_{i=1}^{N} \left( \text{VerdictWeight}_i \times \text{CredibilityWeight}_i \times \text{Confidence}_i \right)}{\sum_{i=1}^{N} \left( \text{CredibilityWeight}_i \times \text{Confidence}_i \right)}$$

Where:
- $\text{VerdictWeight} \in \{1.0, 0.4, 0.5, 0.0\}$
- $\text{CredibilityWeight} \in \{1.0, 0.9, 0.6, 0.2\}$ (Tier 1 to Tier 4)
- $\text{Confidence} \in [0.0, 1.0]$
