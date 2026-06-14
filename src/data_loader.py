from langchain_community.document_loaders import PyPDFLoader
import os


def load_pdfs(pdf_folder):
    all_docs = []

    for file in os.listdir(pdf_folder):
        if file.endswith(".pdf"):
            pdf_path = os.path.join(pdf_folder, file)

            loader = PyPDFLoader(pdf_path)
            docs = loader.load()

            all_docs.extend(docs)

    return all_docs