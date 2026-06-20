import uuid
from pathlib import Path
import os


class LocalStorageService:

    UPLOAD_DIR = Path("uploads")

    def save_file(
        self,
        file_name: str,
        file_bytes: bytes
    ):

        self.UPLOAD_DIR.mkdir(
            exist_ok=True
        )

        unique_filename = (
            f"{uuid.uuid4()}_{file_name}"
        )

        file_path = (
            self.UPLOAD_DIR /
            unique_filename
        )

        with open(
            file_path,
            "wb"
        ) as file:

            file.write(file_bytes)

        return str(file_path)
    

    def delete_file(
        self,
        path: str
    ):
        absolute_path = Path(path).resolve()

        print("Trying to delete:", absolute_path)

        if absolute_path.exists():
            absolute_path.unlink()
            print("Deleted")
        else:
            print("File not found")