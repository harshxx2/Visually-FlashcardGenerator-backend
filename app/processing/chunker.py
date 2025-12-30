from sentence_transformers import SentenceTransformer, util
import nltk
from nltk.tokenize import sent_tokenize

nltk.download("punkt")

model = SentenceTransformer("all-MiniLM-L6-v2")

SIMILARITY_THRESHOLD = 0.65
MAX_WORDS_PER_CHUNK = 80


def word_count(text: str) -> int:
    return len(text.split())


def assign_topic(chunk: str) -> str:
    sentences = sent_tokenize(chunk)

    # Prefer short, headline-like sentences
    for s in sentences:
        if 5 < len(s.split()) < 10:
            return s.strip()

    return sentences[0].strip()


def semantic_chunk_block(text_block: str):
    paragraphs = [p.strip() for p in text_block.split("\n\n") if len(p.strip()) > 30]

    chunks = []
    current_chunk = []
    current_embedding = None

    for para in paragraphs:
        para_embedding = model.encode(para, convert_to_tensor=True)

        if current_embedding is None:
            current_chunk.append(para)
            current_embedding = para_embedding
            continue

        similarity = util.cos_sim(current_embedding, para_embedding).item()
        combined_text = " ".join(current_chunk)

        if (
            similarity > SIMILARITY_THRESHOLD
            and word_count(combined_text) < MAX_WORDS_PER_CHUNK
        ):
            current_chunk.append(para)
            current_embedding = (current_embedding + para_embedding) / 2
        else:
            chunks.append(" ".join(current_chunk))
            current_chunk = [para]
            current_embedding = para_embedding

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


def process_text_into_chunks(text: str):
    # STEP 1: respect slide or page boundaries
    blocks = []

    if "---SLIDE---" in text:
        blocks = text.split("---SLIDE---")
    elif "---PAGE---" in text:
        blocks = text.split("---PAGE---")
    else:
        blocks = [text]

    structured_chunks = []

    for block in blocks:
        block = block.strip()
        if len(block) < 80:
            continue

        # 🔑 PDF FIX: create artificial paragraphs
        sentences = sent_tokenize(block)

        temp_paragraphs = []
        buffer = []

        for s in sentences:
            buffer.append(s)
            if len(" ".join(buffer).split()) >= 60:
                temp_paragraphs.append(" ".join(buffer))
                buffer = []

        if buffer:
            temp_paragraphs.append(" ".join(buffer))

        artificial_text = "\n\n".join(temp_paragraphs)

        semantic_chunks = semantic_chunk_block(artificial_text)

        for chunk in semantic_chunks:
            structured_chunks.append({
                "topic": assign_topic(chunk),
                "content": chunk
            })

    return structured_chunks
