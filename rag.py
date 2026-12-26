import requests

OLLAMA = "http://localhost:11434/api"
ANSWER_MODEL = "qwen2.5:3b"
NOT_FOUND = "Sorry, PolicyPal has no document about that."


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


if __name__ == "__main__":
    found = [
        {"text": "Employees get 24 days of paid leave."},
        {"text": "Interns get 10 days of paid leave."},
    ]
    print(write_answer("How many days of leave do interns get?", found))
    print(write_answer("What is the salary?", found))