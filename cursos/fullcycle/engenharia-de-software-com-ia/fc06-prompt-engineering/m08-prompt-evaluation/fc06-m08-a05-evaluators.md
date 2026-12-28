---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Prompt Evaluation"
aula: 5
titulo: "Evaluators"
duracao: "10:14"
status: transcrita
conteudo_id: 16860
video_id: "2dbb2286-d33f-42bd-bc71-ee0ecca0bff1"
temas: []
---

# Evaluators

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Prompt Evaluation](fc06-m08-prompt-evaluation.md)

← [Métricas e tipos de avaliação](../m08-prompt-evaluation/fc06-m08-a04-metricas-e-tipos-de-avaliacao.md) · [Datasets](../m08-prompt-evaluation/fc06-m08-a06-datasets.md) →

## Resumo da plataforma

### Runner como agente executor
Runner é o agente que efetivamente roda a avaliação definida pela equipe. Objetivo e métrica dizem o que medir e como medir; o runner responde quem aplica essa checagem sobre entradas, saídas e, quando existir, uma referência. Em implementações reais, esse executor pode ser código determinístico, uma LLM configurada para julgar respostas ou um avaliador especializado em comparação entre alternativas.

### Code Evaluator
Code Evaluator é um evaluator implementado como lógica programática: fórmula, regra ou função que inspeciona o resultado gerado e devolve um valor avaliativo. Ele normalmente opera sobre três elementos: input, output e um campo opcional de referência, usado quando existe ground truth para comparação. O retorno costuma ser estruturado e simples de consumir por pipeline, como número, string categórica ou booleano.

### Referência e ground truth no evaluator
A referência é o valor esperado usado pelo evaluator para decidir se a saída ficou dentro ou fora do critério definido. Quando ela existe, o evaluator deixa de apenas inspecionar a resposta e passa a compará-la contra uma base explícita, o que viabiliza métricas determinísticas como Exact Match. Sem essa referência, a avaliação ainda pode existir, mas tende a depender de julgamento por rubrica em vez de comparação direta.

### Exact Match como exemplo de execução por código
Retomando o uso de métricas já estabelecidas, Exact Match é um caso típico de Code Evaluator porque a regra de decisão é literal: a saída coincide exatamente com a referência ou não. Se a pergunta tem como ground truth `PostgreSQL` e a resposta também é `PostgreSQL`, o evaluator pode retornar algo como `key = Exact Match` e `score = 1`; caso contrário, `score = 0`. Esse formato binário é útil quando a tarefa exige correspondência exata e não tolera variação intermediária.

### LLM as Judge como evaluator
LLM as Judge usa uma LLM para aplicar critérios subjetivos já definidos por rubrica ou instrução. Em vez de calcular igualdade literal, esse evaluator interpreta a resposta segundo dimensões como relevância ou conciseness e devolve um score acompanhado, em muitos casos, de comentário justificativo. Se a pergunta é sobre goroutines em Go e a resposta fala de threads em Java, o evaluator pode atribuir baixa relevância porque a saída não atende ao domínio solicitado.

### Pairwise evaluator versus pairwise evaluation
Pairwise evaluation é o método comparativo entre duas saídas; pairwise evaluator é o agente que executa essa comparação e produz o resultado. A diferença importa porque o critério comparativo já pode estar definido previamente, mas ainda é preciso um executor que receba as duas respostas, aplique esse critério e devolva uma preferência. Em um caso com o mesmo input, se a resposta A usa `context.WithTimeout` e a B sugere `time.Sleep`, o evaluator pode retornar `pairwise preference = A` por aderência técnica ao problema.

### Summary Evaluator
Summary Evaluator agrega resultados individuais de vários exemplos e os transforma em métricas consolidadas. Ele existe porque olhar item por item em um dataset maior dificulta perceber o comportamento geral do prompt, enquanto o resumo mostra tendência, taxa de acerto e desempenho agregado. Em um conjunto de dez casos, esse evaluator pode compilar pass rate, precision, recall e F1 para representar o experimento em poucas medidas finais.

### Métricas agregadas
Métricas agregadas são valores calculados a partir do conjunto de avaliações individuais, não de um único exemplo isolado. Elas servem para responder como o prompt se comporta no dataset como um todo, reduzindo o risco de concluir algo com base em casos pontuais. Pass rate, precision, recall e F1 entram nessa camada porque resumem distribuição de acertos e erros ao longo da amostra avaliada.

### Composite Evaluator
Composite Evaluator combina múltiplas métricas em um score derivado por fórmula definida pela equipe. Diferentemente do summary simples, ele não apenas resume o que já foi medido: ele aplica pesos e produz uma medida composta alinhada ao que mais importa no sistema. Se correctness vale 0,9, relevance 0,7 e conciseness 0,8, uma média ponderada com pesos 0,5, 0,3 e 0,2 pode gerar um score final como `0,83`, sintetizando prioridades de negócio e engenharia.

