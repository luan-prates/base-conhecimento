---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Prompt Evaluation"
aula: 7
titulo: "Entendendo estrutura dos exemplos"
duracao: "02:39"
status: transcrita
conteudo_id: 16862
video_id: "55c001ea-5eaf-44cd-a209-64ef1fea4916"
temas: []
---

# Entendendo estrutura dos exemplos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Prompt Evaluation](fc06-m08-prompt-evaluation.md)

← [Datasets](../m08-prompt-evaluation/fc06-m08-a06-datasets.md) · [Executando primeira avaliação](../m08-prompt-evaluation/fc06-m08-a08-executando-primeira-avaliacao.md) →

## Resumo da plataforma

### Estrutura mínima do projeto
Um laboratório de prompt evaluation precisa separar claramente prompts, dataset e scripts operacionais. A pasta `prompts` concentra as variações de instrução que serão testadas, enquanto o arquivo `dataset.jsonl` guarda os casos de entrada usados de forma repetível. Essa organização evita misturar lógica de experimento com dados e facilita comparar versões sem perder rastreabilidade. No cenário de revisão de código, a tarefa permanece a mesma e o que varia entre os exemplos é o código analisado.

### JSONL como formato de dataset
JSONL é um formato em que cada linha do arquivo contém um JSON completo e independente. Ele é útil para datasets de avaliação porque simplifica leitura incremental, versionamento e processamento por scripts, sem exigir carregar uma grande estrutura única na memória. Em vez de um array JSON monolítico, o arquivo vira uma sequência de registros autônomos, o que combina bem com pipelines de upload, inspeção e execução em lote. Quando o dataset cresce, esse formato também reduz atrito operacional para adicionar, remover ou revisar exemplos individualmente.

### Scripts `resetDataset` e `uploadDataset`
O script de reset existe para limpar o estado anterior do experimento na ferramenta de avaliação antes de reenviar os casos. Isso evita duplicidade, inconsistência entre versões do dataset e resultados contaminados por execuções antigas. Já o `uploadDataset` publica o conteúdo local para o LangSmith, transformando o arquivo fonte em um dataset utilizável pelos testes. Juntos, esses scripts criam um ciclo operacional simples: limpar, subir e então executar as avaliações sobre uma base controlada.

### Upload para LangSmith
Retomando o uso de LangSmith já conhecido, o upload serve para registrar os exemplos em um ambiente onde os prompts poderão ser executados e comparados de forma organizada. O ponto importante aqui não é a ferramenta em si, mas o fato de o dataset local virar uma referência compartilhada para os experimentos seguintes. Como a conta e os limites de uso influenciam o volume de exemplos, um conjunto menor pode ser suficiente para preparar o fluxo inicial sem perder a utilidade pedagógica. No exemplo, 18 entradas bastam para estruturar o laboratório antes de escalar a avaliação.

### Sequência pedagógica dos experimentos
Os exemplos foram organizados em três camadas de complexidade crescente. A primeira categoria cobre casos mais básicos e tende a enfatizar aspectos mais objetivos, servindo como porta de entrada para entender a mecânica da avaliação. Depois entram métricas de classificação, que exigem cálculo e agregação de resultados no dataset inteiro. Por fim, a comparação pairwise passa a responder qual prompt vence contra outro segundo um critério já definido.

### Precision, Recall e F1 no fluxo do projeto
Precision, recall e F1 aparecem na etapa seguinte porque exigem uma estrutura de avaliação mais disciplinada do que testes básicos. Essas métricas dependem de contabilizar acertos, falsos positivos e falsos negativos ao longo de vários exemplos, o que torna o dataset e sua organização ainda mais importantes. O ganho é sair de observações caso a caso para uma leitura agregada do comportamento do prompt. Quando o objetivo envolve classificação ou detecção, essas métricas mostram desequilíbrios que uma impressão qualitativa isolada não revela.

### Como navegar pelos exemplos
Os exemplos numerados funcionam como uma trilha de experimentação. Cada arquivo representa um recorte específico do que será analisado e da forma como essa análise evolui ao longo do projeto. A leitura correta não é tratar cada exemplo como algo isolado, mas como parte de uma progressão: primeiro entender a base operacional, depois medir com fórmulas e, por último, comparar alternativas de prompt diretamente. Esse encadeamento reduz confusão e deixa claro onde cada peça entra no processo de avaliação.

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior eu falei com vocês sobre dataset, tá? Então, o que nós temos aqui, tá? Eu tenho três categorias de exemplo aqui pra gente, tá? Nesse momento a gente vai focar nessa categoria número 1, que é básica, tá? Mas é básico, você vai entender o porquê. É básico, mas não é tão básico assim. E esse ponto básico aqui vai focar em muitas métricas, em muitos exemplos que estão naqueles aspectos que normalmente são mais objetivos, muitas vezes. Então, vamos nessa. Deixa eu abrir aqui para você, para você entender como é que funciona isso aqui. Então, seguinte. Se você olhar aqui, o que eu tenho dentro dessas minhas pastas dos meus arquivos? Eu tenho uma pasta prompts, onde eu tenho alguns prompts que eu vou utilizar. Eu tenho 10 exemplos aqui.

**[00:58]** Eu tenho o meu dataset.json aqui, e se você não sabe o que é JSON-EL no final, é um JSON in-line, tá? Ou seja, cada linha é um JSON completo, tá? Normalmente usa bastante isso para economizar espaço e tudo mais, então se você não conhece, é isso aqui. E se você perceber aqui, ó... Aqui está, basicamente, o meu dataset. São 18 entradas que eu criei aqui, eu não ia criar 100 e etc., senão eu ia até estourar a minha conta do LangSmith também. Beleza? Então, se você olhar aqui, a minha tarefa é sempre a mesma, mas aqui eu tenho os códigos que são diferentes ali. Beleza? O que eu tenho aqui de importante também é o seguinte, eu tenho um script que eu chamo de reset, ou seja, eu apago meu dataset inteiro da ferramenta, eu tenho um script chamado de UploadDataset, que eu faço o upload desse dataset, nesse caso no Langsmith, e aí cada um desses exemplos, de 1 a 10 aqui para mim, são exemplos que a gente vai entender o que ele está analisando e como isso está sendo analisado ao longo do tempo. Maravilha? Então, Aqui está a estrutura básica de como a gente vai trabalhar nessa nossa primeira etapa com esses exemplos. Depois disso, a gente vai para um ponto um pouquinho mais complexo, que é a parte de precision. Ele é mais complexo, realmente. Vai trabalhar com recall, vai trabalhar com precision, vai trabalhar com F1 e etc. Não é tão complexo, mas a gente vai ter que desenvolver fórmula. E depois, por último, pairwise para a gente fazer comparações de prompt.

**[02:32]** Beleza? Então, no próximo vídeo, vamos começar com o nosso exemplo número 1. Vamos nessa!

---

← [Datasets](../m08-prompt-evaluation/fc06-m08-a06-datasets.md) · [Executando primeira avaliação](../m08-prompt-evaluation/fc06-m08-a08-executando-primeira-avaliacao.md) →
