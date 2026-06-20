from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.repositories.tag_repository import (
    TagRepository
)

from app.services.tag_service import (
    TagService
)

from app.schemas.tag import (
    TagCreate,
    TagResponse
)


router = APIRouter(
    prefix="/tags",
    tags=["Tags"]
)


def get_tag_service(
    db: Session = Depends(get_db)
):

    repository = (
        TagRepository(db)
    )

    return TagService(
        repository
    )


@router.post(
    "/",
    response_model=TagResponse
)
def create_tag(

    tag: TagCreate,

    service: TagService = Depends(
        get_tag_service
    )
):

    return service.create_tag(
        tag.name
    )


@router.get(
    "/",
    response_model=list[TagResponse]
)
def get_all_tags(

    service: TagService = Depends(
        get_tag_service
    )
):

    return service.get_all_tags()