from datetime import datetime

from pydantic import BaseModel
from pydantic import Field
from app.schemas.tag import TagResponse

class DocumentCreate(BaseModel):

    title: str = Field(
        min_length=3,
        max_length=200
    )

    filename: str = Field(
        min_length=3
    )

    storage_provider: str = Field(
        min_length=2
    )

    storage_path: str = Field(
        min_length=3
    )


class DocumentResponse(BaseModel):

    id: int

    title: str

    filename: str

    storage_provider: str

    storage_path: str

    content: str | None

    version: int

    created_at: datetime

    model_config = {
        "from_attributes": True
    }   