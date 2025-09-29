from datetime import date
import os

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .User import User, Admin, ProjectManager, SiteEngineer

class Document:
    VALID_TYPES = ["Blueprint", "Permit", "Contract"]
    # ALLOWED_UPLOADERS removed; use class name check in __init__

    def __init__(self, doc_id: int, name: str, doc_type: str,
                 upload_date: date, file_path: str, uploaded_by, note: str = ""):
        if doc_type not in self.VALID_TYPES:
            raise ValueError(f"Document type must be one of {self.VALID_TYPES}")
        if uploaded_by.__class__.__name__ not in ("Admin", "ProjectManager", "SiteEngineer"):
            raise PermissionError("Document can only be uploaded by Admin, ProjectManager, or SiteEngineer")

        self.doc_id = doc_id
        self.name = name
        self.type = doc_type
        self.upload_date = upload_date
        self.file_path = file_path
        self.uploaded_by = uploaded_by
        self.note = note

        print(f"Document '{self.name}' uploaded by {self.uploaded_by.name}")

    # ------------------------
    # File Methods
    # ------------------------
    def download(self) -> bytes:
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"File {self.file_path} not found.")
        with open(self.file_path, "rb") as file:
            content = file.read()
        print(f"Document {self.doc_id} ({self.name}) downloaded.")
        return content

    def update(self, file_path: str, updated_by) -> None:
        # updated_by: User
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"New file {file_path} not found.")
        if not isinstance(updated_by, self.ALLOWED_UPLOADERS):
            raise PermissionError("Document can only be updated by Admin, ProjectManager, or SiteEngineer")
        self.file_path = file_path
        self.uploaded_by = updated_by
        print(f"Document {self.doc_id} ('{self.name}') updated by {self.uploaded_by.name} with new file path {self.file_path}")

    # ------------------------
    # Representation
    # ------------------------
    def __repr__(self):
        return (f"<Document {self.doc_id}: {self.name}, Type={self.type}, "
                f"UploadedBy={self.uploaded_by.name}, Note={'Yes' if self.note else 'No'}>")
