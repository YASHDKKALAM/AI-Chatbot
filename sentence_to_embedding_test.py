
import requests
import math

OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL = "nomic-embed-text"


def get_embedding(text):

    payload = {
        "model": MODEL,
        "input": text
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    return response.json()["embeddings"][0]


def cosine_similarity(vector_a, vector_b):

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    return dot_product / (magnitude_a * magnitude_b)


sentences = [
    "Python is a programming language.",
    "I enjoy writing code using Python.",
    "The weather is very cold today."
]

vectors = [get_embedding(sentence) for sentence in sentences]

print("\n===== SIMILARITY RESULTS =====")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = cosine_similarity(vectors[i], vectors[j])

        print("\nSentence A:", sentences[i])
        print("Sentence B:", sentences[j])
        print("Similarity:", round(score, 4))
