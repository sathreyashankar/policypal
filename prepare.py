import json
from pathlib import Path

import pymupdf

from rag import to_numbers

def cut(text, size=60, overlap=15):
    words = text.split()
    pieces = []
    start = 0
    while start < len(words):
        pieces.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
        start += size - overlap
    return pieces


if __name__ == "__main__":
    all_pieces = []
    for path in sorted(Path("documents").glob("*.pdf")):
        for page_number, page in enumerate(pymupdf.open(path), start=1):
            for text in cut(page.get_text()):
                all_pieces.append({
                    "text": text,
                    "file": path.name,
                    "page": page_number,
                    "numbers": to_numbers(text, "document").tolist(),
                })
        print("Read", path.name)

    with open("pieces.json", "w", encoding="utf-8") as file:
        json.dump(all_pieces, file)
    print("Saved", len(all_pieces), "pieces")