### Camadas de abstração na interpretação dos resultados
O fluxo completo pode ter três níveis: avaliação individual por exemplo, resumo agregado do dataset e score composto por fórmula. O primeiro nível responde ao caso específico; o segundo mostra o comportamento geral; o terceiro reorganiza esse comportamento segundo pesos estratégicos. Essa separação ajuda a interpretar experimentos de prompt sem confundir observação local com decisão global.

## Transcrição

**[00:01]** Bom, pessoal, agora que a gente entendeu de forma geral, né, objetivos e métricas e tipos de avaliação, a gente tem que ter alguém que vai executar essa avaliação pra gente, tá? Então, eu sei quem... Eu sei o quê, eu sei como, mas quem vai fazer isso? Quem é o meu runner? Normalmente você pode encontrar esse termo também, o runner. O runner é quem vai realizar a avaliação. Então pode ser o avaliador ou pode ser o evaluator. Então, é o camarada que vai executar. Então, a gente tem alguns tipos aí nesse nosso caso. Então, a primeira coisa aqui é um Code Evaluator. O que isso significa no final das contas? É um código, uma fórmula que você vai ter e...

**[00:49]** essa fórmula, esse código, ele vai avaliar a saída, baseado no que aconteceu, o código executado, e a gente tem ali a nossa resposta. Legal? Ou seja, normalmente nesse tipo de coisa, quando a gente está falando em Code Evaluator, normalmente a gente tem três pontos importantes. É isso que é importante você se ligar. eu tenho a entrada, ou seja, o que eu quero fazer, a minha avaliação, eu tenho a saída, ou seja, o resultado dessa avaliação, e eu tenho um campo que normalmente é opcional, que é a referência. Ou seja, na hora que eu for fazer alguma verificação, se ela tem referência, eu consigo fazer alguma comparação e ver se aquilo está dentro ou fora do que eu estou esperando, tá? E, normalmente, um Code Evaluator retorna para a gente um número, uma String, um True ou False. Então, basicamente, essa é a ideia. Vou dar um exemplo aqui. Uma pergunta. Qual o banco de dados mais utilizado no mundo? A referência que eu tenho, o meu Ground Truth, é o PostgreSQL, por exemplo.

**[01:53]** E a saída do camarada, do meu resultado, foi POSSIBLE. Então, eu tenho uma avaliação, nesse caso, que foi feita, nesse caso é um EXACT MATCH, ou seja, no final das contas, o dado bateu exatamente como era a minha referência, e eu tenho meu EXACT MATCH. Então, vamos imaginar que eu recebo um resultado parecido com isso. A minha key é EXACT MATCH e o score é 1, por exemplo. Normalmente, quando a gente está trabalhando com um exact match, o score é 0 ou o score é 1. Não tem no meio do caminho, tá? Mas você vai perceber que, ao longo do tempo, a gente vai aprender a fazer outras avaliações, porque a gente não precisa saber algo somente binário, 0 ou 1 também, tá? Então, esse foi um exemplo aí para vocês. Um outro exemplo importante aqui também é a parte do LLM como juiz. Ou seja, eu vou usar o LLM para julgar as minhas saídas, com base em uma rubrica, ou seja, com base numa referência que eu tenho, ou com base no que o modelo foi treinado, ou com alguma instrução específica. Então, com isso, eu vou conseguir fazer essa definição desses meus critérios, ou seja, com base na relevância eu quero que você verifique isso, o LLM. Com base no conciseness, eu quero que você verifique. Então, basicamente, o LLM as Judge, a gente cria um prompt para ele, e baseado nesse prompt, ele vai fazendo esse julgamento, e a gente pode escolher e falar com ele o que você quer que ele faça esse julgamento para a gente. Então, eu tenho um exemplo aqui. Então, como usar GoalRoutines em Goal?

**[03:33]** aí a saída fala sobre Threads em Java, ou seja, algo que não tem nada a ver. Então, vamos imaginar que eu fiz uma avaliação do tipo de relevância, para verificar minha relevância, e o resultado da relevância foi o score 0.2 e um comentário colocando resposta final no fala de gol, por exemplo. Ou seja, eu consegui ver o quão relevante tem ali na minha resposta. Eu vi que a minha relevância ali é baixa. Então, é basicamente isso que a gente consegue ter. Agora, somente para você lembrar, a gente tem aquele montão de métrica que a gente falou aí ao longo do tempo e que a gente vai ver nesses exemplos mais práticos, tá? E aqui nós temos um outro camarada que é chamado de pairwise evaluator, tá? Apesar de a gente ter avaliações do tipo pairwise, Eu tenho um avaliador de pairwise, então existe o tipo de métrica que foi utilizada como pairwise, mas eu tenho o pairwise evaluator, o cara que faz a evaluação, o evaluation, da minha pairwise, tá? Então, não confundam, tá? Porque uma coisa é um pairwise evaluator, outra coisa é o meu pairwise evaluation em relação a comparar as duas saídas. Ou seja, aqui são as métricas que eu vou receber. Aqui é qual o tipo de evaluator que vai rodar para eu receber aquelas métricas, tá? Então, vamos imaginar o seguinte, eu tenho duas respostas com o mesmo input.

