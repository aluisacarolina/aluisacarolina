"""
00 — TESTE DE SETUP
===================
Corre isto PRIMEIRO. Verifica se tens tudo instalado e se a chave funciona.

    python 00_setup_teste.py
"""

import sys

# ── Passo 1: as bibliotecas estão instaladas? ────────────────────────────
try:
    import langchain
    import langchain_anthropic
    from dotenv import load_dotenv
except ImportError as e:
    print(f"❌ Falta uma biblioteca: {e.name}")
    print("   Solução: pip install -r requirements.txt")
    print("   (e confirma que o ambiente virtual está ativo — vês '(.venv)' no terminal?)")
    sys.exit(1)

print(f"✅ langchain instalado (versão {langchain.__version__})")

# ── Passo 2: a chave de API existe? ──────────────────────────────────────
import os

load_dotenv()  # lê o ficheiro .env e carrega as variáveis

chave = os.getenv("ANTHROPIC_API_KEY")
if not chave:
    print("❌ Não encontrei a ANTHROPIC_API_KEY.")
    print("   Solução: cp .env.example .env  → depois cola a tua chave no .env")
    sys.exit(1)
if "a-tua-chave" in chave:
    print("❌ O .env ainda tem o texto de exemplo. Cola lá a tua chave real!")
    sys.exit(1)

print("✅ Chave de API encontrada")

# ── Passo 3: conseguimos falar com o modelo? ─────────────────────────────
from langchain.chat_models import init_chat_model

print("⏳ A testar uma chamada real ao modelo...")
try:
    modelo = init_chat_model("claude-opus-5", model_provider="anthropic")
    resposta = modelo.invoke("Diz apenas: olá!")
    print(f"✅ O modelo respondeu: {resposta.content}")
    print("\n🎉 Tudo pronto! Avança para o 01_primeiro_chat.py")
except Exception as e:
    print(f"❌ A chamada falhou: {e}")
    print("   Causas comuns: chave inválida, sem créditos na conta, ou sem internet.")
    sys.exit(1)
