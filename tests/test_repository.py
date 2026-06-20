from app.database.session import SessionLocal
from app.models.document import Document
from app.repositories.document_repository import DocumentRepository


db = SessionLocal()

repo = DocumentRepository(db)


document = Document(
    title="AI Engineering Roadmap",
    filename="roadmap.pdf",
    storage_provider="mega",
    storage_path="/knowledge_vault/roadmap.pdf"
)


created_document = repo.create(document)

print(created_document.id)

db.close()

