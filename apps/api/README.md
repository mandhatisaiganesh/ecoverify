# EcoVerify API Backend Service (`apps/api`)

**Component**: REST & WebSocket API Server  
**Tech Stack**: Python 3.11+, FastAPI, Uvicorn, SlowAPI, WebSockets, Pydantic  

## Overview
This directory will contain the FastAPI backend server for EcoVerify.

## Planned Endpoints (Hackathon Execution Aug 15–16)
- `POST /api/v1/analyze`: Ingest company verification requests
- `GET /api/v1/analyze/{id}`: Fetch analysis status & report card JSON
- `WS /ws/analyze/{id}`: Real-time agent status event streaming
- `GET /api/v1/health`: API health & service connectivity check

## Development Notice
Per hackathon rules prohibiting pre-existing projects, application source code will be created starting **August 15, 2026**.
