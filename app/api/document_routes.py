from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.repositories.document_repository import (
    DocumentRepository
)

from app.services.document_service import (
    DocumentService
)

from app.schemas.document import (
    DocumentCreate,
    DocumentResponse
)

from app.storage.local_storage import (
    LocalStorageService
)

from fastapi import UploadFile
from fastapi import File
from fastapi import Form
from fastapi.responses import FileResponse

from app.repositories.tag_repository import (
    TagRepository
)

from app.repositories.document_version_repository import (
    DocumentVersionRepository
)

from app.schemas.document_version import (
    DocumentVersionResponse
)

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


def get_document_service(
        db: Session = Depends(get_db)
    ):

        repository = (
            DocumentRepository(db)
        )

        storage_service = (
            LocalStorageService()
        )

        tag_repository = TagRepository(db)

        version_repository = (
            DocumentVersionRepository(
                db
            )
        )

        return DocumentService(
            repository,
            storage_service,
            version_repository
        )

@router.post(
    "/",
    response_model=DocumentResponse
)
def create_document(

    document: DocumentCreate,

    service: DocumentService = Depends(
        get_document_service
    )
):

    return service.create_document(
        title=document.title,
        filename=document.filename,
        storage_provider=document.storage_provider,
        storage_path=document.storage_path
    )


@router.get(
    "/",
    response_model=list[DocumentResponse]
)
def get_all_documents(

    service: DocumentService = Depends(
        get_document_service
    )
):

    return service.get_all_documents()

@router.get(
    "/search",
    response_model=list[DocumentResponse]
)
def search_documents(

    title: str,

    service: DocumentService = Depends(
        get_document_service
    )
):

    return service.search_documents(
        title
    )

@router.get(
    "/by-tag/{tag_name}",
    response_model=list[DocumentResponse]
)
def get_documents_by_tag(

    tag_name: str,

    service: DocumentService = Depends(
        get_document_service
    )
):

    return service.get_documents_by_tag(
        tag_name
    )

@router.get(
    "/{document_id}",
    response_model=DocumentResponse
)
def get_document(

    document_id: int,

    service: DocumentService = Depends(
        get_document_service
    )
):

    return service.get_document(
        document_id
    )


@router.post(
    "/upload",
    response_model=DocumentResponse
)
async def upload_document(

    title: str = Form(...),

    file: UploadFile = File(...),

    service: DocumentService = Depends(
        get_document_service
    )
):

    file_bytes = await file.read()

    return service.upload_document(
        title=title,
        filename=file.filename,
        file_bytes=file_bytes
    )

@router.get(
    "/{document_id}/download"
)
def download_document(

    document_id: int,

    service: DocumentService = Depends(
        get_document_service
    )
):

    document = (
        service.get_document_file(
            document_id
        )
    )

    return FileResponse(
        path=document.storage_path,
        filename=document.filename,
        media_type="application/pdf"
    )
    


@router.post(
    "/{document_id}/tags/{tag_id}"
)
def add_tag_to_document(

    document_id: int,
    tag_id: int,

    service: DocumentService = Depends(
        get_document_service
    )
):

    return service.add_tag_to_document(
        document_id,
        tag_id
    )


@router.get(
    "/{document_id}/versions",
    response_model=list[
        DocumentVersionResponse
    ]
)
def get_versions(

    document_id: int,

    service: DocumentService = Depends(
        get_document_service
    )
):

    return service.get_versions(
        document_id
    )


@router.delete(
    "/{document_id}"
)
def delete_document(

    document_id: int,

    service: DocumentService = Depends(
        get_document_service
    )
):

    return service.delete_document(
        document_id
    )