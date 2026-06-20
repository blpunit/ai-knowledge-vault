from datetime import datetime

from pydantic import BaseModel


class DocumentVersionResponse(
    BaseModel
):

    id: int

    document_id: int

    version_number: int

    filename: str

    storage_path: str

    created_at: datetime

    model_config = {
        "from_attributes": True
    }