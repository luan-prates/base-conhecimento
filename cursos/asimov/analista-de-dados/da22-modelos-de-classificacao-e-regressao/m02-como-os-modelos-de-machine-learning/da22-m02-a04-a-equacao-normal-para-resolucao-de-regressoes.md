---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 4
titulo: "A equação normal para resolução de regressões lineares"
duracao: "05:14"
status: transcrita
conteudo_id: 1355
video_id: "778e1445-0583-4961-a590-d5bc321605eb"
temas: []
---

# A equação normal para resolução de regressões lineares

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Regressão Linear 2](../m02-como-os-modelos-de-machine-learning/da22-m02-a03-regressao-linear-2.md) · [A equação normal na prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a05-a-equacao-normal-na-pratica.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Qual que é a intuição por trás da gente otimizar um modelo de regressão linear? De novo, vamos supor que a gente comece com esse mesmo conjunto de dados que eu comentei com vocês e vocês devem reparar que se vocês forem no computador de vocês criar uma série de valores X, por exemplo, e ficar criando valores θ0 e θ1 aleatório, vocês vão perceber que vão começar a criar várias curvas que são aleatórias, elas podem passar em pontos diferentes aqui, mas elas não são aquela curva que a gente consideraria a perfeita, que seria essa curva aqui, que passa exatamente bem no meio. Como que a gente faz para saber que, por exemplo, vou apagar aqui algumas curvas que eu fiz em excesso, como é que a gente faz para saber que a curva número 1, que é a curva azul aqui, ela é melhor que a curva número 2?

**[00:50]** Intuitivamente, a gente consegue ver que ela passa melhor no meio, mas matematicamente, o que acontece? Os pontos, eles estão mais próximos e a gente poderia medir uma distância desses pontos usando aquilo que eu já comentei com vocês no nosso primeiro módulo, que seria uma função de custo, ou seja, cada combinação de θ0 e θ1, a gente poderia enclapsular isso e medir qual que é o custo total que eu teria, ou seja, a curva gerada pelo conjunto θ0 e θ1, qual que seria o custo total dessa curva associado a esse conjunto de pontos. E aí, para calcular esse custo, eu posso fazer uso do nosso conhecido MSE, que é o Mean Square Root. E o Mean Square Root, eu coloquei aqui que ele é uma função de x, ou seja, lembrem, o x é o vetor contendo todos os pontos e o θ seria esse vetor aqui contendo cada um desses hiperparamentos que a gente tem.

**[01:49]** E essa função é bem simples, ela é uma média do quadrado das distâncias de todos os pontos, ou seja, eu pego esse ponto aqui e diferencio dessa curva, pego esse ponto aqui e diferencio dessa curva, como que a gente faz isso? Eu faço 1 sobre m vezes o somatório do meu θ e aqui, matematicamente, a gente tem que colocar que é um θ transposto, porque por convenção, as matrizes não encaixariam, mas é basicamente, tenho que multiplicar que o meu θ aplicar nessa equaçãozinha daqui, vezes o xi menos o yi ao quadrado. Se vocês pegarem essa equação aqui e plugarem o gráfico, vocês vão perceber que o valor da curva número 1, ele vai ser muito menor do que a curva número 2.

**[02:37]** Inclusive, existem muitas combinações de θ0 e θ1 e eu poderia vir aqui e criar um gráfico, por exemplo, se eu só olhasse do ponto de vista do θ1 e esse MSE, ou seja, qual que é o erro total causado por variações do θ1? Vocês vão perceber que a gente teria uma curva que se comporta assim, ou seja, existe um θ1 que a medida que eu for ajustando ele, ele vai passando cada vez mais próximo do ponto, até que ele se transforme nessa curva número 1 aqui. E o mesmo valeria aqui para um θ2. Então, intuitivamente, o que a gente quer fazer nesse problema em si? A gente quer encontrar uma combinação de θ0 e θ1 que minimize o nosso custo. É por isso que o nome é custo, porque é uma penalização que a gente está impondo para o algoritmo de Machine Learning quando ele começa a errar muito.

**[03:28]** E a gente quer encontrar uma forma matemática de levar esse cara o mínimo possível. Então, essa é a intuição da coisa, a gente tuna aqui os parâmetros, nesse caso θ0 e θ1, para poder minimizar a distância dessa nossa curva resultante desses pontos aqui. Neste problema de regressão linear em específico, existe o que a gente chama de uma solução analítica. Ou seja, eu consigo uma equação de certa forma simples, que é θ0 vezes o meu conjunto de valores transposto, vezes ele mesmo. Eu faço o inverso dessa matriz, multiplico por θ transposto, depois multiplico por y. Existe uma derivação que eu não vou conseguir fazer com vocês aqui agora, mas se eu colocar todos os valores dos meus dados aqui, eu vou encontrar num conjunto θ chapéu, que ele otimiza a minha função.

**[04:20]** Então, aqui eu peço que vocês acreditem em mim, porque essa derivação aqui é bem chata. E eu, para ser sincero, eu acho muito mais importante que vocês entendam o conceito da coisa, não se atenham muito a detalhe. Eu já acho que compreender em alguns aspectos, alguns conceitos de machine learning muito detalhe não é muito produtivo, porque na prática a gente acaba utilizando as implementações que já funcionam e estão bem seguras. Mas é importante que vocês saibam que uma vez que vocês sentirem necessidade de se aprofundar em algum ponto, vocês sabem aonde vocês devem aprofundar. Então, essa é a vantagem dessa abordagem que eu estou fazendo aqui na Zemove Academy, que é compreendam os conceitos primeiro, tudo em alto nível, para que depois no futuro, quando forem para a prática e precisarem aprofundar em alguma coisa, vão direto ao ponto.

**[05:07]** Então, vamos partir agora para essa implementação dessa equação no computador e eu quero mostrar que ela funciona. Vamos lá.

---

← [Regressão Linear 2](../m02-como-os-modelos-de-machine-learning/da22-m02-a03-regressao-linear-2.md) · [A equação normal na prática](../m02-como-os-modelos-de-machine-learning/da22-m02-a05-a-equacao-normal-na-pratica.md) →
