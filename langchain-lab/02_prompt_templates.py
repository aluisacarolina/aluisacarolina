"""
02 — PROMPT TEMPLATES
=====================
Problema: não queres escrever o prompt à mão de cada vez.
Solução: templates com "buracos" ({variáveis}) que preenches depois.

Pensa nisto como f-strings do Python, mas com superpoderes:
validam as variáveis e encaixam-se em chains (próximo ficheiro).

    python 02_prompt_templates.py
"""

from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

modelo = init_chat_model("claude-opus-5", model_provider="anthropic")

# ── 1. Criar o template ──────────────────────────────────────────────────
# Cada tuplo é (papel, texto). Os {buracos} são preenchidos depois.
template = ChatPromptTemplate.from_messages([
    ("system", "És um tradutor profissional. Traduzes para {idioma}, "
               "mantendo o tom original. Respondes SÓ com a tradução."),
    ("user", "{texto}"),
])

# ── 2. Preencher o template ──────────────────────────────────────────────
# .invoke() num template devolve as mensagens prontas (ainda NÃO chama o modelo!)
prompt_pronto = template.invoke({
    "idioma": "francês",
    "texto": "A vida é curta demais para código mal escrito.",
})

print("── O que o template gerou (espreita os bastidores) ──")
print(prompt_pronto.to_messages())
print()

# ── 3. Agora sim, enviar ao modelo ───────────────────────────────────────
resposta = modelo.invoke(prompt_pronto)
print("── Tradução ──")
print(resposta.content)
print()

# ── 4. O mesmo template, outros valores — é essa a vantagem! ────────────
for idioma in ["japonês", "italiano", "alemão"]:
    r = modelo.invoke(template.invoke({"idioma": idioma, "texto": "Bom dia!"}))
    print(f"{idioma}: {r.content}")

# 🎮 BRINCA:
#  - Esquece uma variável: template.invoke({"idioma": "francês"}) → vê o KeyError
#    (o template protege-te de enviar prompts meio vazios!)
#  - Cria um template "gerador de nomes de startups" com {setor} e {vibe}
#  - Adiciona uma 3ª variável {formalidade} ao tradutor
