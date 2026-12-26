from pathlib import Path

import pymupdf

for path in sorted(Path("documents").glob("*.pdf")):
    for page_number, page in enumerate(pymupdf.open(path), start=1):
        print(f"--- {path.name}, page {page_number}")
        print(page.get_text())