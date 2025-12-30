import os
from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.pdf_loader import extract_text_from_pdf

from app.ingestion.ppt_loader import extract_text_from_ppt
from app.ingestion.doc_loader import extract_text_from_doc

def extract_text(file_path: str) -> str:
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extract_text_from_pdf(file_path)

    elif ext in [".ppt", ".pptx"]:
        return extract_text_from_ppt(file_path)

    elif ext in [".doc", ".docx"]:
        return extract_text_from_doc(file_path)

    else:
        raise ValueError("Unsupported file type")
