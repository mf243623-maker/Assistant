from embeddings import load_embeddings
from vector_store import load_vectorstore

embeddings = load_embeddings()

vectorstore = load_vectorstore(
    "../vectorstore",
    embeddings
)