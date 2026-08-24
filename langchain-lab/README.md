# 🧪 LangChain Lab — o meu playground

Uma pasta para **brincar com LangChain sem medo**. Cada ficheiro é um exemplo
pequeno, isolado, que corre sozinho com `python nome_do_ficheiro.py`.
Sem projetos gigantes, sem configurações complicadas.

---

## 🗺️ O mapa mental (o esquema de tudo)

LangChain é basicamente LEGO para LLMs. As peças:

```
 ┌─────────────┐    ┌──────────────┐    ┌─────────────┐
 │   PROMPT    │ →  │    MODELO    │ →  │   PARSER    │
 │ (template)  │    │  (o cérebro) │    │ (arruma a   │
 │             │    │              │    │  resposta)  │
 └─────────────┘    └──────────────┘    └─────────────┘
        └────────────── CHAIN (a corrente que liga tudo) ──┘

 Extras que se encaixam:
 🧠 MEMÓRIA   → o modelo lembra-se da conversa
 📚 RAG       → o modelo lê os TEUS documentos antes de responder
 🔧 TOOLS     → o modelo pode usar ferramentas (calculadora, pesquisa...)
 🤖 AGENTE    → o modelo decide SOZINHO que ferramentas usar e quando
```

## 📁 Ordem de estudo (segue os números!)

| Ficheiro | O que aprendes | Dificuldade |
|---|---|---|
| [00_setup_teste.py](00_setup_teste.py) | Verificar se está tudo instalado e a chave funciona | 🟢 |
| [01_primeiro_chat.py](01_primeiro_chat.py) | Primeira chamada ao modelo | 🟢 |
| [02_prompt_templates.py](02_prompt_templates.py) | Prompts reutilizáveis com variáveis | 🟢 |
| [03_chains_lcel.py](03_chains_lcel.py) | Ligar peças com o operador `\|` (LCEL) | 🟡 |
| [04_output_estruturado.py](04_output_estruturado.py) | Respostas em JSON garantido (Pydantic) | 🟡 |
| [05_memoria_conversa.py](05_memoria_conversa.py) | O bot lembra-se do que disseste | 🟡 |
| [06_rag_mini.py](06_rag_mini.py) | RAG: o bot responde com base nos teus docs | 🔴 |
| [07_agente_com_tools.py](07_agente_com_tools.py) | Um agente que usa ferramentas sozinho | 🔴 |
| [ERROS_COMUNS.md](ERROS_COMUNS.md) | Os erros que TODA a gente comete (eu incluída) | 📖 |
| [DESAFIOS.md](DESAFIOS.md) | Jogos e casos reais para praticar | 🎮 |

---

## ⚙️ Setup (passo a passo, à prova de bala)

### 1. Cria um ambiente virtual (para não estragar o Python do sistema)

```bash
cd langchain-lab
python3 -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
```

> 💡 Sabes que está ativo quando aparece `(.venv)` no início da linha do terminal.

### 2. Instala as dependências

```bash
pip install -r requirements.txt
```

### 3. Cria o ficheiro com a tua chave de API

```bash
cp .env.example .env
```

Depois abre o `.env` e cola a tua chave da Anthropic
(cria uma em https://platform.claude.com → API Keys):

```
ANTHROPIC_API_KEY=sk-ant-...
```

> ⚠️ **NUNCA** faças commit do `.env`! Já está no `.gitignore`, mas fica o aviso.
> Uma chave no GitHub público = alguém a gastar o teu dinheiro em minutos.

### 4. Testa

```bash
python 00_setup_teste.py
```

Se aparecer `✅ Tudo pronto!`, estás lançada. Se não, o próprio script diz-te o que falta.

---

## 💰 Nota sobre custos

Estes exemplos usam `claude-opus-5`. Cada execução custa cêntimos, mas se
quiseres poupar enquanto brincas, troca o modelo por `claude-haiku-4-5`
(mais barato e rápido) em qualquer ficheiro — está sempre na mesma linha,
fácil de encontrar.

## 🧭 Filosofia desta pasta

1. **Corre primeiro, entende depois.** Executa o ficheiro, vê o resultado, depois lê o código.
2. **Parte tudo.** Muda valores, apaga linhas, vê o que rebenta. É assim que se aprende.
3. **Um conceito por ficheiro.** Se um ficheiro te confunde, volta ao anterior.
