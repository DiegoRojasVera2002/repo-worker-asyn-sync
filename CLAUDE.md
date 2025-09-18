# RAG Multimodal Ingestion Project

## Project Overview
This is a RAG (Retrieval Augmented Generation) multimodal data ingestion system built with:
- **FastAPI**: REST API for file uploads and processing
- **Hatchet SDK**: Workflow orchestration for async/sync processing
- **Python 3.10+**: Core runtime

## Architecture
- `src/main.py`: FastAPI server with sync/async endpoints
- `src/worker.py`: Hatchet worker that processes document workflows
- `src/hatchet_client.py`: Hatchet SDK client configuration
- `src/workflows/document_ingestion.py`: Document processing workflows
- `src/services/`: Service layer (document processing logic)

## Commands

### Run API Server
```bash
uv run python src/main.py
```
Starts FastAPI server on http://localhost:8000

### Run Worker
```bash
uv run python src/worker.py
```
Starts Hatchet worker to process document workflows

## Development Workflow
1. **Start worker first**: `uv run python src/worker.py`
2. **Start API**: `uv run python src/main.py`
3. **API available at**: http://localhost:8000
4. **API docs at**: http://localhost:8000/docs

## API Endpoints
- `POST /upload/sync`: Synchronous document processing (waits for result)
- `POST /upload/async`: Asynchronous processing (returns immediately, uses Hatchet events)
- `GET /status/{document_id}`: Check processing status
- `GET /`: API info and available endpoints

## Workflows
- `process_document`: Direct sync processing task
- `process_async_document`: Event-driven async processing task

## Environment
Requires `.env` file with Hatchet configuration (loaded by hatchet_client.py)

## Dependencies
- hatchet-sdk>=1.17.0
- fastapi>=0.104.0
- uvicorn[standard]>=0.24.0
- python-multipart>=0.0.6
- aiofiles>=23.2.0