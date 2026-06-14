from pathlib import Path
from embeddings import load_embeddings
from vector_store import load_vectorstore

embeddings = load_embeddings()

BASE_DIR = Path(__file__).resolve().parent.parent
VECTORSTORE_PATH = BASE_DIR / "vectorstore"

print("VECTORSTORE PATH:", VECTORSTORE_PATH)

vectorstore = load_vectorstore(
    str(VECTORSTORE_PATH),
    embeddings
)