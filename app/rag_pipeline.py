from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma


def criar_base_vetorial(documentos: list):
    embeddings = OpenAIEmbeddings()

    db = Chroma.from_texts(
        texts=documentos,
        embedding=embeddings,
        persist_directory="vectorstore"
    )

    return db