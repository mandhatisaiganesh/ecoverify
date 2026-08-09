# EcoVerify — Standardized Demo Flow Specification

**Hackathon**: 2nd NextGen Hackathon 2026 (ACM Fremont Chapter × SCRS)  
**Document**: `docs/DEMO_FLOW.md`  
**Date**: August 9, 2026  

---

## 1. Executive Summary & Demo Philosophy

In a hackathon live demo, judges must understand the product value within **30 seconds**. 

EcoVerify provides a **deterministic, evidence-backed demonstration flow** that transitions from an opaque corporate marketing statement to a multi-agent verification investigation, culminating in a visual **GreenCheck Report Card** with standardized verdicts:

- 🟢 **`SUPPORTED`**: Public evidence directly validates the claim.
- 🟡 **`MISLEADING`**: Claim uses cherry-picked data, vague terminology, or omits negative context.
- ⚪ **`UNVERIFIED`**: Insufficient public regulatory data exists to confirm or deny.
- 🔴 **`CONTRADICTED`**: Official regulatory records directly contradict the claim.

---

## 2. Standardized Step-by-Step Flow

```
┌──────────────────────────────────────────────────────────────────────────┐
│ STEP 1: USER INPUT (5 seconds)                                            │
│ User enters company name: "Global EcoTextiles Inc."                       │
│ Selects target URL: "https://globalecotextiles-demo.com/sustainability"   │
└────────────────────────────────────┬─────────────────────────────────────┘
                                     │
┌────────────────────────────────────▼─────────────────────────────────────┐
│ STEP 2: 7-AGENT MULTI-STAGE PIPELINE RUNS (30-40 seconds)                  │
│ • Claim Extraction Agent → Finds 4 discrete claims                        │
│ • Evidence Retrieval Agent → Queries EPA ECHO, SEC EDGAR, NewsAPI        │
│ • Source Credibility Agent → Assigns Tier 1-4 weights                     │
│ • Contradiction Detection Agent → Flags metric conflicts                  │
│ • Environmental Reasoning Agent → Evaluates RAG context                   │
│ • Verification & Scoring Agent → Computes Trust Score (38/100)            │
│ • Report Generation Agent → Formats GreenCheck Report Card                │
└────────────────────────────────────┬─────────────────────────────────────┘
                                     │
┌────────────────────────────────────▼─────────────────────────────────────┐
│ STEP 3: INTERACTIVE REPORT CARD OUTPUT (45 seconds)                       │
│ Visual Trust Score (38/100 - HIGH RISK) + Line-Item Verdict Breakdown     │
│ Deep-Dive Click on Contradicted Claim → Displays EPA ECHO Evidence Trail │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## 3. The Killer Demonstration Case

### Target Entity: `Global EcoTextiles Inc.` (Controlled Benchmark Entity)

#### Claim 1: Carbon Emissions Target
- **Claim Text**: *"We have achieved 100% net-zero carbon operations across all manufacturing facilities as of 2025."*
- **Source**: Company Sustainability Portal 2025
- **Retrieved Evidence**: EPA ECHO Facility Registry #110043889102; SEC Form 10-K Item 1A Risk Factors.
- **Evidence Detail**: EPA ECHO records indicate Facility #110043889102 emitted 142,000 Metric Tons CO2e in 2025 (up 18% from 2023). SEC 10-K filing notes: *"The company has not purchased verified carbon offsets to cover scope 1 facility emissions."*
- **Verdict**: 🔴 **`CONTRADICTED`**
- **Confidence**: **94%** (Tier 1 EPA ECHO Government Record)
- **Reasoning**: EPA ECHO facility records confirm active Scope 1 emissions, and SEC filings confirm no carbon offsets were retired, directly contradicting the net-zero operational claim.

#### Claim 2: Renewable Energy Usage
- **Claim Text**: *"Our primary US spinning mill operates on 100% solar energy."*
- **Source**: Press Release (June 2025)
- **Retrieved Evidence**: EPA Green Power Partnership Registry; Local Utility Interconnection Filing.
- **Evidence Detail**: EPA Green Power Partnership confirms 12,000 MWh solar PPA matching annual mill consumption.
- **Verdict**: 🟢 **`SUPPORTED`**
- **Confidence**: **91%** (Tier 1 EPA Partnership Filing)
- **Reasoning**: Federal Green Power Partnership data verifies solar power purchase agreement covering 100% of mill electricity consumption.

#### Claim 3: Water Recycling
- **Claim Text**: *"Our dye houses use eco-friendly water recovery systems."*
- **Source**: Marketing Brochure 2025
- **Retrieved Evidence**: Local EPA Clean Water Act Discharge Permit #NC004921.
- **Evidence Detail**: Permit indicates active discharge permit with standard wastewater treatment, but no quantitative recycling data is reported.
- **Verdict**: 🟡 **`MISLEADING`**
- **Confidence**: **78%** (Tier 1 EPA CWA Permit)
- **Reasoning**: The term "eco-friendly water recovery" implies zero-discharge or closed-loop recycling, whereas official Clean Water Act permits confirm standard municipal wastewater discharge.

#### Claim 4: Microplastic Elimination
- **Claim Text**: *"All synthetic garments feature zero microplastic shedding technology."*
- **Source**: Product Packaging Tag
- **Retrieved Evidence**: Public literature and regulatory index search.
- **Evidence Detail**: No testing records or standardized regulatory certifications exist in public databases for microplastic shedding.
- **Verdict**: ⚪ **`UNVERIFIED`**
- **Confidence**: **40%** (Data Coverage Gap)
- **Reasoning**: No independent government or peer-reviewed testing records exist in public databases for this specific proprietary technology.

---

## 4. Overall GreenCheck Report Card Output

```
┌──────────────────────────────────────────────────────────────────────────┐
│                   ECOVERIFY GREENCHECK REPORT CARD                       │
├──────────────────────────────────────────────────────────────────────────┤
│ COMPANY: Global EcoTextiles Inc.           DATE: August 2026             │
│ OVERALL TRUST SCORE: 38 / 100              RISK LEVEL: HIGH RISK (🔴)     │
│ DATA COVERAGE: 85% (EPA ECHO, SEC EDGAR, NewsAPI)                       │
├──────────────────────────────────────────────────────────────────────────┤
│ CLAIMS EVALUATED: 4                                                      │
│                                                                          │
│ 🔴 CONTRADICTED (1)  | 100% Net-Zero Operations                         │
│    └─ Evidence: EPA ECHO Facility #110043889102 shows +18% emissions    │
│                                                                          │
│ 🟢 SUPPORTED (1)     | 100% Solar Powered Spinning Mill                  │
│    └─ Evidence: EPA Green Power Partnership Solar PPA confirmed          │
│                                                                          │
│ 🟡 MISLEADING (1)    | Eco-Friendly Water Recovery Systems              │
│    └─ Evidence: EPA CWA Permit #NC004921 shows standard waste discharge  │
│                                                                          │
│ ⚪ UNVERIFIED (1)    | Zero Microplastic Shedding Technology             │
│    └─ Evidence: Insufficient public regulatory testing data              │
├──────────────────────────────────────────────────────────────────────────┤
│ VERIFICATION TRAIL: Click any claim to view original source documents     │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Controlled Evidence Corpus Disclosure (Demo Fallback)

To guarantee demo reliability during live hackathon evaluation (preventing API downtime, rate limits, or network latency during judging):

- **Primary Mode**: Live execution querying EPA ECHO REST API, SEC EDGAR Full-Text Search API, and NewsAPI.
- **Controlled Demo Corpus (Fallback)**: In the event of API throttling or connectivity loss, EcoVerify seamlessly switches to a pre-indexed, local ChromaDB evidence corpus containing cached EPA ECHO records, SEC 10-K filings, and news articles for benchmark test companies (`Global EcoTextiles Inc.`, `Patagonia`, `Chevron`, `Tesla`).
- **Transparency Statement**: The system explicitly displays a UI badge (`DATA SOURCE: LIVE API` vs `DATA SOURCE: PRE-INDEXED BENCHMARK CORPUS`), maintaining 100% honesty with hackathon judges.
