---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Prompt Evaluation"
aula: 16
titulo: "Cenas para os próximos capítulos"
duracao: "04:32"
status: transcrita
conteudo_id: 16871
video_id: "908787f2-696b-4c3d-be80-e01ae573e811"
temas: []
---

# Cenas para os próximos capítulos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Prompt Evaluation](fc06-m08-prompt-evaluation.md)

← [Alucinação e sem utilidade](../m08-prompt-evaluation/fc06-m08-a15-alucinacao-e-sem-utilidade.md) · [Precision](../m09-evaluation-comparativa/fc06-m09-a01-precision.md) →

## Resumo da plataforma

### Síntese do pipeline de avaliação
Avaliar prompts é um processo de engenharia porque o mesmo dataset pode sustentar várias leituras de qualidade, desde que as métricas estejam alinhadas ao objetivo já definido. O ponto central não é acumular scores, mas extrair sinais úteis para decidir se um prompt atende ao comportamento esperado. Essa estrutura permite comparar versões de forma reproduzível, em vez de depender apenas de impressão subjetiva.

### Métricas subjetivas e métricas determinísticas no mesmo fluxo
No mesmo experimento, convivem evaluators que julgam por meio de outro LLM e verificações mais exatas, como validação estrutural e comparações determinísticas. Retomando o cenário de revisão de código, critérios como correctness, relevance, faithfulness, conciseness e helpfulness entram como julgamento subjetivo quando um modelo atua como juiz; já schema validation, embedding similarity, string similarity e exact match entram como sinais mais objetivos. A consequência prática é que um pipeline maduro combina tipos diferentes de evidência, porque cada métrica captura uma dimensão distinta do comportamento do prompt.

### Ponte para precision, recall e F1
Precision, recall e F1 pertencem ao grupo de métricas de classificação e exigem uma camada adicional de formalização. Elas importam quando a saída precisa decidir entre classes ou estados observáveis, como tratar um achado como erro real ou não, ou decidir se um pull request deveria receber merge. Nesse contexto, não basta um evaluator genérico: é preciso contar acertos, falsos positivos e falsos negativos, aplicar fórmulas explícitas e transformar o resultado em medida operacional de desempenho.

### Como essas métricas entram na implementação
Essas métricas normalmente pedem implementação própria ou, no mínimo, uma instrumentação mais explícita do experimento. O fluxo envolve escrever funções, separar resultados por categoria, calcular proporções e consolidar os números em precision, recall e F1. Isso explica por que nem toda ferramenta expõe essas métricas de forma direta: elas dependem de como a tarefa foi modelada e de como a classificação foi extraída da saída do prompt ou do agente.

### Classificação aplicada ao cenário de revisão de código
Retomando o mesmo cenário de revisão de código, a próxima camada não é reavaliar estilo ou utilidade, mas medir capacidade de classificar corretamente problemas. A pergunta passa a ser quantitativa: quantos problemas reais o sistema encontrou, quantos ele inventou e quantos deixou passar. Esse enquadramento é especialmente importante quando a saída do prompt influencia decisões como aprovar merge, sinalizar risco ou priorizar correções.

### Precisão também vale para agentes, não só para prompts
A lógica de classificação não se limita ao texto final gerado por um prompt isolado. Quando um agente executa vários passos intermediários, consulta contexto e produz uma decisão final, precision, recall e F1 continuam sendo formas válidas de medir o quanto esse processo acerta. O valor dessas métricas está em resumir, em números comparáveis, a confiabilidade do comportamento produzido após toda a cadeia de processamento.

### Ponte para avaliação pairwise com juiz customizado
A comparação pairwise entra quando o objetivo deixa de ser apenas medir um prompt isoladamente e passa a ser decidir qual de duas versões é melhor no mesmo dataset. Em vez de olhar scores independentes e inferir manualmente um vencedor, o sistema confronta duas saídas diretamente e delega o julgamento a um juiz. O ponto novo aqui é que o critério de comparação também vira prompt: o juiz precisa receber instruções explícitas sobre como decidir entre as alternativas.

