from app.database.session import SessionLocal

from app.repositories.document_repository import (
    DocumentRepository
)

from app.services.document_service import (
    DocumentService
)


db = SessionLocal()

repository = DocumentRepository(db)

service = DocumentService(repository)


new_document = service.create_document(
    title="FastAPI Notes",
    filename="fastapi_notes.pdf",
    storage_provider="mega",
    storage_path="/knowledge_vault/fastapi_notes.pdf"
)

print("\nCreated Document")
print(new_document.id)
print(new_document.title)


print("\nAll Documents")

documents = service.get_all_documents()

for document in documents:

    print(
        document.id,
        document.title
    )

db.close()