from hatchet_client import hatchet
from workflows.document_ingestion import process_document, process_async_document, document_workflow

def main() -> None:
    worker = hatchet.worker("rag-ingestion-worker", slots=1, workflows=[process_document, process_async_document, document_workflow])
    worker.start()

if __name__ == "__main__":
    main()