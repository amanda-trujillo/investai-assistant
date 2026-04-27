# InvestAI Assistant — RAG com IA Generativa aplicada ao mercado financeiro

Assistente inteligente que responde dúvidas sobre investimentos utilizando **RAG (Retrieval-Augmented Generation)**, combinando busca semântica com LLMs para gerar respostas contextualizadas e confiáveis.

---

## Sobre o projeto

Este projeto simula um cenário real de negócio: um assistente financeiro capaz de responder perguntas de usuários com base em uma base de conhecimento estruturada.

A solução utiliza:

- **Busca semântica com embeddings**
- **LLMs para geração de resposta**
- **Base de conhecimento (FAQ financeiro)**
- **Arquitetura modular inspirada em sistemas reais de IA**

---

## Como funciona (RAG na prática)

Fluxo da aplicação:

1. O usuário faz uma pergunta  
2. A pergunta é convertida em **embedding**  
3. O sistema busca conteúdos mais relevantes na base (ChromaDB)  
4. O contexto é montado  
5. A IA gera uma resposta baseada nesse contexto  

-> Isso evita respostas genéricas e melhora a precisão da IA.

---

## Arquitetura

```bash
app/
├── main.py            # Orquestra o fluxo
├── retrieval.py       # Busca semântica (RAG)
├── rag_pipeline.py    # Criação da base vetorial
├── generator.py       # Geração de resposta com LLM

data/
├── raw/               # Base original (FAQ)
├── processed/         # (futuro uso)

vectorstore/           # Base vetorial persistida
```

## Tecnologias utilizadas

- Python  
- OpenAI API (LLMs + Embeddings)  
- LangChain  
- ChromaDB (vector database)  
- Pandas  

---

## Diferenciais do projeto

- Aplicação prática de RAG em contexto de negócio real  
- Separação clara entre:
  - recuperação de dados (retrieval)
  - geração de resposta (generation)
- Uso de embeddings para busca semântica  
- Estrutura escalável (facilmente adaptável para APIs ou produção)  
- Simulação de fluxo usado em empresas (chatbots, assistentes, etc.)  
