from hatchet_sdk import Context, EmptyModel
from pydantic import BaseModel
from hatchet_client import hatchet

class DocumentInput(BaseModel):
    file_path: str
    file_type: str
    document_id: str

# Task simple como en el ejemplo de Hatchet
@hatchet.task(name="process-document")
def process_document(input: DocumentInput, ctx: Context) -> dict:
    print(f"Processing document: {input.document_id}")
    print(f"File: {input.file_path}, Type: {input.file_type}")
    return {"status": "processed", "document_id": input.document_id}

# Task para eventos (siguiendo el patrón del repo ejemplo)
@hatchet.task(name="process-async-document")
def process_async_document(input: EmptyModel, ctx: Context) -> dict:
    data = ctx.workflow_input
    document_id = data.get('document_id')
    file_path = data.get('file_path')
    file_type = data.get('file_type')

    print(f"[ASYNC] Processing document: {document_id}")
    print(f"[ASYNC] File: {file_path}, Type: {file_type}")

    return {
        "document_id": document_id,
        "status": "async_processed",
        "message": "Document processed asynchronously"
    }

# Workflow para manejar el evento "document:uploaded"
document_workflow = hatchet.workflow(name="document-workflow", on_events=["document:uploaded"])

@document_workflow.task()
def process_uploaded_document(input: EmptyModel, ctx: Context) -> dict:
    data = ctx.workflow_input
    document_id = data.get('document_id')
    file_path = data.get('file_path')
    file_type = data.get('file_type')

    print(f"[ASYNC] Processing document: {document_id}")
    print(f"[ASYNC] File: {file_path}, Type: {file_type}")

    return {
        "document_id": document_id,
        "status": "async_processed",
        "message": "Document processed asynchronously"
    }