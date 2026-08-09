# EcoVerify — Threat Model & Security Boundaries

**Document**: `docs/architecture/threat-model.md`  

---

## Threat Matrix

| Threat Category | Potential Attack Vector | Impact | Mitigation Strategy |
|-----------------|-------------------------|--------|---------------------|
| **Prompt Injection** | Malicious text embedded in target company web page attempting to hijack LLM instructions. | High | Input text is sanitized, wrapped in explicit XML data delimiters, and passed to RAG prompts strictly as untrusted external data. |
| **API Throttling / Denial of Service** | Bot flooding `/api/v1/analyze` to exhaust EPA/SEC API rate limits. | Medium | SlowAPI rate limiting (10 requests/hour per IP); response caching in SQLite for 24 hours. |
| **Malicious Evidence Injection** | Adversary publishing fake news articles to manipulate claim verdicts. | Medium | Agent 3 Source Credibility Evaluator weights independent news lower (0.6) than Tier 1 official government databases (1.0). |
| **SSRF via Web Scraper** | User submitting internal IP addresses (`http://169.254.169.254`) in URL input. | High | URL validation restricts scraping target to public `http` and `https` domains; blocks private IP ranges (RFC 1918). |
| **API Key Leakage** | Committing Gemini or NewsAPI keys to git repository. | High | Environment variables (`.env`) loaded via `python-dotenv`; `.gitignore` rules enforced; CI secret scanner step. |
