from fastapi import HTTPException

from app.models.tag import Tag
from app.repositories.tag_repository import (
    TagRepository
)


class TagService:

    def __init__(
        self,
        repository: TagRepository
    ):
        self.repository = repository

    def create_tag(
        self,
        name: str
    ):

        existing_tag = (
            self.repository.get_by_name(
                name
            )
        )

        if existing_tag:

            raise HTTPException(
                status_code=400,
                detail="Tag already exists"
            )

        tag = Tag(
            name=name
        )

        return self.repository.create(
            tag
        )

    def get_all_tags(self):

        return (
            self.repository.get_all()
        )