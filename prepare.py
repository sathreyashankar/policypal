from pathlib import Path

import pymupdf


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
                })

    for piece in all_pieces:
        print(f"{piece['file']}, page {piece['page']}: {piece['text']}\n")
    print("Total pieces:", len(all_pieces))