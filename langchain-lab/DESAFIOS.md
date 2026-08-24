# 🎮 Desafios — jogos e casos reais

Aprender a sério = construir coisas. Aqui tens desafios por nível.
Cada um usa só conceitos dos ficheiros que já estudaste.

---

## 🟢 Nível 1 — Aquecimento (depois do 01 e 02)

### 1.1 O Gerador de Desculpas
Um template com `{situacao}` e `{nivel_de_drama}` (1 a 10) que gera
desculpas criativas para chegar atrasada. Testa com nível 1 vs nível 10.

### 1.2 Tradutor de "Corporativês"
Recebe uma frase honesta ("isto nunca vai funcionar") e devolve a versão
diplomática de email de empresa. Depois faz o inverso!

### 1.3 Jogo: Adivinha o Prompt 🎲
Com uma colega (ou sozinha): uma escreve um system prompt secreto e a outra,
só vendo as respostas do bot, tenta adivinhar as instruções. Ótimo para
perceber quanto o system prompt molda o comportamento.

---

## 🟡 Nível 2 — Chains e estrutura (depois do 03 e 04)

### 2.1 Pipeline de Conteúdo
Chain de 3 etapas: `ideia → guião de post → versão com hashtags`.
Cada etapa é um prompt diferente ligado por `|`.

### 2.2 O Detetor de Spam
Com `with_structured_output`, classifica emails em
`spam / importante / newsletter` com um campo `confianca` (0 a 1).
Cria 10 emails de teste e mede quantos acerta.

### 2.3 Extrator de Recibos
Dás-lhe texto de um recibo ("2x café 1,20€, 1 tosta 3,50€...") e ele devolve
um objeto com lista de itens, cada um com nome, quantidade e preço, e o total.
**Bónus:** valida com Python se o total bate certo com a soma dos itens!

### 2.4 Jogo: Cadáver Esquisito 📝
Uma chain onde cada etapa continua a história da anterior mas com um género
diferente (terror → comédia romântica → documentário). 3 etapas, uma história.

---

## 🔴 Nível 3 — Memória, RAG e agentes (depois do 05, 06 e 07)

### 3.1 O Bot da Sebenta
Pega nos teus apontamentos de estudo (em texto), mete-os como documentos
no exemplo de RAG, e faz perguntas de revisão. Estudo ativo de borla!

### 3.2 Jogo: Quem é Quem? 🕵️
O bot "é" uma personagem famosa (system prompt secreto, escolhe aleatório
de uma lista com `random.choice`). Tu fazes perguntas de sim/não usando o
chat com memória do 05. Adivinha em menos de 10 perguntas!

### 3.3 Agente Gestor de Tarefas
Um agente com 3 tools: `adicionar_tarefa`, `listar_tarefas`, `concluir_tarefa`
(uma lista Python serve de "base de dados"). Depois pede coisas ambíguas
tipo "despacha a primeira da lista" e vê se ele se orienta.

### 3.4 Caso real: Triagem de Suporte Completa
Junta TUDO: uma mensagem de cliente entra →
1. classifica (04: estruturado) →
2. se for pergunta frequente, responde com RAG sobre a tua FAQ (06) →
3. se for urgente, um agente "regista o ticket" com uma tool (07).

Isto é literalmente o esqueleto de um produto vendável. 💼

---

## 🏆 Nível Boss Final

### O Assistente da Pastelaria™
Um chat interativo (input loop do 05) que:
- tem memória da conversa,
- responde sobre horários/preços com RAG,
- regista encomendas com tools,
- e no fim de cada sessão produz um resumo estruturado (Pydantic)
  do que o cliente quis.

Se conseguires isto, já não estás a aprender LangChain — já sabes. 🎓

---

## 📏 Como saber se está "bem feito"?

- Corre sem erros com inputs normais **e** com inputs parvos ("asdfgh")
- O bot admite quando não sabe (em vez de inventar)
- Consegues explicar cada linha a outra pessoa
- Se mudares o modelo (`claude-haiku-4-5`), continua a funcionar
