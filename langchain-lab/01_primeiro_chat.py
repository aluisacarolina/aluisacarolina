"""
01 — O TEU PRIMEIRO CHAT
========================
O "hello world" do LangChain: fazer uma pergunta ao modelo e ler a resposta.

CONCEITO-CHAVE: o modelo é um objeto com um método .invoke().
Metes texto → sai texto. Só isso.

    python 01_primeiro_chat.py
"""

import os
from dotenv import load_dotenv

load_dotenv()  # SEMPRE no topo — sem isto, a chave não é carregada!

from langchain.chat_models import init_chat_model

# ── 1. Criar o modelo ────────────────────────────────────────────────────
# init_chat_model é a maneira "universal" — muda a string e trocas de modelo
# ou até de fornecedor, sem mudar mais nada no código. É essa a magia do
# LangChain: o resto do código não quer saber qual é o modelo por baixo.
modelo = init_chat_model(
    "claude-opus-5",            # troca por "claude-haiku-4-5" para poupar
    model_provider="anthropic",
    temperature=None,           # deixamos o modelo decidir (ver ERROS_COMUNS.md)
)

# ── 2. Maneira simples: passar uma string ────────────────────────────────
resposta = modelo.invoke("Explica em 2 frases o que é o LangChain.")

# A resposta NÃO é uma string! É um objeto AIMessage.
# O texto está dentro de .content — este é o tropeço nº1 de toda a gente.
print("── Resposta simples ──")
print(resposta.content)
print()

# ── 3. Maneira completa: mensagens com papéis (roles) ────────────────────
# "system"  = instruções de bastidor (personalidade, regras)
# "user"    = o que o utilizador diz
# "assistant" (ai) = o que o modelo já respondeu antes
from langchain_core.messages import SystemMessage, HumanMessage

mensagens = [
    SystemMessage("És uma pirata rabugenta. Respondes sempre em calão pirata."),
    HumanMessage("O que é uma API?"),
]

resposta = modelo.invoke(mensagens)
print("── Resposta com personalidade ──")
print(resposta.content)

# ── 4. Bónus: ver quanto custou ──────────────────────────────────────────
print()
print("── Tokens gastos ──")
print(resposta.usage_metadata)  # input_tokens + output_tokens = a tua fatura

# 🎮 BRINCA:
#  - Muda a SystemMessage para outra personalidade (avó, robô dos anos 80...)
#  - Tenta ler resposta["content"] em vez de resposta.content e vê o erro
#  - Troca o modelo por "claude-haiku-4-5" e compara velocidade/estilo
