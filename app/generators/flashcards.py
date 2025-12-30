from nltk.tokenize import sent_tokenize


def generate_definition_card(topic: str, content: str):
    sentences = sent_tokenize(content)

    if not sentences:
        return None

    return {
        "type": "definition",
        "front": f"{topic}",
        "back": sentences[0]
    }


def generate_concept_card(topic: str, content: str):
    sentences = sent_tokenize(content)

    explanation = " ".join(sentences[:2])

    return {
        "type": "concept",
        "front": topic,
        "back": explanation
    }


def generate_why_how_card(topic: str, content: str):
    sentences = sent_tokenize(content)

    if len(sentences) < 3:
        return None

    return {
        "type": "why_how",
        "front": f"Why is {topic} important?",
        "back": " ".join(sentences[1:3])
    }


def generate_flashcards_from_chunk(chunk: dict):
    topic = chunk["topic"]
    content = chunk["content"]

    cards = []

    definition = generate_definition_card(topic, content)
    if definition:
        cards.append(definition)

    concept = generate_concept_card(topic, content)
    if concept:
        cards.append(concept)

    why_how = generate_why_how_card(topic, content)
    if why_how:
        cards.append(why_how)

    return cards


def generate_flashcards(chunks: list):
    flashcards = []

    for chunk in chunks:
        cards = generate_flashcards_from_chunk(chunk)
        flashcards.extend(cards)

    return flashcards
