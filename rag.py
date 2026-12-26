import numpy as np
import requests
import json
import sys

OLLAMA = "http://localhost:11434/api"
SEARCH_MODEL = "nomic-embed-text"
ANSWER_MODEL = "qwen2.5:3b"
NOT_FOUND = "Sorry, PolicyPal has no document about that."


def to_numbers(text, kind):
    reply = requests.post(f"{OLLAMA}/embed", timeout=300, json={
        "model": SEARCH_MODEL,
        "input": f"search_{kind}: {text}",
    })
    reply.raise_for_status()
    numbers = np.array(reply.json()["embeddings"][0])
    return numbers / np.linalg.norm(numbers)

def write_answer(question, found):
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

def search(question, pieces, how_many=3):
    question_numbers = to_numbers(question, "query")
    for piece in pieces:
        piece["score"] = float(question_numbers @ np.array(piece["numbers"]))
    return sorted(pieces, key=lambda piece: piece["score"], reverse=True)[:how_many]


def ask(question):
    with open("pieces.json", encoding="utf-8") as file:
        pieces = json.load(file)
    found = search(question, pieces)
    answer = write_answer(question, found)
    return answer, found


if __name__ == "__main__":
    question = " ".join(sys.argv[1:])
    answer, found = ask(question)
    for piece in found:
        print(f"{piece['score']:.2f}  {piece['file']}, page {piece['page']}")
    print("\nANSWER:", answer)