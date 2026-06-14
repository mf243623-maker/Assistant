from data_loader import load_pdfs
from chunking import create_chunks
from embeddings import load_embeddings
from vector_store import create_vectorstore

docs = load_pdfs("../data/pdfs")

print("Documents:", len(docs))

chunks = create_chunks(docs)

print("Chunks:", len(chunks))

embeddings = load_embeddings()

vectorstore = create_vectorstore(
    chunks,
    embeddings
)

print("Vector DB Ready")