### Como funciona a comparação direta entre prompts
No pairwise, duas respostas geradas para a mesma entrada são colocadas lado a lado, e o evaluator decide qual delas vence segundo uma rubrica definida pela equipe. Retomando o exemplo recorrente, o mesmo caso de revisão de código seguirá adiante para comparar prompts concorrentes não por impressão geral, mas por julgamento estruturado entre saídas. Escrever o prompt do juiz é decisivo porque ele determina o que conta como vitória: mais precisão, melhor aderência ao código, menos alucinação ou outro critério operacional relevante.

## Transcrição

**[00:01]** Bom, pessoal, seguinte, vamos juntar algumas pontas agora, tá? Se você percebeu, nós conseguimos fazer diversas avaliações utilizando os mesmos, como que eu posso dizer, o mesmo dataset. A gente conseguiu entender que essas métricas elas conseguem, no final das contas, nos mostrar informações cuja elas vão ser úteis para a gente atender os nossos objetivos que a gente vai escolher na hora que a gente vai fazer a avaliação de um prompt. Então, por isso que essas métricas são tão importantes. Por outro lado, o que acontece? Muitas dessas métricas, tá? Elas trabalham de uma forma um pouco mais exata. Muitas dessas métricas, de forma geral, nós estamos passando algumas instruções. Muitas delas a gente passou com ou sem referência. E muitos avaliadores que a gente utilizou do LangChain, alguns deles são mais diretos, né? Porque utilizaram uma fórmula customizada, como eu mostrei pra vocês.

**[01:09]** Mas outros avaliadores que a gente utilizou, deu para perceber que ele executou uma I.A. por trás para rodar. E aí, nesse caso, houve sim avaliações subjetivas. Se você olhar, correctness, relevance, faithfulness, conciseness, helpfulness, todos esses tipos de métricas foram subjetivas. E essa subjetividade aconteceu por quê? Porque, nesse caso, quem fez o julgamento foi um outro LLM. Então, a gente trabalhou aqui com métricas. subjetivas, trabalhando com LLM as Judge, e, ao mesmo tempo, a gente trabalhou com algumas métricas objetivas e determinísticas, como a parte de validação de JSON, o Schema, a gente falou do Embedding Similarity, a gente falou do String Similarity também, tá? Então, a gente trabalhou com o ExecMatch também, eu acredito que sim, E o único que a gente acabou não falando é o Precision, Recall e F1. Porque esses caras aqui, na realidade, são métricas conhecidas, importantes, padrão de mercado, mas nem todas as ferramentas implementam isso claramente, principalmente porque elas têm relações diretas umas com as outras.

**[02:33]** Então, a gente vai ter um próximo capítulo, onde nós vamos falar especificamente sobre métricas de precisão. E essas métricas de precisão, você vai perceber que eu vou ter que mostrar, de forma geral, um pouquinho de teoria. A gente vai escrever uma função, a gente vai fazer algumas divisões, a gente vai pegar alguns resultados, a gente vai usar algumas fórmulas para criar esse sistema para que a gente consiga ter essas informações, porque elas realmente são importantes, principalmente em conceitos de classificação. E a classificação é algo tão importante que é aquilo que define se aquilo é um erro ou não é um erro. Esse pull request pode ser dado merge ou não. Ou seja, eu consigo classificar problemas que eu tenho e, baseado nessas informações, eu consigo garantir qual é o meu nível de precisão.

**[03:32]** das informações que eu estou tomando, qual é o nível de precisão que o meu prompt está retornando baseado em tarefas que eu acabei passando para ele, ou até mesmo o meu agente, ou seja, o agente fez diversos processamentos ali, quanto que eu consigo garantir de precisão que ele teve? Quanto que foi o recall? Quanto que foi o F1? Então, o nosso próximo passo, nosso próximo capítulo, é ir em cima desse aspecto, que é extremamente importante, na minha opinião, e também num outro aspecto, que é a parte de pairwise, que é exatamente quando a gente está fazendo já comparações diretas de um mesmo dataset, com prompts diferentes, e fazer... bater os resultados de quem é o melhor ou não, baseado num juiz. E esse juiz, nós vamos escrever o prompt dele, inclusive. Beleza? Então, cenas para os nossos próximos capítulos. Vamos nessa!

---

← [Alucinação e sem utilidade](../m08-prompt-evaluation/fc06-m08-a15-alucinacao-e-sem-utilidade.md) · [Precision](../m09-evaluation-comparativa/fc06-m09-a01-precision.md) →
