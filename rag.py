import sys

import numpy as np
import requests

from access import get_allowed_documents

from vector_store import get_collection

OLLAMA = "http://localhost:11434/api"
EMBED_MODEL = "nomic-embed-text"
ANSWER_MODEL = "qwen2.5:3b"
NOT_FOUND = "I couldn't find an answer in the documents available to you."


def embed(text, kind):
    # nomic-embed-text was trained with the labels "search_query" and
    # "search_document", so don't rename "search_" here.
    reply = requests.post(f"{OLLAMA}/embed", timeout=300, json={
        "model": EMBED_MODEL,
        "input": f"search_{kind}: {text}",
    })
    reply.raise_for_status()
    numbers = np.array(reply.json()["embeddings"][0])
    return numbers / np.linalg.norm(numbers)


def retrieve(question, role="employee", top_k=3):

    allowed_documents = get_allowed_documents(role)

    results = get_collection().query(
        query_embeddings=[embed(question, "query").tolist()],
        n_results=top_k,
        where={
            "file": {
                "$in": list(allowed_documents)
            }
        }
    )

    found = []

    for text, info, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        found.append({
            "text": text,
            "file": info["file"],
            "page": info["page"],
            "score": 1 - distance,
        })

    return found


def generate_answer(question, found):
    text = "\n\n".join(chunk["text"] for chunk in found)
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


def ask(question, role="employee"):

    found = retrieve(question, role=role)

    if not found:
        return NOT_FOUND, []

    answer = generate_answer(question, found)

    return answer, found


if __name__ == "__main__":
    question = " ".join(sys.argv[1:])
    answer, found = ask(question)
    for chunk in found:
        print(f"{chunk['score']:.2f}  {chunk['file']}, page {chunk['page']}")
    print("\nANSWER:", answer)