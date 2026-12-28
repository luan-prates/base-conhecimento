---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 13
titulo: "Ridge Regression na Prática"
duracao: "06:01"
status: transcrita
conteudo_id: 1347
video_id: "6e2ae27d-e983-4d0e-90af-d1ebdd60fe84"
temas: []
---

# Ridge Regression na Prática

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Ridge Regression](../m02-como-os-modelos-de-machine-learning/da22-m02-a12-ridge-regression.md) · [Regressão Logística](../m02-como-os-modelos-de-machine-learning/da22-m02-a14-regressao-logistica.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então, voltando aos nossos dados anteriores, eu quero mostrar o impacto que a gente colocando aquele terminho extra na função de custo, usando essa regressão nova, que é a regressão de ridge, faz com o nosso modelo. Então, eu alterei aqui de antes, antes a gente tinha um modelo de ordem 30, eu só vou deixar um modelo de ordem 10, para vocês verem uma certa oscilação que o modelo de ordem 10 tem. Aqui, na curva azul, a gente tem uma regressão linear, ou seja, a ordem 1. Aqui, a gente tem uma regressão quadrática, ou seja, a ordem 2, na curva laranja, e a ordem 10, que é essa curva verde, ela oscila um pouquinho. Ela tem essas oscilações, que aqui no conjunto de treinos parece não ser um problema tão grande, só que reparem, aqui a gente já tem uma curva para baixo. O que vai acontecer para valores que forem menores que 3? Muito provavelmente, a curva vai seguindo para baixo, e se eu pedisse para o modelo prever quanto ele acha que deveria ser o y, aqui da esquerda, quando o meu x for igual a menos 3.5, por exemplo.

**[00:55]** Muito provavelmente, se ele seguisse a tendência da curva verde, vai ser um valor bem baixo, aqui, menos 5, menos 6, quando, na verdade, a projeção correta deveria ser 4, e assim por diante, valeria que a curva deveria estar aqui, para valores em 3, e a curva verde iria para cá. Então, esse é o problema que modelos complexos demais e excesso de variância tem. Ele se adequa bem aos dados de treino, mas para qualquer dado de teste que eu passe para ele, ele erra muito. Então, a gente quer penalizar esses termos que começam a fazer com que o modelo fique complexo demais. Nesse caso, em específico, a gente sabia que esse conjunto de dados tinha um comportamento quadrático, então a curva laranja, ela é, por definição, a melhor curva possível, mas na prática a gente não sabe. Então, eu vou criar aqui um novo conjunto de dados, que ele simplesmente é uma relação aleatória entre variável X e a variável Y.

**[01:44]** Eu vou mostrar para vocês esses valores agora, o X e Y. Então, eu criei esses valores aqui, e eu vou mostrar o impacto que três regressões diferentes com parâmetro alfa, que penalizam o crescimento dos termos quadráticos do fim, tem ao longo do treinamento desses dados aqui, para tentar buscar a relação entre X e Y. Então, vamos começar aqui, criando uma figure relativamente grande, onde eu vou plotar esses mesmos valores, e eu vou fazer um for em três valores de alfa diferentes, 0, 1, e na menos 5, e 1. Então, aqui a gente não vai ter nenhuma penalização, aqui a gente vai ter uma pequena penalização, e aqui a gente vai ter uma grande penalização. Vocês vão ver o que acontece na minha função custo, quando eu introduzo três valores diferentes, como as curvas se comportam.

**[02:30]** Lembrem, para poder fazer essa alteração aqui, eu preciso alterar a minha variável X, para ela comportar todas as ordens que eu quero. Então, para isso, eu insiro aqui o polinômio features com grau 10, e eu vou tirar o meu bias, e agora eu vou ter uma variável transformada, onde o X vai ter X, e ao lado eu vou ter inserido X², X³, X⁴, por quê? Porque eu estou presumindo que o meu modelo tem ordem 10. Eu vou aplicar aqui um fit transform nesse meu X, usando esse polinômio features, e vou salvar uma variável XPOLI, e aqui eu inseri uma outra linha, que eu vou criar uma sequência de X, ele vai do menor valor do X até o maior valor do X, eu vou criar 300 pontos. Isso aqui vai ser útil só para a gente conseguir ver melhor a nossa curva, não é necessário essa linha, só para ficar um gráfico, para ficar melhor visualizável para vocês.

**[03:21]** E agora eu vou começar a treinar o meu modelo. Então, minha regressão de ridge, eu só vou ter que importar ele antes aqui, então, from scikit-learn.linearmodel import ridge, e eu vou instanciar o ridge aqui, vou passar o alfa como sendo esse valor de alfa aqui, e eu vou colocar que o método de resolução desse problema vai ser um método padrão aqui, não se estressem muito com isso, só para a gente poder ter uma resposta adequada. E eu vou pedir para esse meu novo modelo agora fitar o meu conjunto de dados, então, XPOLI e Y. E agora, depois de feita essa projeção, eu vou plotar o meu valor, Y, eu vou colocar isso aqui até fora, porque eu quero plotar apenas uma vez, eu vou transformar esse vetor aqui, então, XSECTRANSF vai ser igual a polyfeatures.fitTransform XSEC.

**[04:15]** E eu vou pedir para ele plotar este valor aqui com o meu modelo, fazendo a sua previsão no valor transformado, que é só assim que essa função funciona. E eu vou passar também um label, só para a gente ter uma marcaçãozinha de qual curva é qual, colocando o alfa aqui do lado. E para finalizar, eu vou dar um ax.legend para ele mostrar para mim todas as labels. Ao executar, a gente teve um errinho, aqui eu errei, é subplot, então, está lá. Olha a nossa curva, aqui está o nosso conjunto de dados e o mesmo modelo foi treinado, de ordem 10, só que cada um deles estava sujeito a uma penalização diferente. Então, quando a gente não tinha penalização aqui, valor 0, a minha curva oscilava bastante. Quando eu comecei a introduzir um custo, uma penalização, a minha curva oscilou menos, é a curva laranja aqui, reparem que a curva laranja é menos errática do que a curva azul.

**[05:11]** E a curva com maior penalização que a verde, ela é muito menos errática, ela é mais estável do que as outras curvas. Então, essa é a ideia de uma técnica de regularização, que é isso que a gente aprendeu aqui. Ela é útil não só para modelos de regressão polinomial, como para muitos outros modelos que a gente vai aprendendo daqui para frente. Então, guardem esse conceito, não se atenham tanto à técnica em si, mas mais ao conceito, porque ele vai ser muito importante, vai estar sempre com vocês, usando o Machine Learning para problemas reais. Espero que tenham entendido esse conceito até agora. Se ficou alguma dúvida aqui, ele é bem importante, conceito de viés, variância do modelo. Não aumentem a complexidade do modelo de forma desnecessária, mas também não deixem o modelo simples demais, para ele não conseguir pegar a essência dos dados. Um bom modelo é quando a gente consegue encontrar um ponto central, um equilíbrio entre essas duas coisas.

**[05:58]** Forte abraço e até a próxima aula.

---

← [Ridge Regression](../m02-como-os-modelos-de-machine-learning/da22-m02-a12-ridge-regression.md) · [Regressão Logística](../m02-como-os-modelos-de-machine-learning/da22-m02-a14-regressao-logistica.md) →
