from dotenv import load_dotenv
load_dotenv()

from retrieval import (
    carregar_csv,
    transformar_em_documentos,
    buscar_resposta,
    montar_contexto
)
from rag_pipeline import criar_base_vetorial
from generator import gerar_resposta


def main():
    caminho = "data/raw/faq_financeiro.csv"

    df = carregar_csv(caminho)
    documentos = transformar_em_documentos(df)

    print("Criando base vetorial...")
    db = criar_base_vetorial(documentos)

    pergunta_usuario = "Qual investimento é mais seguro?"

    print("\nPergunta:", pergunta_usuario)

    documentos_encontrados = buscar_resposta(db, pergunta_usuario)

    if not documentos_encontrados:
        print("\nResposta final da IA:")
        print("Não encontrei informações suficientes na base para responder com segurança.")
        return

    contexto = montar_contexto(documentos_encontrados)

    print("\nContexto formatado:")
    print(contexto)

    resposta_final = gerar_resposta(pergunta_usuario, contexto)

    print("\nResposta final da IA:")
    print(resposta_final)


if __name__ == "__main__":
    main()