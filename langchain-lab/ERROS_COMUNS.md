# 🐛 Erros comuns (e como sobreviver a eles)

Toda a gente tropeça nestes. Guarda esta página nos favoritos.

---

## 1. `AttributeError` / imprimir a resposta e sair `content='...' additional_kwargs=...`

**O que fizeste:** trataste a resposta do modelo como string.

```python
resposta = modelo.invoke("olá")
print(resposta.upper())   # 💥 AIMessage não tem .upper()
```

**A regra:** o modelo devolve um `AIMessage`. O texto está em `.content`.

```python
print(resposta.content.upper())   # ✅
```

Ou mete um `StrOutputParser()` no fim da chain e recebe logo string.

---

## 2. `AuthenticationError` / `api_key not found`

**Checklist na ordem certa:**
1. O ficheiro chama-se mesmo `.env` (não `env.txt`, não `.env.example`)?
2. Chamaste `load_dotenv()` **antes** de criar o modelo?
3. A chave não tem espaços nem aspas à volta?
4. Estás a correr o script na pasta onde o `.env` está?

---

## 3. `KeyError` ao usar um template

```python
template.invoke({"idioma": "francês"})   # 💥 falta {texto}
```

O template exige TODAS as variáveis. Vê quais são com:

```python
print(template.input_variables)
```

---

## 4. O bot "esquece" a conversa

Não é bug — é assim que funciona! LLMs não têm memória.
Se não reenviares o histórico todo em cada chamada, cada mensagem
é uma conversa nova. Ver [05_memoria_conversa.py](05_memoria_conversa.py).

**Erro subtil dentro deste erro:** guardar só as TUAS mensagens e
esquecer as respostas do bot. Ele deixa de saber o que ele próprio disse.

---

## 5. Pedir JSON "por favor" no prompt

```python
modelo.invoke("Responde em JSON com nome e idade")  # 🎲 lotaria
```

Às vezes vem JSON, às vezes vem "Claro! Aqui está: ```json ...".
**Nunca** faças parsing à mão. Usa `.with_structured_output(MinhaClasse)` —
ver [04_output_estruturado.py](04_output_estruturado.py).

---

## 6. `RateLimitError` (429)

Fizeste chamadas demais depressa demais (acontece muito com `.batch` grande).
- Espera uns segundos e tenta de novo (o SDK já faz retry sozinho 2x)
- Reduz o tamanho do batch
- Se persistir: o teu tier de API tem limites baixos, verifica na consola

---

## 7. Imports que mudam de sítio entre versões

O LangChain reorganizou-se várias vezes. Se um tutorial antigo der
`ImportError`, procura o import nas variantes:

| Se falha... | Tenta... |
|---|---|
| `from langchain.prompts import ...` | `from langchain_core.prompts import ...` |
| `from langchain.schema import ...` | `from langchain_core.messages import ...` |
| `from langchain.llms import ...` | está obsoleto — usa `init_chat_model` |

Regra de ouro: tutoriais de antes de 2024 = desconfiar de todos os imports.

---

## 8. Conversas longas ficam lentas e caras

Reenviar o histórico todo custa tokens em CADA chamada.
100 mensagens de histórico = pagas as 100 sempre.
Soluções (por ordem de esforço): aparar as N mais antigas → resumir
o início da conversa → usar compaction/context management do fornecedor.

---

## 9. O agente ignora as ferramentas (ou usa a errada)

O modelo escolhe a tool **pela docstring**. Docstring vaga = escolha má.

```python
@tool
def buscar(x: str) -> str:
    """Busca coisas."""            # ❌ busca o quê?? quando??
```

```python
@tool
def consultar_stock(produto: str) -> str:
    """Consulta quantas unidades de um produto existem em stock.
    Usa sempre que perguntarem por disponibilidade."""   # ✅
```

---

## 10. Segredos no GitHub

Se a chave foi parar a um commit, **revoga-a já** na consola da Anthropic
(apagar o commit não chega — o histórico do git lembra-se de tudo).
Prevenção: `.env` no `.gitignore` desde o primeiro commit.

---

## 11. `temperature` e afins a dar erro 400

Os modelos mais recentes da Anthropic (Opus 4.7+) **rejeitam**
`temperature`/`top_p`/`top_k`. Se um tutorial os usar, simplesmente apaga
o parâmetro — controla-se o estilo pelo prompt.
