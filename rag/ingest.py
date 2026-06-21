import os
import chromadb

from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

CHROMA_PATH = "vectordb"

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path=CHROMA_PATH)

collection = client.get_or_create_collection(
    name="enterprise_docs"
)

documents = []

knowledge_path = "knowledge_base"

print("Current Directory:", os.getcwd())
print("Knowledge Path:", knowledge_path)
print("Files Found:", os.listdir(knowledge_path))

for file in os.listdir(knowledge_path):

    if file.endswith(".txt"):

        with open(
            os.path.join(knowledge_path, file),
            "r",
            encoding="utf-8"
        ) as f:

            documents.append(f.read())

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = []

for doc in documents:

    chunks.extend(
        splitter.split_text(doc)
    )

for idx, chunk in enumerate(chunks):

    embedding = model.encode(chunk).tolist()

    collection.add(
        ids=[str(idx)],
        embeddings=[embedding],
        documents=[chunk]
    )

print(f"Stored {len(chunks)} chunks")