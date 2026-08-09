# EcoVerify — Data Flow Specification

**Document**: `docs/architecture/data-flow.md`  

---

## 1. End-to-End Data Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Web as React Web App
    participant API as FastAPI Server
    participant WS as WebSocket Manager
    participant Agents as 7-Agent Engine
    participant VDB as ChromaDB Vector Store
    participant ExtAPI as EPA / SEC / News APIs

    User->>Web: Input Company Name / URL
    Web->>API: POST /api/v1/analyze
    API-->>Web: 202 Accepted { analysis_id, ws_url }
    Web->>WS: Connect /ws/analyze/{id}
    
    API->>Agents: Trigger Analysis Pipeline
    Agents->>WS: Event: "1. Claim Extractor Active"
    Agents->>Agents: Extract Claims from Web Text
    
    Agents->>WS: Event: "2. Evidence Hunter Active"
    Agents->>ExtAPI: Query EPA ECHO & SEC EDGAR
    ExtAPI-->>Agents: Return Compliance Documents
    Agents->>VDB: Embed & Index Document Chunks
    
    Agents->>WS: Event: "3. Source Credibility Evaluator Active"
    Agents->>Agents: Assign Tier 1-4 Authority Weights
    
    Agents->>WS: Event: "4. Contradiction Detector Active"
    Agents->>Agents: Compare Claim Metrics vs Evidence Numbers
    
    Agents->>WS: Event: "5. RAG Reasoner Active"
    Agents->>VDB: Vector Search Relevant Evidence
    VDB-->>Agents: Return Context Chunks
    Agents->>Agents: Compute RAG Verdict & Confidence
    
    Agents->>WS: Event: "6. Trust Scorer Engine Active"
    Agents->>Agents: Calculate Trust Score (0-100)
    
    Agents->>WS: Event: "7. Report Generator Active"
    Agents->>WS: Event: "Analysis Complete" + Full Payload
    WS-->>Web: Stream Final Report Card JSON
    Web-->>User: Render Interactive GreenCheck Report Card
```
