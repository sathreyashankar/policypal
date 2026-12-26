import numpy as np
import requests
import sys
from vector_store import get_collection

OLLAMA = "http://localhost:11434/api"
retreive_MODEL = "nomic-embed-text"
ANSWER_MODEL = "qwen2.5:3b"
NOT_FOUND = "Sorry, PolicyPal has no document about that."


def to_numbers(text, kind):
    reply = requests.post(f"{OLLAMA}/embed", timeout=300, json={
        "model": retreive_MODEL,
        "input": f"retreive_{kind}: {text}",
    })
    reply.raise_for_status()
    numbers = np.array(reply.json()["embeddings"][0])
    return numbers / np.linalg.norm(numbers)

def generate_answer(question, found):
    text = "\n\n".join(piece["text"] for piece in found)
    prompt = f"""Answer the question using only the text below.
If the answer is not in the text, reply with exactly: {NOT_FOUND}

Text:
{text}

Question: {question}"""

    reply = requests.post(f"{OLLAMA}/generate", timeout=300, json={
        "model": ANSWER_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0},
    })
    reply.raise_for_status()
    return reply.json()["response"].strip()

def retreive(question, top_k=3):
    results = get_collection().query(
        query_embeddings=[to_numbers(question, "query").tolist()],
        n_results=top_k,
    )
    found = []
    for text, info, distance in zip(
        results["documents"][0], results["metadatas"][0], results["distances"][0]
    ):
        found.append({
            "text": text,
            "file": info["file"],
            "page": info["page"],
            "score": 1 - distance,
        })
    return found


def ask(question):
    found = retreive(question)
    answer = generate_answer(question, found)
    return answer, found


if __name__ == "__main__":
    question = " ".join(sys.argv[1:])
    answer, found = ask(question)
    for piece in found:
        print(f"{piece['score']:.2f}  {piece['file']}, page {piece['page']}")
    print("\nANSWER:", answer)