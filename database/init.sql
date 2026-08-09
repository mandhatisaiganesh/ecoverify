-- EcoVerify Database Schema
-- SQLite for MVP, PostgreSQL for production

CREATE TABLE IF NOT EXISTS analyses (
    id TEXT PRIMARY KEY,
    company_name TEXT NOT NULL,
    company_url TEXT,
    status TEXT DEFAULT 'pending',
    trust_score REAL,
    summary TEXT,
    data_coverage TEXT,  -- JSON string
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS claims (
    id TEXT PRIMARY KEY,
    analysis_id TEXT REFERENCES analyses(id),
    claim_text TEXT NOT NULL,
    source_url TEXT,
    category TEXT,
    verdict TEXT,
    confidence REAL,
    reasoning TEXT
);

CREATE TABLE IF NOT EXISTS evidence (
    id TEXT PRIMARY KEY,
    claim_id TEXT REFERENCES claims(id),
    source_type TEXT,
    source_url TEXT,
    title TEXT,
    content TEXT,
    relevance_score REAL,
    retrieved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS agent_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    analysis_id TEXT REFERENCES analyses(id),
    agent_name TEXT NOT NULL,
    action TEXT NOT NULL,
    detail TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_claims_analysis ON claims(analysis_id);
CREATE INDEX IF NOT EXISTS idx_evidence_claim ON evidence(claim_id);
CREATE INDEX IF NOT EXISTS idx_logs_analysis ON agent_logs(analysis_id);
