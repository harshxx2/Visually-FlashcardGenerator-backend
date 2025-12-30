from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os
import shutil
from app.processing.normalizer import normalize_text
from app.processing.chunker import process_text_into_chunks
from app.generators.flashcards import generate_flashcards



from app.utils.file_router import extract_text


app = FastAPI(title="LearnDeck Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    raw_text = extract_text(file_path)
    clean_text = normalize_text(raw_text)
    chunks = process_text_into_chunks(clean_text)
    flashcards = generate_flashcards(chunks)

    return {
        "status": "success",
        "filename": file.filename,
        "total_chunks": len(chunks),
        "total_flashcards": len(flashcards),
        "flashcards": flashcards
    }

