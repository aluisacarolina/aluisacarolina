"""
07 — AGENTES: o modelo que USA ferramentas sozinho
==================================================
Diferença crucial:

  CHAIN  → TU defines os passos (prompt → modelo → parser). Sempre iguais.
  AGENTE → o MODELO decide os passos. "Preciso da calculadora? Do stock?
           Vou chamar, ver o resultado, e decidir o que fazer a seguir."

Uma "tool" é só uma função Python com o decorador @tool.
A docstring é ESSENCIAL: é assim que o modelo sabe quando usar a ferramenta.

    python 07_agente_com_tools.py
"""

from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain_core.tools import tool

# ── 1. Definir as ferramentas (funções normais + @tool) ──────────────────

# Uma "base de dados" fictícia de stock
STOCK = {"pastel de nata": 42, "croissant": 0, "bolo de cenoura": 7}

@tool
def consultar_stock(produto: str) -> str:
    """Consulta quantas unidades de um produto existem em stock.
    Usa esta ferramenta sempre que perguntarem por disponibilidade."""
    qtd = STOCK.get(produto.lower())
    if qtd is None:
        return f"Produto '{produto}' não existe. Produtos: {list(STOCK)}"
    return f"{produto}: {qtd} unidades em stock"

@tool
def calcular(expressao: str) -> str:
    """Calcula uma expressão matemática simples, ex: '3 * 1.40'.
    Usa para qualquer conta — nunca faças contas de cabeça."""
    try:
        # eval limitado — só números e operadores (nunca uses eval "à solta"!)
        permitidos = set("0123456789+-*/.() ")
        if not set(expressao) <= permitidos:
            return "Expressão inválida."
        return str(eval(expressao))
    except Exception as e:
        return f"Erro no cálculo: {e}"

@tool
def registar_encomenda(produto: str, quantidade: int) -> str:
    """Regista uma encomenda de um produto. Confirma sempre o stock primeiro."""
    return f"✅ Encomenda registada: {quantidade}x {produto}"


# ── 2. Criar o agente: modelo + ferramentas + instruções ────────────────
modelo = init_chat_model("claude-opus-5", model_provider="anthropic")

agente = create_agent(
    model=modelo,
    tools=[consultar_stock, calcular, registar_encomenda],
    system_prompt=(
        "És o assistente de vendas da Pastelaria Céu Azul. "
        "O pastel de nata custa 1,40€, o croissant 2€, o bolo de cenoura 2,50€/fatia. "
        "Antes de registar encomendas, verifica SEMPRE o stock. "
        "Usa a calculadora para os totais. Responde em português de Portugal."
    ),
)

# ── 3. Fazer um pedido que OBRIGA a usar várias ferramentas ─────────────
pergunta = "Quero encomendar 6 pastéis de nata e 2 croissants. Quanto vou pagar?"

print(f"❓ {pergunta}\n")
print("── O agente a trabalhar (repara nos passos!) ──")

# .stream() mostra cada passo: chamada a ferramenta → resultado → decisão
resultado = agente.invoke({"messages": [("user", pergunta)]})

# O resultado traz TODAS as mensagens da "conversa interna" do agente:
for msg in resultado["messages"]:
    tipo = type(msg).__name__
    if tipo == "HumanMessage":
        continue
    if getattr(msg, "tool_calls", None):
        for tc in msg.tool_calls:
            print(f"  🔧 Chamou {tc['name']}({tc['args']})")
    elif tipo == "ToolMessage":
        print(f"  ↩️  Resultado: {msg.content}")

print("\n── Resposta final ──")
print(resultado["messages"][-1].content)

# 👆 Repara: o agente sozinho descobriu que o croissant tem 0 de stock
#    e (esperamos!) avisou-te em vez de registar a encomenda às cegas.

# 🎮 BRINCA:
#  - Adiciona uma tool "aplicar_desconto(total, percentagem)" e pede "com 10% de desconto"
#  - Apaga a docstring de consultar_stock e vê o agente perder-se
#  - Pergunta algo que não precisa de ferramentas ("olá!") — ele não as usa
#  - Mete STOCK["croissant"] = 50 e repete a encomenda
