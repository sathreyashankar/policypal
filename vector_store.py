import chromadb
from chromadb.config import Settings

client = chromadb.PersistentClient(path="db", settings=Settings(anonymized_telemetry=False))


def reset_collection():
    if "pieces" in [collection.name for collection in client.list_collections()]:
        client.delete_collection("pieces")
    return client.create_collection(
        "pieces",
        embedding_function=None,
        configuration={"hnsw": {"space": "cosine"}},
    )


def get_collection():
    return client.get_collection("pieces", embedding_function=None)