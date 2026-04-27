import pandas as pd


def carregar_csv(caminho: str) -> pd.DataFrame:
    df = pd.read_csv(caminho, sep=";")
    return df


def transformar_em_documentos(df: pd.DataFrame) -> list:
    documentos = []

    for _, linha in df.iterrows():
        texto = f"""
Pergunta: {linha['pergunta']}
Resposta: {linha['resposta']}
""".strip()

        documentos.append(texto)

    return documentos

def buscar_resposta(db, pergunta: str):
    resultados = db.similarity_search(pergunta, k=3)

    if not resultados:
        return None

    textos = list(set(doc.page_content for doc in resultados))
    return textos

def montar_contexto(documentos: list):
    contexto = "Base de conhecimento:\n\n"

    for i, doc in enumerate(documentos, 1):
        contexto += f"{i}. {doc}\n\n"

    return contexto