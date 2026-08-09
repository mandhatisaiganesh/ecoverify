# EcoVerify — API Specification

## Base URL

- **Development**: `http://localhost:8000`
- **Production**: `https://ecoverify-api.railway.app`

## Authentication

No authentication required for MVP. Rate limiting applied per IP address.

---

## Endpoints

### Health Check

```
GET /api/v1/health
```

**Response 200:**
```json
{
  "status": "healthy",
  "version": "0.1.0",
  "services": {
    "database": "connected",
    "gemini": "connected",
    "epa_echo": "reachable",
    "sec_edgar": "reachable",
    "news_api": "reachable"
  }
}
```

---

### Start Analysis

```
POST /api/v1/analyze
Content-Type: application/json
```

**Request Body:**
```json
{
  "company_name": "Company X",
  "company_url": "https://companyx.com"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| company_name | string | ✅ | Company name to analyze |
| company_url | string | ❌ | Company website URL (auto-discovered if not provided) |

**Response 202 (Accepted):**
```json
{
  "analysis_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "running",
  "company_name": "Company X",
  "websocket_url": "/ws/analyze/a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "estimated_time_seconds": 90
}
```

**Error 429 (Rate Limited):**
```json
{
  "error": "rate_limit_exceeded",
  "message": "Maximum 10 analyses per hour. Try again in 42 minutes.",
  "retry_after_seconds": 2520
}
```

---

### Get Analysis Results

```
GET /api/v1/analyze/{analysis_id}
```

**Response 200 (Completed):**
```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "company_name": "Company X",
  "company_url": "https://companyx.com",
  "status": "completed",
  "trust_score": 42,
  "summary": "Evidence suggests significant inconsistencies between Company X's sustainability claims and public records.",
  "data_coverage": {
    "epa_echo": true,
    "sec_edgar": true,
    "news_api": true,
    "website": true
  },
  "claims": [
    {
      "id": "claim-uuid-1",
      "text": "Carbon neutral operations by 2025",
      "source_url": "https://companyx.com/sustainability",
      "category": "emissions",
      "verdict": "contradicted",
      "confidence": 0.87,
      "reasoning": "EPA ECHO records for Company X facilities show a 23% increase in greenhouse gas emissions from 2023-2025, directly contradicting the carbon neutrality claim.",
      "evidence": [
        {
          "id": "ev-uuid-1",
          "source_type": "epa",
          "source_url": "https://echo.epa.gov/detailed-facility-report?fid=...",
          "title": "EPA ECHO Facility Compliance Report",
          "content": "Facility emissions data shows 145,000 metric tons CO2e in 2025, up from 118,000 in 2023.",
          "relevance_score": 0.95
        }
      ]
    }
  ],
  "created_at": "2026-08-15T10:00:00Z",
  "completed_at": "2026-08-15T10:01:30Z"
}
```

**Response 200 (Still Running):**
```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "running",
  "progress": {
    "current_agent": "evidence_investigator",
    "claims_found": 6,
    "evidence_gathered": 8,
    "claims_analyzed": 0
  }
}
```

---

### Download PDF Report

```
GET /api/v1/analyze/{analysis_id}/pdf
```

**Response 200:** PDF binary stream
**Response 404:** Analysis not found or not completed

---

### WebSocket — Real-time Agent Feed

```
WS /ws/analyze/{analysis_id}
```

**Server → Client Messages:**

```json
{"type": "agent_start", "agent": "claim_extractor", "timestamp": "..."}
{"type": "agent_update", "agent": "claim_extractor", "action": "scanning", "detail": "Scanning sustainability page...", "timestamp": "..."}
{"type": "agent_update", "agent": "claim_extractor", "action": "found", "detail": "Found 6 environmental claims", "timestamp": "..."}
{"type": "agent_complete", "agent": "claim_extractor", "timestamp": "..."}
{"type": "agent_start", "agent": "evidence_investigator", "timestamp": "..."}
{"type": "agent_update", "agent": "evidence_investigator", "action": "querying", "detail": "Querying EPA ECHO database...", "timestamp": "..."}
{"type": "agent_update", "agent": "evidence_investigator", "action": "found", "detail": "Found 3 EPA compliance records", "timestamp": "..."}
{"type": "agent_complete", "agent": "evidence_investigator", "timestamp": "..."}
{"type": "agent_start", "agent": "analysis_agent", "timestamp": "..."}
{"type": "agent_update", "agent": "analysis_agent", "action": "analyzing", "detail": "Evaluating claim 1/6: 'Carbon neutral operations'", "timestamp": "..."}
{"type": "agent_complete", "agent": "analysis_agent", "timestamp": "..."}
{"type": "analysis_complete", "trust_score": 42, "claims_count": 6, "timestamp": "..."}
```

---

## Error Responses

All errors follow this format:
```json
{
  "error": "error_code",
  "message": "Human-readable error description",
  "detail": "Technical detail for debugging (optional)"
}
```

| Status | Error Code | Description |
|--------|-----------|-------------|
| 400 | invalid_input | Invalid company name or URL |
| 404 | not_found | Analysis ID doesn't exist |
| 429 | rate_limit_exceeded | Too many requests |
| 500 | internal_error | Server error |
| 503 | service_unavailable | External API unreachable |

---

## Rate Limits

| Tier | Limit |
|------|-------|
| Free (MVP) | 10 analyses per hour per IP |
| WebSocket | 1 concurrent connection per analysis |
