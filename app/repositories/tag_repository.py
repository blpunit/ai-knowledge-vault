from sqlalchemy.orm import Session

from app.models.tag import Tag


class TagRepository:

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def create(
        self,
        tag: Tag
    ):
        self.db.add(tag)
        self.db.commit()
        self.db.refresh(tag)

        return tag

    def get_all(self):

        return (
            self.db.query(Tag)
            .all()
        )

    def get_by_id(
        self,
        tag_id: int
    ):

        return (
            self.db.query(Tag)
            .filter(Tag.id == tag_id)
            .first()
        )

    def get_by_name(
        self,
        name: str
    ):

        return (
            self.db.query(Tag)
            .filter(Tag.name == name)
            .first()
        )
    
    