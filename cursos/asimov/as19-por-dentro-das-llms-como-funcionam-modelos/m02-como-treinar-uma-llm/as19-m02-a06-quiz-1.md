---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Como treinar uma LLM?"
aula: 6
titulo: "Quiz 1"
duracao: ""
status: material
conteudo_id: 70627
video_id: ""
temas: []
---

# Quiz 1

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Como treinar uma LLM?](as19-m02-como-treinar-uma-llm.md)

← [Quarta etapa – O Supervised Fine-Tuning](../m02-como-treinar-uma-llm/as19-m02-a05-quarta-etapa-o-supervised-fine-tuning.md) · [Lidando com Alucinações e usando Ferramentas](../m03-aprimorando-uma-llm/as19-m03-a01-lidando-com-alucinacoes-e-usando-ferramentas.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. O processo de tokenização transforma o texto bruto em __________, que são unidades numéricas que a rede neural consegue manipular.**

- blocos de HTML
- tokens
- variáveis lógicas
- caracteres especiais

**2. Qual é a diferença mais significativa entre o pretraining e o supervised fine-tuning?**

- O pretraining usa apenas dados sintéticos, enquanto o SFT usa a internet inteira
- O SFT é responsável pela compreensão matemática do modelo, enquanto o pretraining lida apenas com gramática
- O pretraining ensina o modelo a executar ferramentas, enquanto o SFT remove essa capacidade
- No pretraining o modelo aprende padrões gerais da linguagem; no SFT ele aprende como se comportar como um assistente

**3. Analise as afirmações: I. Modelos base tendem a alucinar com frequência porque apenas simulam padrões da internet, sem entender tarefas específicas. II. Após o supervised fine-tuning, o modelo passa a reconhecer sua função de “assistente” graças a novos tokens especiais como im_start e im_end.**

- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Falsa

**4. Durante o pré-treinamento, qual é o principal objetivo de usar conjuntos massivos de dados como o Common Crawl ou o FineWeb?**

- Ensinar o modelo a identificar imagens e vídeos
- Reduzir o custo computacional do treinamento
- Aumentar artificialmente o vocabulário de tokens
- Permitir que o modelo aprenda padrões gerais da linguagem humana através de grandes quantidades de texto

**5. Considere o comportamento de um modelo base ao receber o prompt abaixo: `gato → cat cachorro → dog água → water Por que ele consegue completar corretamente o padrão mesmo sem ter sido treinado como tradutor?**

- Porque o in-context learning permite inferir padrões apresentados no próprio prompt
- Porque o modelo sempre traduz automaticamente palavras em português
- Porque o supervised fine-tuning força o modelo a memorizar tabelas de tradução
- Porque modelos base possuem acesso direto à internet durante a inferência

---

← [Quarta etapa – O Supervised Fine-Tuning](../m02-como-treinar-uma-llm/as19-m02-a05-quarta-etapa-o-supervised-fine-tuning.md) · [Lidando com Alucinações e usando Ferramentas](../m03-aprimorando-uma-llm/as19-m03-a01-lidando-com-alucinacoes-e-usando-ferramentas.md) →
