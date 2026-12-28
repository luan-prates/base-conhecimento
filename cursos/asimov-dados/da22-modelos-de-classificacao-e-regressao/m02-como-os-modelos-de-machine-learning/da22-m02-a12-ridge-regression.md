---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 12
titulo: "Ridge Regression"
duracao: "03:25"
status: transcrita
conteudo_id: 1348
video_id: "59e41e43-9726-4030-88f1-bba90751fbef"
temas: []
---

# Ridge Regression

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Balanço Viés-Variância](../m02-como-os-modelos-de-machine-learning/da22-m02-a11-balanco-vies-variancia.md) · [Ridge Regression na Prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a13-ridge-regression-na-pratica.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então, agora que vocês entenderam que modelos simples demais geram um problema de viés e modelos complexos demais nos geram um outro problema de excesso de variância, quero refletir com vocês sobre o que que faz que o modelo peque por excesso de variância. Então, lembrem que eu comentei com vocês que modelos muito simples, como por exemplo esse caso aqui, que é um modelo linear que geraria essa curva cinza aqui, ele tinha só dois parâmetros e geraria uma curva, e se a gente pegasse esse modelo linear e começasse a introduzir termos quadráticos aqui, a gente poderia começar a fazer com que o nosso modelo tivesse essas sinuosidades aqui, essas complexidades aqui, que às vezes são úteis para se adaptar melhor aos dados, mas na grande maioria das vezes pode gerar uma variância excessiva, isso aqui pode não ser condizente com a realidade.

**[00:50]** Então, pensando nisso, se desenvolveu uma técnica para a gente fazer com que o modelo consiga, de certa forma, ter uma complexidade, mas não permitindo que esses parâmetros aqui que estão associados a termos quadráticos, que elevem a complexidade nos nossos dados, cresçam muito. Então, o que que é a ideia? Na hora da gente treinar o nosso modelo, em vez de deixar ele muito solto para se adaptar perfeitamente aos dados e levar esses números aqui muito grande, porque quanto maiores forem esses números, mais complexo o nosso modelo fica, porque pensa, se o θ2 e o θ3 desse modelo de baixo aqui forem igual a zero, a gente cortaria esses termos aqui e sobraria só isso aqui, que é um modelo linear. Então, quanto maior forem esses valores aqui, mais complexo o nosso modelo fica.

**[01:37]** Então, uma forma da gente conseguir utilizar modelos complexos, mas que não tenham parâmetros θ2 e θ3 muito grandes, é a chamada regressão de ridge. Isso aqui faz parte de um conjunto de técnicas de Machine Learning que, como eu comentei anteriormente, essa parte de modelos de regressão linear, elas não são tão usadas na prática em modelos reais, eu pelo menos nunca utilizei, mas os conceitos que regem ela, que tem por trás dela, são muito úteis para a gente treinar outros modelos mais complexos. Isso aqui se chama regularização, é a gente penalizar o nosso modelo quando ele começa a ficar complexo demais. E esse conceito aqui, ele vai ser aplicado para regressões polinomiais, mas também vai ser aplicado em outros modelos mais práticos no futuro.

**[02:23]** Qual que é a ideia? Imagine que antes a gente tinha uma função de custo, que ela era simplesmente isso aqui, era a nossa média dos erros quadráticos. A ideia da regressão de ridge é a gente adicionar um termo, este termo aqui na direita, que ele vai colocar um fator a mais de penalização em função de quanto maior ficam os nossos parâmetros θ2, θ3 e assim por diante. Então, reparem, se isso aqui é uma função custo, e esse valor aqui começa a crescer descontroladamente, por exemplo, θ1, θ2 ao quadrado e assim por diante, reparem que minha função de custo lá também cresce. Então, a ideia desse termo aqui é um termo para penalizar o crescimento excessivo dos θ adiantes. Então, o que eu faço aqui?

**[03:09]** Eu faço um somatório dos valores de θ1, θ2, θ3, faço um meio e coloco um fator aqui de penalização, que é um alfa. Eu vou mostrar para vocês como que essa nova equação aqui se comporta e o impacto que ela tem na complexidade de nossos modelos no Python agora.

---

← [Balanço Viés-Variância](../m02-como-os-modelos-de-machine-learning/da22-m02-a11-balanco-vies-variancia.md) · [Ridge Regression na Prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a13-ridge-regression-na-pratica.md) →
