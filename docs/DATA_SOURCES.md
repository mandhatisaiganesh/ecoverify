# EcoVerify — Data Sources & Integrity Specification

**Hackathon**: 2nd NextGen Hackathon 2026 (ACM Fremont Chapter × SCRS)  
**Document**: `docs/DATA_SOURCES.md`  

---

## Authoritative Data Sources

EcoVerify queries public, authoritative databases structured into four credibility tiers:

### Tier 1: Statutory Government Compliance Databases (Weight: 1.0)
- **EPA ECHO (Environmental Compliance History Online)**:
  - *Data Ingested*: Facility Registry Service (FRS) IDs, Clean Air Act (CAA) permits, Clean Water Act (CWA) discharge permits, TRI annual toxic chemical release inventories.
  - *Access Protocol*: Public REST API (`https://echo.epa.gov/tools/web-services`).
- **SEC EDGAR (Electronic Data Gathering, Analysis, and Retrieval)**:
  - *Data Ingested*: Form 10-K (Annual Reports), Form 8-K (Current Reports), Item 1A Risk Factors, climate disclosures.
  - *Access Protocol*: Public Full-Text Search REST API (`https://www.sec.gov/edgar/sec-api-documentation`).

### Tier 2: Statutory Corporate Filings (Weight: 0.9)
- **Official Corporate Sustainability Reports**:
  - *Data Ingested*: Scraped sustainability pages, PDF annual ESG reports, official press releases.
  - *Access Protocol*: Async HTTP web scraping (`httpx` + `BeautifulSoup`).

### Tier 3: Independent Investigative Media (Weight: 0.6)
- **NewsAPI / Public News Feeds**:
  - *Data Ingested*: Investigative reporting, regulatory enforcement news, environmental litigation coverage.
  - *Access Protocol*: NewsAPI REST Endpoints (`https://newsapi.org`).

### Tier 4: Self-Published Marketing Claims (Weight: 0.2)
- **Unverified Marketing Copy**:
  - *Data Ingested*: Product packaging tags, promotional advertisements.

---

## Controlled Benchmark Corpus (Fallback Mode)
To ensure reliable, fail-safe execution during live judging without network latency risks:
- Local pre-indexed ChromaDB vector store containing cached EPA ECHO, SEC EDGAR, and news files for benchmark test companies (`Global EcoTextiles Inc.`, `Patagonia`, `Chevron`, `Tesla`).
- UI indicator explicitly flags fallback mode (`DATA SOURCE: PRE-INDEXED DEMONSTRATION CORPUS`).
