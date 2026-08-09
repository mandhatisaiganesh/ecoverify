# Security & Responsible Disclosure Policy

## Reporting Security Issues
If you discover a potential security vulnerability within EcoVerify (such as API key exposure, prompt injection vulnerability, or rate limit bypass), please report it responsibly by emailing **security@ecoverify-project.org** (or contacting team leads directly during the hackathon).

**Do NOT open a public GitHub issue for security vulnerabilities.**

## Data & Responsible AI Guarantees
1. **Public Data Only**: EcoVerify exclusively accesses public regulatory records (EPA ECHO, SEC EDGAR) and news feeds. No personal data or non-public corporate data is collected or processed.
2. **API Credential Protection**: API keys must always be stored in environment variables (`.env`) and never committed to git repositories.
3. **Prompt Injection Protection**: Input search text is sanitized using Pydantic schema validation prior to vector store retrieval and LLM prompt insertion.
4. **No Synthetic Evidence**: Demo datasets are clearly tagged (`DATA SOURCE: PRE-INDEXED DEMONSTRATION CORPUS`) to prevent misleading output generation.
