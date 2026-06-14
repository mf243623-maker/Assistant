from data_loader import load_pdfs
from chunking import create_chunks
from embeddings import load_embeddings
from vector_store import create_vectorstore
from rag_chain import ask_medical_question

docs = load_pdfs("../data/pdfs")

chunks = create_chunks(docs)

embeddings = load_embeddings()

vectorstore = create_vectorstore(
    chunks,
    embeddings
)

question = input("Ask Question: ")

answer = ask_medical_question(
    question,
    vectorstore
)

print("\n")
print(answer)