import pdfplumber

def extract_text_from_pdf(file_path: str) -> str:
    pages_text = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                # Preserve page boundary
                pages_text.append(text.strip())

    return "\n\n---PAGE---\n\n".join(pages_text)
