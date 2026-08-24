"""
06 — RAG MINI: o bot responde com base nos TEUS documentos
==========================================================
RAG = Retrieval-Augmented Generation. Nome assustador, ideia simples:

    1. BUSCAR   → encontrar os pedaços de documento relevantes para a pergunta
    2. COLAR    → meter esses pedaços dentro do prompt
    3. RESPONDER→ o modelo responde COM BASE neles (não inventa)

É a técnica por trás de "chatbot que conhece a documentação da empresa".

Para não complicar, usamos um retriever BM25 (busca por palavras-chave,
tipo motor de busca clássico) — não precisa de embeddings nem de mais chaves.
Em produção usarias embeddings + base vetorial, mas o ESQUEMA é o mesmo.

    python 06_rag_mini.py
"""

from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever

modelo = init_chat_model("claude-opus-5", model_provider="anthropic")

# ── 1. Os "documentos" da nossa empresa fictícia ─────────────────────────
# Na vida real vinham de PDFs, Notion, site... aqui escrevemos à mão.
documentos = [
    Document(page_content="A Pastelaria Céu Azul abre de terça a domingo, das 8h às 19h. Encerra à segunda-feira."),
    Document(page_content="O pastel de nata da Céu Azul custa 1,40€. A caixa de 6 custa 7,50€."),
    Document(page_content="A Céu Azul aceita encomendas de bolos de aniversário com 48 horas de antecedência, pelo telefone 210 000 000."),
    Document(page_content="A Céu Azul tem opções veganas: croissant vegano (2€) e bolo de cenoura vegano (2,50€ a fatia)."),
    Document(page_content="O parque de estacionamento mais próximo da Céu Azul é o da Praça das Flores, a 100 metros."),
]

# ── 2. Criar o "buscador" (retriever) ────────────────────────────────────
retriever = BM25Retriever.from_documents(documentos, k=2)  # devolve os 2 mais relevantes

# Espreita o que o retriever encontra para uma pergunta:
print("── O que o retriever encontra para 'quanto custa o pastel?' ──")
for doc in retriever.invoke("quanto custa o pastel?"):
    print("  📄", doc.page_content)
print()

# ── 3. O prompt de RAG: "responde SÓ com base nisto" ────────────────────
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "És o assistente da Pastelaria Céu Azul. Responde à pergunta usando "
     "APENAS o contexto abaixo. Se a resposta não estiver no contexto, "
     "diz 'Não tenho essa informação, ligue-nos!' — NUNCA inventes.\n\n"
     "Contexto:\n{contexto}"),
    ("user", "{pergunta}"),
])


def juntar_docs(docs):
    """Transforma a lista de documentos num bloco de texto para o prompt."""
    return "\n\n".join(d.page_content for d in docs)


# ── 4. A chain de RAG completa ───────────────────────────────────────────
# A pergunta segue dois caminhos ao mesmo tempo:
#   → vai ao retriever buscar contexto
#   → vai direta para o {pergunta} do prompt
chain_rag = (
    {"contexto": retriever | juntar_docs, "pergunta": lambda x: x}
    | prompt
    | modelo
    | StrOutputParser()
)

# ── 5. Testar! ───────────────────────────────────────────────────────────
perguntas = [
    "Estão abertos à segunda-feira?",
    "Têm alguma coisa vegana?",
    "Quanto custa uma caixa de pastéis de nata?",
    "Fazem entregas ao domicílio?",  # 👈 NÃO está nos docs — tem de admitir!
]

for p in perguntas:
    print(f"❓ {p}")
    print(f"💬 {chain_rag.invoke(p)}\n")

# 🎮 BRINCA:
#  - Adiciona um documento novo (wifi grátis? menu de almoço?) e pergunta sobre ele
#  - Muda k=2 para k=1 e vê perguntas a falharem por falta de contexto
#  - Tira a frase "NUNCA inventes" do prompt e pergunta sobre entregas... 😈
#  - Substitui os docs pelos teus apontamentos de estudo e faz perguntas!
