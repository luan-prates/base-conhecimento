---
tipo: aula
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 11
titulo: "Ensemble Learning na prática"
duracao: "08:39"
status: transcrita
conteudo_id: 1801
video_id: "a370ecfb-2c52-44f1-b3ca-1c6b1c772ff2"
temas: []
---

# Ensemble Learning na prática

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Ensemble Learning](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a10-ensemble-learning.md) · [Bagging](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a12-bagging.md) →

Material: <https://drive.google.com/file/d/15fT5_1-4NzhHWbjGRiL7sx2yyPvn0MYY/view?usp=sharing>

## Transcrição

**[00:00]** Eu vou mostrar para vocês como é que a gente pode usar essa técnica usando as bibliotecas do Scikit Learn para construir modelos mais complexos baseados no que a gente chama de Weak Learners, que são pequenos modelos mais fracos. Aqui eu vou utilizar um conjunto de dados novo, que é o Load Breast Cancer, que é o câncer de pulmão. São conjuntos de dados que têm diversas informações físicas sobre tumores, diversos tumores e a gente usa esse conjunto de dados para prever se, baseado naquelas informações dos tumores, a gente consegue prever se ele é maligno ou benigno. Então, nesse conjunto de dados eu pegaria aqui o meu data. A gente tem, bom, muitos dados. É um conjunto de dados com 569 tumores diferentes, com 30 parâmetros. Se eu vim aqui usar a mesma chave que eu usei anteriormente, procurar o Kiss, eu vou ver aqui o Feature Names.

**[00:49]** Então, eu poderia pegar aqui o Breast Cancer. Vamos passar o Feature Names. Então, tem todas as descrições de cada uma dessas informações. Tem várias informações técnicas que eu, sinceramente, nem saberia dizer para vocês. Então, acho que é a média do raio do tumor. Tem alguma informação de textura, perímetro, área, alguma informação de rugosidade, eu acho, compactness, concavidade. Enfim, tem uma série de especificações dele. Pior, perímetro, compactness também. Então, são informações mais para a área médica. Talvez você for médico ou conheça alguma coisa do tipo, essas informações vão fazer sentido para você. Mas o mais legal do Machine Learning é que não necessariamente a gente precisa conhecer esses dados para conseguir criar modelos que saibam dizer se o tumor é maligno ou benigno.

**[01:38]** Então, nesse nosso conjunto de dados, é um conjunto de dados real, a gente tem todas essas informações aqui de todos os tumores. Vamos pegar aqui um tumor, por exemplo. Vou pegar o valor zero. Eu tenho vários números que correspondem a cada uma dessas informações aqui e eu também tenho o target para saber o que ele foi. Então, nesse caso, a gente tem vários zeros e uns aqui e eu poderia ver o que é os nomes. Eu acho que é verdadeiro ou falso, vamos ver. Target name, isso aqui é breast cancer. Eu tenho maligno e benigno. Então, zero é para maligno, um para benigno. Então, vamos lá. Vamos começar trabalhando com esse conjunto de dados. Eu vou fazer o que eu sempre faço aqui nesse caso, que é determinar a variável X.

**[02:24]** Nesse caso, eu vou começar pegando dois parâmetros só, para ficar mais fácil da gente avaliar. Eu vou pegar o 0, 1, 2, 3, min área e o min smoothness. E vamos pegar o nosso Y aqui, como sempre. Então, ele vai ser o target. Dentro do scikit-learn, eu vou importar scikit-learn.modelSelection, import trainTestSplit, que é a função que já faz o corte para a gente do X e do Y. E eu vou botar aquele mesmo código de sempre, que é o XTrain, XTest, YTrain, YTest, igual ao trainTestSplit, passar o X e o Y, e eu vou quebrar em dados de 30%. Então, já tenho aqui os nossos dados organizados, no mesmo formato que a gente sempre utiliza, e o Y na mão.

**[03:15]** Agora, eu vou começar a construir três modelos que aprendam com esse conjunto de dados e um outro modelo que vai ser a junção desses três modelos juntos e a decisão desse modelo final, que é o modelo mais inteligente, vai ser dada pela opinião da maioria desses três pequenos valores. E vamos medir como é que está a performance desse modelo comparado com esses outros três. Então, dentro do scikit-learn, eu vou copiar aqui, porque eu vou importar várias vezes, eu vou começar importando o decisionTreeClassifier, depois eu vou importar dentro do ensemble o que a gente chama de o votingClassifier, que seria um classificador que vai ser a junção de múltiplos modelos. Essa vai ser a classe nova que eu estou apresentando para vocês, que usa o conceito de ensemble learning.

