import asyncio
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from workflows.document_ingestion import process_document, DocumentInput
import uuid
import os

app = FastAPI(title="RAG Multimodal Ingestion API")

@app.post("/upload/sync")
async def upload_sync(file: UploadFile = File(...)):
    """Procesamiento síncrono - espera el resultado"""
    if not file:
        raise HTTPException(status_code=400, detail="No file uploaded")

    document_id = str(uuid.uuid4())
    file_path = f"/tmp/{document_id}_{file.filename}"

    try:
        # Guardar archivo
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)

        # Procesar sincrónamente con Hatchet
        input_data = DocumentInput(
            file_path=file_path,
            file_type=file.content_type or "application/octet-stream",
            document_id=document_id
        )

        print(f"Processing sync: {document_id}")
        result = await process_document.aio_run(input_data)

        return {
            "message": "Processed synchronously",
            "document_id": document_id,
            "result": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

@app.post("/upload/async")
async def upload_async(file: UploadFile = File(...)):
    """Procesamiento asíncrono real con Hatchet workflow"""
    if not file:
        raise HTTPException(status_code=400, detail="No file uploaded")

    document_id = str(uuid.uuid4())
    file_path = f"/tmp/{document_id}_{file.filename}"

    try:
        # Guardar archivo
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)

        # Disparar workflow asíncrono con evento
        from hatchet_client import hatchet

        event_data = {
            "file_path": file_path,
            "file_type": file.content_type or "application/octet-stream",
            "document_id": document_id
        }

        print(f"Triggering async workflow for: {document_id}")

        # Corregir la sintaxis del evento
        event_result = hatchet.event.push(
            "document:uploaded",  # Solo el nombre del evento
            event_data           # Los datos como segundo parámetro
        )

        return {
            "message": "Document queued for async processing",
            "document_id": document_id,
            "status": "queued",
            "event_id": str(event_result) if event_result else "unknown",
            "check_status": f"/status/{document_id}"
        }

    except Exception as e:
        print(f"Error: {str(e)}")  # Para debug
        raise HTTPException(status_code=500, detail=f"Failed to queue document: {str(e)}")

@app.get("/status/{document_id}")
async def get_status(document_id: str):
    """Consultar estado del procesamiento (por implementar completamente)"""
    # Por ahora retorna mock status
    # En una implementación real, consultaríamos Hatchet o una DB
    return {
        "document_id": document_id,
        "status": "processing",
        "message": "Status tracking will be implemented with workflow run tracking"
    }

@app.get("/")
async def root():
    return {
        "message": "RAG Multimodal Ingestion API",
        "endpoints": {
            "sync": "/upload/sync",
            "async": "/upload/async",
            "status": "/status/{document_id}",
            "docs": "/docs"
        }
    }

def main():
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    main()