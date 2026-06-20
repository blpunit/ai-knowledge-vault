from fastapi import HTTPException

from app.models.document import Document
from app.repositories.document_repository import DocumentRepository
from app.storage.local_storage import LocalStorageService

from app.repositories.tag_repository import (
    TagRepository
)

from app.models.document_version import (
    DocumentVersion
)


class DocumentService:

    def __init__(
        self,
        repository,
        storage_service,
        version_repository
    ):
        self.repository = repository

        self.storage_service = storage_service

        self.version_repository = (
            version_repository
        )

    def create_document(
        self,
        title: str,
        filename: str,
        storage_provider: str,
        storage_path: str
    ):

        existing_document = (
            self.repository.get_by_filename(
                filename
            )
        )

        if existing_document:

            raise HTTPException(
                status_code=400,
                detail="Filename already exists"
            )

        document = Document(
            title=title,
            filename=filename,
            storage_provider=storage_provider,
            storage_path=storage_path
        )

        return self.repository.create(document)

    def get_document(
        self,
        document_id: int
    ):

        document = self.repository.get_by_id(
            document_id
        )

        if not document:

            raise HTTPException(
                status_code=404,
                detail="Document not found"
            )

        return document

    def get_all_documents(self):

        return self.repository.get_all()

    def upload_document(
        self,
        title: str,
        filename: str,
        file_bytes: bytes
    ):

        existing_document = (
            self.repository.get_by_filename(
                filename
            )
        )

        saved_path = (
            self.storage_service.save_file(
                filename,
                file_bytes
            )
        )

        # First upload
        if not existing_document:

            document = Document(
                title=title,
                filename=filename,
                storage_provider="local",
                storage_path=saved_path,
                version=1
            )

            document = (
                self.repository.create(
                    document
                )
            )

            version = DocumentVersion(
                document_id=document.id,
                version_number=1,
                filename=filename,
                storage_path=saved_path
            )

            self.version_repository.create(
                version
            )

            return document

        # New version upload

        existing_document.version += 1

        existing_document.storage_path = (
            saved_path
        )

        self.repository.db.commit()

        self.repository.db.refresh(
            existing_document
        )

        version = DocumentVersion(
            document_id=existing_document.id,
            version_number=existing_document.version,
            filename=filename,
            storage_path=saved_path
        )

        self.version_repository.create(
            version
        )

        return existing_document
    
    def get_document_file(
        self,
        document_id: int
    ):

        document = self.repository.get_by_id(
            document_id
        )

        if not document:

            raise HTTPException(
                status_code=404,
                detail="Document not found"
            )

        return document
    
    def get_versions(
        self,
        document_id: int
    ):

        return (
            self.version_repository
            .get_versions(
                document_id
            )
        )
    
    def search_documents(
        self,
        title: str
    ):

        return self.repository.search_by_title(
            title
        )
    
    def add_tag_to_document(
        self,
        document_id: int,
        tag_id: int
    ):

        document = (
            self.repository.get_by_id(
                document_id
            )
        )

        if not document:

            raise HTTPException(
                status_code=404,
                detail="Document not found"
            )

        tag = (
            self.tag_repository.get_by_id(
                tag_id
            )
        )

        if not tag:

            raise HTTPException(
                status_code=404,
                detail="Tag not found"
            )

        if tag in document.tags:

            raise HTTPException(
                status_code=400,
                detail="Tag already attached"
            )

        document.tags.append(tag)

        self.repository.update()

        return document
    
    def get_documents_by_tag(
        self,
        tag_name: str
    ):

        return (
            self.repository.get_by_tag(
                tag_name
            )
        )
    
    def delete_document(
        self,
        document_id: int
    ):

        document = (
            self.repository.get_by_id(
                document_id
            )
        )

        if not document:

            raise HTTPException(
                status_code=404,
                detail="Document not found"
            )

        # delete current file

        self.storage_service.delete_file(
            document.storage_path
        )

        # delete version files

        versions = (
            self.version_repository
            .get_versions(
                document_id
            )
        )

        for version in versions:

            self.storage_service.delete_file(
                version.storage_path
            )

        self.version_repository.delete_versions(
            document_id
        )

        self.repository.delete(
            document
        )

        return {
            "message":
            "Document deleted"
        }