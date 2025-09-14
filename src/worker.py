from hatchet_client import hatchet
from workflows.document_ingestion import process_document, async_workflow
#from workflows.document_ingestion import process_async_document
def main() -> None:
    worker = hatchet.worker("rag-ingestion-worker", slots=1, workflows=[process_document, process_async_document])
    worker.start()

if __name__ == "__main__":
    main()