"""
04 — OUTPUT ESTRUTURADO (JSON garantido)
========================================
Problema real nº1 com LLMs: pedes JSON, o modelo devolve
"Claro! Aqui está o teu JSON: ```json ..." e o teu json.loads() rebenta.

Solução: .with_structured_output() + Pydantic.
Defines a "forma" da resposta como uma classe, e o LangChain garante
que recebes um objeto Python validado. Sem parsing manual, sem sustos.

É ISTO que se usa em produção para extrair dados de texto.

    python 04_output_estruturado.py
"""

from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field

modelo = init_chat_model("claude-opus-5", model_provider="anthropic")


# ── 1. Definir a FORMA da resposta ───────────────────────────────────────
# Cada campo tem um tipo e uma descrição — a descrição É prompt engineering:
# o modelo lê-a para saber o que pôr em cada campo. Capricha nela!
class Contacto(BaseModel):
    """Dados de contacto extraídos de um texto."""

    nome: str = Field(description="Nome completo da pessoa")
    email: str | None = Field(description="Email, se mencionado", default=None)
    empresa: str | None = Field(description="Empresa onde trabalha", default=None)
    interesse: str = Field(description="O que a pessoa quer, numa frase curta")
    urgente: bool = Field(description="True se a mensagem parecer urgente")


# ── 2. "Vestir" o modelo com a estrutura ─────────────────────────────────
modelo_estruturado = modelo.with_structured_output(Contacto)

# ── 3. Extrair dados de um texto desarrumado ─────────────────────────────
email_recebido = """
Boas! Sou a Marta Ferreira, da Loja do Gato (marta@lojadogato.pt).
Precisamos URGENTEMENTE de alguém que nos monte um chatbot para o site,
os clientes não param de perguntar os horários. Podem ligar hoje?
"""

contacto = modelo_estruturado.invoke(
    f"Extrai os dados de contacto deste email:\n\n{email_recebido}"
)

# ── 4. Repara: isto é um OBJETO Python, não texto! ──────────────────────
print(type(contacto))          # <class '__main__.Contacto'>
print("Nome:    ", contacto.nome)
print("Email:   ", contacto.email)
print("Empresa: ", contacto.empresa)
print("Interesse:", contacto.interesse)
print("Urgente? ", "🔥 SIM" if contacto.urgente else "não")

# Podes usar diretamente em código: if contacto.urgente: enviar_alerta()...


# ── 5. Caso real: classificar tickets de suporte ─────────────────────────
from typing import Literal


class Ticket(BaseModel):
    categoria: Literal["faturação", "técnico", "reclamação", "elogio"] = Field(
        description="Categoria do ticket"
    )
    prioridade: Literal["baixa", "média", "alta"] = Field(
        description="Alta = cliente zangado ou serviço em baixo"
    )
    resumo: str = Field(description="Resumo em máximo 10 palavras")


classificador = modelo.with_structured_output(Ticket)

mensagens_clientes = [
    "O site está em baixo há 3 horas e estou a perder vendas!!!",
    "Adorei o novo design, parabéns à equipa 😊",
    "Fui cobrada duas vezes este mês, quero o reembolso.",
]

print("\n── Triagem automática de tickets ──")
for msg in mensagens_clientes:
    t = classificador.invoke(msg)
    print(f"[{t.prioridade.upper():>5}] {t.categoria:<12} → {t.resumo}")

# 🎮 BRINCA:
#  - Adiciona um campo "sentimento" ao Ticket (Literal["positivo","negativo","neutro"])
#  - Cria um extrator de eventos: data, local, hora a partir de uma frase solta
#  - Passa um texto SEM email e confirma que contacto.email vem None
