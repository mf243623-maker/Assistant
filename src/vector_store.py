from pathlib import Path
from langchain_community.vectorstores import FAISS

def load_vectorstore(path, embeddings):

    path = Path(path)

    print("FAISS FILE:", path / "index.faiss")
    print("PKL FILE:", path / "index.pkl")
    print("FAISS EXISTS:", (path / "index.faiss").exists())
    print("PKL EXISTS:", (path / "index.pkl").exists())

    return FAISS.load_local(
        str(path),
        embeddings,
        allow_dangerous_deserialization=True
    )