**[05:05]** Ou seja, eu quero verificar quais critérios para eu escolher a minha melhor saída. Então, por exemplo, nesse caso eu vou colocar assim, como trabalhar com timeout em uma HTTP request in go? Aí a minha primeira resposta a retorna trabalho com text with timeout. E a segunda resposta saiu como time.sleep. Então, nesse caso aqui, eu estou querendo avaliar o que está correto. E o resultado vai ser o pairwise preference, o value vai ser A. Ou seja, porque a minha resposta foi A com meu context.withTimeout, que é a resposta correta. Galera, eu sei que é bastante coisa, eu sei que é bastante métrica, pode dar um nó na nossa cabeça, mas acredite que eu vou tentar trabalhar isso da forma mais prática para que você consiga entender o que eu estou querendo trazer aqui para vocês. Mas é importante a gente ter essa visão geral.

**[06:00]** E o outro tipo de cara que a gente tem aqui também é o Summary Evaluator, tá? Ou seja, ele agrega métricas, tá? Então ele gera score de múltiplos exemplos em métricas finais, tá? O que isso significa? Porque muitas vezes você faz a... avaliação, sei lá, com um dataset de 10 registros, por exemplo, certo? E cada uma dessas avaliações eu vou tendo um resultado diferente, ok? Quando eu estou falando de um summary, basicamente eu estou falando de um resumo. Então, ele pega a resposta de todos e compila para mim. para que eu consiga entender o que deu ali para mim. Então, é uma forma de eu conseguir ter a informação de forma resumida para que eu não precise ficar olhando informação por informação. Então, vamos lá. Um exemplo. Imagina que eu tenho um dataset com dez exemplos de pergunta e resposta. 87 foram corretas. A avaliação de pass rate. Então, eu sei. Precisão de 0,80. O recall de 0,84. O F1 de 0,82.

**[07:10]** Pessoal, relaxem em relação a o que é Precision, o que é Recall, o que é F1, porque eu vou mostrar pra vocês isso na prática também, tá? Nesses momentos eu estou apenas querendo dar uma visão geral de objetivo, os tipos de como eu avalio e quem avalia, beleza? Então, esse é um Summary Evaluator, tá? E a gente tem mais um outro cara aqui que a gente chama de Composite Evaluator. Esse cara aqui é levemente um pouco mais complexo porque é o seguinte, ao invés de ele fazer um resumo que nem o Summary faz, ele faz esse resumo também. Mas esse resumo ele faz baseado numa fórmula que você quer. Ou seja, imagina que eu quero fazer uma média ponderada de diversos dados, E, baseado nessa média ponderada, eu tenho a minha forma de fazer a avaliação. Então, eu posso criar a minha própria fórmula. Então, vou imaginar que eu tenho 0,9 de correctness, 0,7 de relevance, eu tenho de conciseness, eu tenho 0,8. Então, vou imaginar que a minha fórmula, eu dou pesos diferentes. Então, para correctness, eu coloco 0,5, para relevância, eu coloco 0,3, e para conciseness, eu coloco 0,2. Então, nesse caso ali, o que eu fiz?

**[08:23]** eu criei um tipo chamado, a qualidade weight, foi pesado, foi baseado nos pesos, e o score foi de 0,83. Então, basicamente, eu criei a minha própria fórmula baseada nas métricas que eu já tenho para fazer o meu resumo do que eu acho importante para mim. Então, o summary, no final das contas, ele traz o resultado do que ele já tem. a parte de composite, no final das contas, ela está fazendo o quê? Pegando o que a gente já tem e criando ainda mais uma camada de abstração em cima dessa, baseada em pesos, normalmente em fazer uma média ponderada do que você quer trabalhar. Beleza? Então, esses são os pontos principais que eu queria trazer, pessoal. Porque é bastante coisa, é overwhelming, realmente tem bastante informação. E é por isso que evaluation é algo extremamente difícil, tá? E perceba...

**[09:20]** que no nosso caso aqui, nós estamos muito focados, nos exemplos que eu vou trabalhar, em relação principalmente à prompt, tá? Mas você vai perceber que quando a gente está falando em evaluation, e muitas vezes a gente vai estar, sei lá, em momentos em arquitetura, a gente vai trabalhar em RAG, você vai perceber que a gente tem evaluation de RAG especificamente, evaluation de conversas multi-turn, ou seja, uma conversa que é longa, não é apenas um simples dataset, ou seja, eu tenho uma conversa que é mais extensa, onde tem um chat e um humano o tempo inteiro conversando e como que eu consigo fazer essas avaliações. Mas, no momento que a gente está aqui, nesse capítulo, o nosso foco principalmente está a olhar pelo prisma do prompt e também entender essas principais métricas ao longo dessa nossa jornada. Fechou? Então, vamos nessa!

---

← [Métricas e tipos de avaliação](../m08-prompt-evaluation/fc06-m08-a04-metricas-e-tipos-de-avaliacao.md) · [Datasets](../m08-prompt-evaluation/fc06-m08-a06-datasets.md) →
