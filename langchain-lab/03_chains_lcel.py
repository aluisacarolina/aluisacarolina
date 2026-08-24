"""
03 — CHAINS E O OPERADOR | (LCEL)
=================================
A ideia central de TODO o LangChain: ligar peças com o operador `|`,
como canos ("pipes"). O output de uma peça entra na seguinte.

    prompt | modelo | parser
    └─ dict entra    └─ sai string limpa

LCEL = LangChain Expression Language (nome pomposo para "usar o |").

    python 03_chains_lcel.py
"""

from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

modelo = init_chat_model("claude-opus-5", model_provider="anthropic")

# ── 1. As três peças ─────────────────────────────────────────────────────
prompt = ChatPromptTemplate.from_messages([
    ("system", "És um chef criativo. Dás receitas curtas, máximo 5 passos."),
    ("user", "Inventa uma receita com: {ingredientes}"),
])

# O parser transforma o AIMessage numa string simples.
# Sem ele, terias de escrever .content sempre. Com ele, sai texto direto.
parser = StrOutputParser()

# ── 2. A CHAIN — aqui está a magia ───────────────────────────────────────
chain = prompt | modelo | parser

# ── 3. Usar: um invoke corre a corrente toda ─────────────────────────────
receita = chain.invoke({"ingredientes": "chocolate, piri-piri e laranja"})
print("── Receita ──")
print(receita)          # já é string! nada de .content
print()

# ── 4. Streaming: ver a resposta a aparecer palavra a palavra ───────────
# (é o que o ChatGPT faz na interface — dá vida à aplicação)
print("── Agora em streaming ──")
for pedaco in chain.stream({"ingredientes": "abacate e café"}):
    print(pedaco, end="", flush=True)
print()

# ── 5. Batch: várias execuções em paralelo, numa linha ──────────────────
print("\n── Batch (3 receitas em paralelo) ──")
resultados = chain.batch([
    {"ingredientes": "banana e queijo"},
    {"ingredientes": "sardinha e morango"},
    {"ingredientes": "batata-doce e canela"},
])
for r in resultados:
    print("•", r.split("\n")[0])  # só a 1ª linha de cada

# ── 6. Chains de chains: o output de uma alimenta a outra ───────────────
prompt_critico = ChatPromptTemplate.from_messages([
    ("system", "És um crítico gastronómico snobe. Uma frase demolidora."),
    ("user", "Critica esta receita: {receita}"),
])

# A 1ª chain gera a receita; embrulhamo-la num dict com a chave que a
# 2ª chain espera ({receita}); depois segue o caminho normal.
chain_completa = {"receita": chain} | prompt_critico | modelo | parser

critica = chain_completa.invoke({"ingredientes": "massa e ketchup"})
print("\n── O crítico diz ──")
print(critica)

# 🎮 BRINCA:
#  - Adiciona uma 3ª etapa: um "tradutor" que traduz a crítica para inglês
#  - Tira o parser da chain e vê o que muda no tipo do resultado
#  - Mede o tempo do .batch vs 3 .invoke seguidos (import time)
