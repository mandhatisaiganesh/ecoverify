# EcoVerify — Competitive Analysis & Novelty Verification

**Hackathon**: 2nd NextGen Hackathon 2026 (ACM Fremont Chapter × SCRS)  
**Document**: `docs/COMPETITIVE_ANALYSIS.md`  
**Date**: August 9, 2026  

---

## Executive Overview

As of 2026, regulatory scrutiny around corporate sustainability has intensified worldwide under the EU Corporate Sustainability Reporting Directive (CSRD), the EU Green Claims Directive, and US SEC climate disclosure rules. A market of enterprise software, risk intelligence, and carbon accounting platforms has emerged.

To ensure strict academic and technical rigor, **EcoVerify does not claim to be the "world's first" or "only" environmental software**. Instead, EcoVerify addresses a distinct functional gap: **external, automated multi-agent fact-checking of public corporate claims against independent government and regulatory compliance databases**.

---

## 1. Competitive Landscape Matrix

| System / Category | Primary Focus | Primary Data Source | Target Customer | Limitations in Claim Verification |
|-------------------|---------------|---------------------|-----------------|-----------------------------------|
| **Enterprise Carbon Platforms** *(Persefoni, Watershed, CO2 AI, Workiva)* | Internal carbon accounting, GHG protocol measurement | Internal ERP, utility bills, vendor self-reports | Corporations reporting on themselves | **Self-Reporting Bias**: Designed to help companies publish disclosures, not to audit or fact-check public marketing from the outside. |
| **ESG Risk Intelligence** *(RepRisk, Sustainalytics, MSCI ESG)* | Investment portfolio risk scoring, media monitoring | Media articles, court records, macro ESG metrics | Institutional investors ($50K-$100K/yr) | **High-Level Aggregation**: Produces aggregate risk scores (0-100), lacking claim-by-claim line-item cross-referencing or consumer access. |
| **Corporate Disclosure Platforms** *(CDP, GRI, ISSB)* | Standardized voluntary disclosure collection | Self-submitted questionnaires | Regulatory & industry bodies | **Voluntary Participation**: Companies choose what to disclose. Omits non-disclosing companies or unverified marketing statements. |
| **AI Disclosure Scanners** *(Manifest Climate, SustainAI)* | Regulatory alignment scanning (CSRD, TCFD) | Corporate PDF reports | Corporate compliance officers | **Document-Bound**: Checks if a report complies with framework structure; does not cross-reference against external EPA compliance databases. |
| **Satellite Asset Validation** *(Climate TRACE, ESA GreenClaims)* | Physical asset emission measurement | Remote sensing, satellite imagery | Climate researchers & governments | **Macro Physical Measurement**: Measures plume/land emissions; does not parse natural language marketing claims or SEC filings. |
| **EcoVerify (Our Solution)** | **Claim-level multi-agent fact-checking** | **Scraped web claims cross-referenced with EPA ECHO, SEC EDGAR, NewsAPI** | **Consumers, Journalists, Analysts, ESG Researchers** | **Public Data Dependent**: Constrained by availability of government compliance filings. |

---

## 2. Existing Systems vs. EcoVerify

### Category 1: Enterprise Carbon Accounting (Persefoni, Watershed, CO2 AI)
- **EXISTING SYSTEMS → WHAT THEY DO**: Ingest internal enterprise operational data (energy bills, supply chain invoices) to help corporate ESG teams compute Scope 1, 2, and 3 emissions and publish sustainability reports.
- **ECOVERIFY → WHAT IT ADDS**: Acts from the **outside in**. Instead of helping a company measure itself, EcoVerify extracts public promises (e.g., "100% recycled packaging by 2025") and autonomously searches federal compliance databases (EPA ECHO, SEC EDGAR) to verify if operational realities match public claims.

### Category 2: ESG Risk Intelligence (RepRisk, Sustainalytics)
- **EXISTING SYSTEMS → WHAT THEY DO**: Monitor global news and regulatory actions to produce macro ESG risk ratings for hedge funds and asset managers at high subscription costs.
- **ECOVERIFY → WHAT IT ADDS**: Operates at the **micro-claim level** with **transparent evidence chains**. Rather than outputting an opaque 3-digit score, EcoVerify isolates specific sentences, evaluates supporting vs. contradicting evidence, assigns confidence levels, and displays the exact source document to end-users for free.

### Category 3: AI Compliance Readers (Manifest Climate, SustainAI)
- **EXISTING SYSTEMS → WHAT THEY DO**: Parse corporate sustainability PDFs to check whether disclosures align with TCFD or CSRD frameworks.
- **ECOVERIFY → WHAT IT ADDS**: Combines **multi-agent orchestration with external cross-verification**. EcoVerify does not assume the text inside a PDF is true; it uses a 7-agent pipeline to actively search external government databases for contradictory evidence (e.g., EPA violation notices or SEC 10-K risk factor disclosures).

---

## 3. Precise Technical & Product Differentiation

```
                       DATA ACCESS & POSITIONING
                                  ▲
                                  │
                       External / Adversarial
                                  │
                                  │       ┌───────────────────────┐
                                  │       │      EcoVerify        │
                                  │       │  (Multi-Agent Claim   │
                                  │       │   Verification)       │
                                  │       └───────────────────────┘
                                  │
    Consumer / Public ◄───────────┼───────────► Enterprise / B2B
    Accessible                    │             ($50,000+/year)
                                  │
           ┌──────────────────┐   │   ┌───────────────────────┐
           │ Climate TRACE    │   │   │ RepRisk, Sustainalytics│
           │ (Satellite Data) │   │   │ Manifest Climate      │
           └──────────────────┘   │   └───────────────────────┘
                                  │
                       Internal / Self-Reported
                                  ▼
```

### 1. Architectural Differentiation: 7-Agent Pipeline vs. Single-Prompt LLM
Generic LLMs (like standard ChatGPT prompts) suffer from temporal cutoffs, hallucination of citations, and inability to systematically perform multi-step web scraping, API querying, and contradiction logic simultaneously. EcoVerify's 7 specialized agents separate concerns strictly (Extraction → Retrieval → Credibility → Contradiction → Reasoning → Scoring → Reporting), ensuring deterministic control and zero hallucinated citations.

### 2. Verification Protocol: Grounded Evidence Retrieval (RAG)
EcoVerify indexes fetched EPA, SEC, and news documents into ChromaDB. The Environmental Reasoning Agent evaluates claim veracity strictly using retrieved context chunks, outputting standardized verdicts (`SUPPORTED`, `MISLEADING`, `UNVERIFIED`, `CONTRADICTED`) along with direct URL evidence trails.

### 3. Open Data Integration
EcoVerify utilizes open public data sources—EPA ECHO (Environmental Compliance History Online), SEC EDGAR (Electronic Data Gathering, Analysis, and Retrieval), and public news feeds—democratizing access to corporate accountability without requiring $50,000+ enterprise subscriptions.

---

## 4. Summary of Value Addition

EcoVerify does not replace carbon accounting or regulatory reporting software; it provides the **missing verification layer** between corporate public communications and public environmental compliance databases, empowering consumers, journalists, and researchers with transparent, evidence-backed clarity.
