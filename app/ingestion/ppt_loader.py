from pptx import Presentation

def extract_text_from_ppt(file_path: str) -> str:
    prs = Presentation(file_path)
    slide_texts = []

    for slide in prs.slides:
        slide_content = []
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text = shape.text.strip()
                if text:
                    slide_content.append(text)

        if slide_content:
            slide_texts.append("\n".join(slide_content))

    # IMPORTANT: preserve slide boundaries
    return "\n\n---SLIDE---\n\n".join(slide_texts)
