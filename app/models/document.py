from datetime import datetime

from sqlalchemy import String
from sqlalchemy import Integer
from sqlalchemy import DateTime
from sqlalchemy import Table
from sqlalchemy import Column
from sqlalchemy import ForeignKey

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.database.session import Base

from app.models.document_version import (
    DocumentVersion
)

from sqlalchemy import Text


document_tags = Table(
    "document_tags",
    Base.metadata,  

    Column(
        "document_id",
        ForeignKey("documents.id"),
        primary_key=True
    ),

    Column(
        "tag_id",
        ForeignKey("tags.id"),
        primary_key=True
    )
)


class Document(Base):

    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    filename: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    storage_provider: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    storage_path: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    content: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    version: Mapped[int] = mapped_column(
        Integer,
        default=1
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    tags = relationship(
        "Tag",
        secondary=document_tags,
        back_populates="documents"
    )

    versions = relationship(
        "DocumentVersion",
        back_populates="document",
        cascade="all, delete-orphan"
    )
