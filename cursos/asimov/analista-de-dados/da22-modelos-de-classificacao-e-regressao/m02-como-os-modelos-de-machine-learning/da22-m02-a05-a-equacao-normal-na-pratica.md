---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 5
titulo: "A equação normal na prática"
duracao: "05:37"
status: transcrita
conteudo_id: 1354
video_id: "f701b4ed-bcbc-4aba-97db-cd590884301e"
temas: []
---

# A equação normal na prática

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [A equação normal para resolução de regressões lineares](../m02-como-os-modelos-de-machine-learning/da22-m02-a04-a-equacao-normal-para-resolucao-de-regressoes.md) · [Gradient Descent](../m02-como-os-modelos-de-machine-learning/da22-m02-a06-gradient-descent.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Então vamos lá, vamos voltar para o nosso conjunto de dados fake, aqui, foram os dados que eu criei, mas que eu criei uma relaçãozinha linear entre eles e tentar encontrar, para esses dados, qual seria a melhor curva que se encaixa aqui no meio, usando aquela equação que eu descrevi anteriormente. Só um detalhe, aquela equação se chama equação normal. Então o que eu vou fazer agora? Como o nosso modelo, eu expliquei para vocês que a minha concepção dele era θ0 mais um θ1 multiplicando x, eu preciso fazer uma pequena modificação nos meus dados aqui, para inserir um termo a mais, para esse termo poder encaixar no θ0. Esse encaixe, ele é função da construção que eu fiz do modelo, vocês vão ver que eu faço muito depois, à medida que eu for compreendendo melhor os outros modelos, para que o modelo consiga se encaixar no meu conjunto de dados.

**[00:51]** Então aqui, voltando para o código, eu tenho esse vetor de valores x aqui, e eu vou criar o que eu chamo de um xb, que para isso eu vou usar a função do NumPy c, que é uma espécie de concatenação, e eu vou concatenar um outro vetor aqui, do mesmo tamanho desse cara, de 100 por 1, com ele mesmo. Então se vocês verem o meu xb agora, ele é o nosso mesmo conjunto de dados, só que eu coloquei um vetorzinho 1 aqui, que é o vetor que, é como se esse vetor estivesse multiplicando o meu θ0. E agora o problema do meu algoritmo vai ser tentar encontrar o que ele deve achar para θ0 e para θ1, que ele vai multiplicar por isso aqui, e que se encaixe na melhor curva.

**[01:36]** Então se eu não tivesse esse valor aqui, seria impossível do meu modelo encaixar um θ0 ou um θ1, ele só teria capacidade de encontrar um θ1, porque é como se esse valor aqui tivesse 0, ele estivesse multiplicando θ0 por 0 e nada resultaria. Então aqui a gente permite que o nosso algoritmo encontre modelos relativamente mais complexos, e vocês perceberem, a gente até colocou aqui um termo 4 mais 3 vezes alguma coisa. Então como eu inventei esse conjunto de dados, eu gostaria que o meu modelo ele conseguisse encontrar por si só, só vendo os dados, este valor de 4 para θ0 e esse valor de 3 para θ1. Então eu vou começar aqui escrevendo θ e eu vou fazer todas aquelas operações que eu descrevi com vocês anteriormente.

**[02:22]** Então eu vou acessar o modo de álgebra linear do NumPy, vou calcular a matriz inversa de XB ponto transposto ponto multiplicação matricial vezes XB, isso eu vou multiplicar por XB transposto e tudo isso eu vou multiplicar por Y. Então se vocês virem o meu vetor θ, olha ali, ele chegou muito próximo da minha equação, ele encontrou 4 e 3.07. Então meu Y chapéu aqui vai ser um θ0 mais um X vezes o θ1. Então a gente tem aqui uma suposiçãozinha dele e eu poderia plotar agora os meus pontos com essa curva que eu gerei e está lá, encontrei a melhor curva simplesmente usando aquela equação analítica.

**[03:09]** Então isso é uma coisa importante de vocês já perceberem que nesse caso em específico existe uma equação que foi derivada com um certo procedimento matemático, até de certa forma bem avançado, nem domino muito o passo a passo para chegar nessa equação, mas eu diria assim que 95, 98% dos modelos de machine learning não vão ter uma equaçãozinha derivadinha para que a gente consiga encontrar os melhores parâmetros para ele. E aqui agora começa a entrar uma parte da matemática, que é quando a matemática se mistura com a computação, que eu gosto muito, que é chamada de cálculo numérico. São formas da matemática da gente conseguir resolver equações relativamente complexas ou problemas complexos, colocando um pouco de intuição humana e associando ela com a capacidade computacional em si.

**[03:54]** Então eu vou ao longo das próximas aulas descrever um pouco mais esses métodos e vocês vão ver que praticamente todo o universo do machine learning se baseia nisso, onde a gente unia a nossa intuição com a capacidade do computador. Então esse método aqui é muito bonito, chegou uma solução, só que ele tem um problema. Matematicamente, para a gente calcular o inverso de uma matriz, quando a gente começa a crescer muito a matriz, a quantidade de valores que a gente tem, ou mesmo a complexidade de parâmetros que a gente passa para ela, o passo a passo de calcular o inverso dela é muito complexo, é muito difícil de um computador fazer. Aqui a gente conseguiu porque o nosso conjunto de dados era muito pequeno, era 100 por 2. Mas imagine um problema de dígitos, aqueles que também eram bem simples. A gente pegou imagens super simples, já tem 700 e poucos parâmetros diferentes e a gente tinha 700 e pouco por 50 mil valores, por 50 mil dados.

**[04:45]** Então quando essa coisa começa a crescer, o cálculo do inverso da matriz tende a crescer ao cubo da quantidade de parâmetros que a gente tem. E isso se torna praticamente inviável, porque nesse conjunto de dados em específico aqui foi possível a gente calcular em um tempo aceitável, o day play no computador ele calculou. Só que se a gente colocar problemas muito complexos e a gente for fazer o cálculo de quanto tempo levaria para o computador calcular isso, tem vezes que ele chegaria a 3 mil anos, 5 mil anos, de tão difícil que é para ele fazer aquilo seguindo a solução analítica. E aí vem uma das primeiras grandes sacadas da inteligência artificial, que é como é que eu faço para dar um jeitinho brasileiro aqui? Como é que eu faço para dar uma gambiarra, eu diria, para conseguir chegar na mesma solução sem ter que rodar um programa que levaria 3 mil anos para ser calculado?

**[05:31]** Existe alguma forma intuitiva da gente fazer isso? É o que a gente vai ver na próxima aula.

---

← [A equação normal para resolução de regressões lineares](../m02-como-os-modelos-de-machine-learning/da22-m02-a04-a-equacao-normal-para-resolucao-de-regressoes.md) · [Gradient Descent](../m02-como-os-modelos-de-machine-learning/da22-m02-a06-gradient-descent.md) →
