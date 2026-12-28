---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 3
titulo: "Regressão Linear 2"
duracao: "05:28"
status: transcrita
conteudo_id: 1356
video_id: "cbefe9b3-f48e-4c9e-ba3d-b7fc978df31c"
temas: []
---

# Regressão Linear 2

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Regressão Linear 1](../m02-como-os-modelos-de-machine-learning/da22-m02-a02-regressao-linear-1.md) · [A equação normal para resolução de regressões lineares](../m02-como-os-modelos-de-machine-learning/da22-m02-a04-a-equacao-normal-para-resolucao-de-regressoes.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então, vamos lá. Vamos falar um pouquinho de matemática agora e um pouquinho do conceito teórico por trás de tudo isso. Então, antes de começar a falar de regressão linear, eu queria só recapitular com vocês um conceito do que é um modelo de Machine Learning. Vou colocar como ML aqui. Então, agora que vocês entenderam o conceito de matrizes e vetores, a gente sempre vai abordar um problema de Machine Learning como a gente criando uma máquina onde a gente passe um conjunto, um vetor aqui, que vão conter várias features, ou seja, são números, ou textos, ou informação que a gente acredite que aqui dentro há informação o suficiente para que um modelo inteligente consiga entender a relação entre esses dados. No caso, vai ser uma caixinha aqui no meio.

**[00:47]** Esse aqui vai ser o nosso cérebro inteligente. A inteligência vai estar aqui e ele vai conseguir associar esses valores aqui a uma variável de resposta que é o que a gente quer prever. Então, a gente já fez dois problemas aqui, o primeiro deles. Eu já fiz a regressão do problema de preços de apartamentos e eu já fiz um algoritmo que conseguia classificar dígitos escritos à mão. No problema de regressão de apartamentos, as nossas features aqui no canto, elas eram todas informações sobre os apartamentos. Então, eu tinha aqui tamanho, quantidade de quartos, quantidade de switches e assim por diante. E eu criei um modelo de várias formas diferentes que a gente não entrou no detalhe disso e ele me dizia qual era o preço que ele achava que aquele apartamento deveria ser alugado.

**[01:35]** No nosso modelo de classificação de dígitos, a gente usou um outro conjunto completamente diferente de modelos que não tem nenhuma relação com o que a gente usou anteriormente. E esses modelos aqui eram alimentados com valores que eram os pixels das imagens e aqui a gente tinha 700 features diferentes, se vocês lembrarem, e a gente classificava que imagem que ele achava que era. Então, você consegue notar a semelhança da estrutura. E uma coisa importante desse módulo como um todo é que a gente vai estar trabalhando para descobrir um vetor que é muito comumente chamado de um vetor θ, ou seja, esse vetor aqui vai conter também números, vamos chamar aqui de θ1, θ2 e assim por diante, a gente pode ter θk, ou seja, k sendo um número arbitrário de quantos parâmetros a gente quer testreinar.

**[02:24]** Features a gente pode ter n por 1, que seriam quantas features a gente acha que é importante para o modelo. E a função do θ aqui, dependendo do modelo, é conseguir encontrar uma relação entre esses dados e o valor de y. Então, toda a essência desse módulo é a gente entender os modelos em si e entender como a gente faz para cada modelo a gente treinar o nosso θ, encontrar um conjunto de θ adequados para que ele consiga levar esses inputs daqui para cá. Então, esse modelo aqui é muito importante que vocês compreendam, eu já falei ele várias vezes e eu vou ficar falando, porque fixar e entender bem isso aqui é essencial para que vocês consigam entender inteligência artificial e machine learning como um todo. Então, vamos agora entrar no nosso primeiro modelo, que é o modelo de regressão linear.

**[03:14]** Então, vamos supor que a gente tenha ido no mercado lá e tenha coletado uma série de informações de casas diferentes ou apartamentos diferentes. E eu vou colocando num gráfico, eu meço aqui o tamanho dele em metragem e encontro o preço. Meço aqui a outra metragem e encontro o preço. Se eu começar a colocar todos esses valores num eixo cartesiano, a gente poderia ter um gráfico semelhante a esse. Qual que é a ideia do nosso modelo de machine learning? É tentar encontrar uma equação que descreva para a gente qual que é a relação entre essas duas variáveis. A regressão linear é um modelo bem simples. Ele é um modelo que pressupõe que essa variável tem uma relação direta com essa outra variável, o que na vida real nem todos os problemas são assim. E ele é composto, na sua forma mais básica, que é o que eu vou apresentar para vocês agora, de dois parâmetros, ou seja, o nosso θ aqui em cima, ele seria um vetor de tamanho 2, bem simples.

**[04:10]** Como é que é isso? O meu y seria igual a um θ0 mais um θ1 vezes x. Ou seja, o nosso modelinho, quando a gente encontrar o melhor valor de θ0 e de θ1, quando a gente colocar essa equação aqui num gráfico, ele vai me dar uma relação que eu consigo ter dado o valor de θ aqui, uma boa previsão de quanto é o valor do imóvel. Então, o que acontece? Todos os pontinhos azul claro aqui, eles são os dados que eu utilizei para calibrar essa curva, depois eu posso utilizar essa equação aqui para poder encontrar valores de apartamentos que eu nunca vi só utilizando o tamanho dele. Então, aqui nesse caso, o nosso conjunto de θ, que a gente quer treinar, seria um vetor contendo θ0 e θ1.

**[04:58]** Só para vocês lembrarem também a nomenclatura da coisa, esse y aqui, ele leva o nome de y chapéu, porque ele vai ser uma estimativa do nosso modelo, e o θ, o vetor contendo todos os valores de θ, eles são hiperparâmetros que deveriam ser otimizados pelo modelo. Então, essa aqui é a primeira estrutura básica do primeiro modelo que eu vou treinar para vocês, e nas próximas aulas eu vou mostrar como é que a gente faz para treinar e encontrar esses valores da melhor forma possível.

---

← [Regressão Linear 1](../m02-como-os-modelos-de-machine-learning/da22-m02-a02-regressao-linear-1.md) · [A equação normal para resolução de regressões lineares](../m02-como-os-modelos-de-machine-learning/da22-m02-a04-a-equacao-normal-para-resolucao-de-regressoes.md) →
