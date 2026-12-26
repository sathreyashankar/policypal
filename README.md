# PolicyPal

Ask questions about company documents and get answers with the file and page.
Everything runs on your own laptop. The PDFs in `documents` are made up.

## Set up

Install Python 3.10 or newer and [Ollama](https://ollama.com/download), then run:

```
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
python -m pip install -r requirements.txt
```

## Run

```
python ingest.py
python -m streamlit run app.py
```

Run `ingest.py` again whenever the PDFs change.

## How it works

1. **Ingest:** PDFs are cut into chunks, turned into embeddings and stored in Chroma
2. **Retrieve:** the 3 chunks closest to the question are found
3. **Generate:** Qwen answers using only those chunks, or says it can't

## Next

- Evals
- Permissions, so people see only what they are allowed to