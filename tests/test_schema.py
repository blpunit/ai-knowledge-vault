from app.schemas.document import DocumentCreate

document = DocumentCreate(
    title="Python Notes",
    filename="python.pdf",
    storage_provider="mega",
    storage_path="/notes/python.pdf"
)

print(document)