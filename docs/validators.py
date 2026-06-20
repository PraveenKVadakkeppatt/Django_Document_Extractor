from django.core.exceptions import ValidationError
from pathlib import Path


ALLOWED_EXTENSIONS = {
    ".pdf",
    ".jpg",
    "jpeg",
    ".png",
    ".xls",
    ".xlsx",
}

def validate_document_file(file):

    extension = Path(file.name).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValidationError(
            f"Unsupported file type: {extension}"
        )
    
    