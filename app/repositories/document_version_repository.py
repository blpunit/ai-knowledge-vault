from sqlalchemy.orm import Session

from app.models.document_version import (
    DocumentVersion
)


class DocumentVersionRepository:

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def create(
        self,
        version: DocumentVersion
    ):

        self.db.add(version)

        self.db.commit()

        self.db.refresh(version)

        return version

    def get_versions(
        self,
        document_id: int
    ):

        return (
            self.db.query(
                DocumentVersion
            )
            .filter(
                DocumentVersion.document_id
                == document_id
            )
            .order_by(
                DocumentVersion.version_number
            )
            .all()
        )
    

    def delete_versions(
        self,
        document_id: int
    ):

        versions = (
            self.db.query(
                DocumentVersion
            )
            .filter(
                DocumentVersion.document_id
                == document_id
            )
            .all()
        )

        for version in versions:

            self.db.delete(version)

        self.db.commit()