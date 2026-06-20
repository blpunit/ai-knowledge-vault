from app.database.session import Base
from app.database.session import engine

from app.models.document import Document
from app.models.tag import Tag

from app.models.document_version import (
    DocumentVersion
)

print("Creating tables...")

Base.metadata.create_all(bind=engine)

print("Done!")