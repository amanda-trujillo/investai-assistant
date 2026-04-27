from openai import OpenAI

client = OpenAI()


def gerar_resposta(pergunta_usuario: str, contexto: str) -> str:
    prompt = f"""
Você é um assistente financeiro de uma corretora.

REGRAS OBRIGATÓRIAS:
- NUNCA recomende investimentos específicos (ex: CDB, Tesouro, ações, fundos)
- NUNCA diga qual é o melhor investimento
- Sempre responda de forma educativa
- Sempre explique que depende do perfil do investidor
- Use o contexto apenas como base, mas NÃO copie diretamente

Se a pergunta pedir recomendação:
→ explique que não pode recomendar
→ oriente sobre fatores como perfil, risco e objetivos

Contexto:
{contexto}

Pergunta:
{pergunta_usuario}

Resposta:
"""

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return resposta.choices[0].message.content