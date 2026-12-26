from pathlib import Path
from vector_store import reset_collection
from rag import embed

import pymupdf

def chunk_text(text, size=60, overlap=15):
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
    store = reset_collection()
    for path in sorted(Path("documents").glob("*.pdf")):
        for page_number, page in enumerate(pymupdf.open(path), start=1):
            for number, text in enumerate(chunk_text(page.get_text()), start=1):
                store.add(
                    ids=[f"{path.name}-{page_number}-{number}"],
                    documents=[text],
                    embeddings=[embed(text, "document").tolist()],
                    metadatas=[{"file": path.name, "page": page_number}],
                )
        print("Read", path.name)
    print("Saved", store.count(), "pieces")