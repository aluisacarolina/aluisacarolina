"""
05 — MEMÓRIA: o bot lembra-se de ti
===================================
SEGREDO que ninguém te conta no início: os LLMs NÃO têm memória nenhuma.
Cada .invoke() é uma pessoa nova a atender o telefone.

"Memória" = truque simples: guardas as mensagens todas numa lista
e reenvia-las TODAS em cada chamada. É isso. Não há magia.

    python 05_memoria_conversa.py
"""

from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage

modelo = init_chat_model("claude-opus-5", model_provider="anthropic")

# ── 1. Primeiro, a prova de que NÃO há memória ───────────────────────────
print("── Sem memória (duas chamadas separadas) ──")
r1 = modelo.invoke("O meu nome é Luísa e adoro gatos.")
print("Bot:", r1.content[:80], "...")
r2 = modelo.invoke("Qual é o meu nome?")
print("Bot:", r2.content[:120])
print("👆 Não faz ideia. Cada invoke é uma conversa do zero.\n")

# ── 2. A solução: o histórico é uma lista que TU manténs ────────────────
print("── Com memória (histórico reenviado) ──")

historico = [
    SystemMessage("És um assistente simpático e breve. Falas português de Portugal.")
]


def conversar(texto_do_utilizador: str) -> str:
    """Um turno de conversa: acrescenta, chama, guarda a resposta."""
    # 1. juntar a mensagem nova ao histórico
    historico.append(HumanMessage(texto_do_utilizador))
    # 2. enviar o histórico COMPLETO (é isto que cria a "memória")
    resposta = modelo.invoke(historico)
    # 3. guardar também a resposta do bot — senão ele esquece o que ELE disse
    historico.append(resposta)
    return resposta.content


print("Eu : O meu nome é Luísa e adoro gatos.")
print("Bot:", conversar("O meu nome é Luísa e adoro gatos."))
print()
print("Eu : Qual é o meu nome e do que gosto?")
print("Bot:", conversar("Qual é o meu nome e do que gosto?"))
print()
print(f"📊 O histórico tem agora {len(historico)} mensagens.")
print("   Cada turno novo reenviamos tudo → conversas longas ficam caras!")
print("   (soluções em produção: resumir/aparar o histórico — fica para depois)\n")

# ── 3. Versão interativa: fala TU com o bot ──────────────────────────────
print("── Chat interativo! Escreve 'sair' para terminar ──")
while True:
    try:
        texto = input("Tu : ").strip()
    except (EOFError, KeyboardInterrupt):
        break
    if texto.lower() in ("sair", "exit", "quit", ""):
        break
    print("Bot:", conversar(texto))

print("👋 Até já!")

# 🎮 BRINCA:
#  - Diz-lhe 3 factos sobre ti e depois pede um resumo do que ele sabe
#  - Adiciona um comando "/esquecer" que faz historico = [historico[0]]
#  - Imprime len(historico) a cada turno e vê o custo a crescer