**[04:02]** Vou importar também a nossa já conhecida regressão logística, dentro de LinearModelImportLogisticRegression, e eu vou importar um modelinho novo, que é a chamada SVM, e eu vou importar o SVC. Eu não entrei muito em detalhes disso, é um modelo que outros cursos na internet falam muito sobre support vector machines, eu particularmente não sou muito fã, nunca utilizei muito, eu acho que tem outros modelos mais simples que conseguem ter resultados muito melhores, com muito menos complexidade do que esse modelo aqui em si, mas eu vou usar para você só por fins de mostrar como se comportam todos esses modelos aqui juntos, e a lógica de treinar um support vector machine é muito semelhante a que tem todos os outros modelos.

**[04:48]** Então, eu vou começar instanciando cada um deles, eu vou chamar aqui a minha tri CLF de classifier, como sendo DecisionTreeClassifier, vou vir aqui e o meu logistic regression como LRCLF, a minha support vector machine vai ser SVMCLF, vai ser SVC, e por fim, eu vou criar o meu voting CLF, como sendo o VotingClassifier, e aqui eu preciso passar dados para ele, para ele entender como é feito esse processo de votação interna. Então, eu vou usar o atributo estimator dele, e ele pede uma lista de tuplas contendo o nome e a instância do classificador que ele vai utilizar.

**[05:38]** Então, aqui eu vou passar uma string LR, eu vou passar esse logistic regression classifier para ele, vou copiar outras três vezes, eu vou passar aqui tree, como sendo a nossa árvore, e aqui SVM, como sendo o nosso support vector machine. E a última coisa, eu vou dizer que o processo de votação é RAR, significa que é a maioria dos votos. E por fim, eu vou pegar o nosso voting estimator e vou pedir para ele treinar nos dados de treino. Aqui faltou um S, é estimators, e aqui eu acabei errando, coloquei SVC aqui, é a instância da classe que eu quero.

**[06:32]** E por fim, ele treinou. E o que eu vou fazer agora? Esse é o modelo treinado, esse é o passo a passo, ele só precisa desse passo a mais para a gente colocar quantos estimadores a gente quiser. Vocês podem ficar à vontade que, à medida que forem aprendendo outros modelos diferentes, ou mesmo criando os modelos de vocês na mão, vocês podem criar modelos novos de votação, como esse, usando esse princípio do Ensemble, para criar modelos dessa forma. A única coisa que a gente precisa fazer é passar esses estimators aqui com todos os modelos que seriam estimados. E aqui no fim, eu vou só colocar um códigozinho bem simples, que vai treinar um a um esses modelos e comparar com a performance desse nosso novo modelo. Então, para isso, eu vim aqui, usei scikit-learn.metrics import accuracy score, para a gente medir a acuracia desses modelos.

**[07:25]** E aqui só faltou o LR. Então, vou fazer o seguinte, para cada classifier dentro desse intervalo aqui, LR underline CLF, que seria essa primeira classe, depois o modelo de árvore, depois o modelo de support vector machine, e por último o nosso classificador, eu vou treinar esses valores, pegar o valor predito, e eu vou printar a accuracy score de cada um desses valores contra os dados de treino e os valores preditos. Então, reparem aqui, que nesse caso específico, treinando três desses modelos, a gente teve uma precisão de 88% no modelo de classificação por votação, o SVC teve uma participação muito semelhante, teve uma performance muito semelhante, e os outros dois modelos ficaram abaixo.

**[08:10]** Nem sempre isso é o que acontece na prática. Vocês vão perceber que em alguns modelos, como vai ser o caso do modelo que a gente vai aprender daqui a pouquinho, esse princípio aqui, ele melhora a performance do nosso modelo. Aqui, o nosso modelo total, ele ficou igual ao nosso melhor modelo. Isso aqui é um comportamento que acaba acontecendo, eventualmente, mas espero que fique claro para vocês a essência e a ideia por trás de agrupar modelos dentro de um único modelo.

---

← [Ensemble Learning](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a10-ensemble-learning.md) · [Bagging](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a12-bagging.md) →
