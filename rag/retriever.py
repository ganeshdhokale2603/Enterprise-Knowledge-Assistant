import chromadb

from sentence_transformers import SentenceTransformer

CHROMA_PATH = "vectordb"

client = chromadb.PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_collection(
    "enterprise_docs"
)
print("Document Count:", collection.count())

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def retrieve_context(query, top_k=5):

    query_embedding = model.encode(
        query
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    docs = results["documents"][0]

    return docs