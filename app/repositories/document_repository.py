from sqlalchemy.orm import Session
from app.models.document import Document
from app.models.tag import Tag

class DocumentRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, document: Document):   

        self.db.add(document)

        self.db.commit()

        self.db.refresh(document)

        return document

    def get_by_id(self, document_id: int):

        return (
            self.db.query(Document)
            .filter(Document.id == document_id)
            .first()
        )

    def get_all(self):

        return self.db.query(Document).all()

    def delete(self, document: Document):

        self.db.delete(document)

        self.db.commit()

    def get_by_filename(
    self,
    filename: str
    ):

        return (
            self.db.query(Document)
            .filter(
                Document.filename == filename
            )
            .first()
        )
    
    def search_by_title(
        self,
        title: str
    ):

        return (
            self.db.query(Document)
            .filter(
                Document.title.ilike(
                    f"%{title}%"
                )
            )
            .all()
        )
    
    def update(self):
        self.db.commit()

    def get_by_tag(
        self,
        tag_name: str
    ):

        return (
            self.db.query(Document)
            .join(Document.tags)
            .filter(Tag.name == tag_name)
            .all()
        )
    
    def delete(
        self,
        document
    ):

        self.db.delete(document)

        self.db.commit()