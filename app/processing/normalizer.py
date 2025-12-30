import re

def normalize_text(text: str) -> str:
    text = text.replace("\xa0", " ")

    # Normalize newlines
    text = re.sub(r'\n\s*\n', '\n\n', text)

    # Remove excessive spaces
    text = re.sub(r'[ \t]+', ' ', text)

    return text.strip()
