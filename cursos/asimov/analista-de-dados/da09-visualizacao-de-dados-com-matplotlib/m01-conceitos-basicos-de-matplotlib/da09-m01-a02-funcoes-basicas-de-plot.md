---
tipo: aula
curso: "Analista de Dados"
disciplina: "Visualização de Dados com Matplotlib"
modulo: "Conceitos básicos de Matplotlib"
aula: 2
titulo: "Funções básicas de plot"
duracao: "07:39"
status: transcrita
conteudo_id: 1933
video_id: "8a5a80be-9f15-48fd-a3f7-603a90d44c4f"
temas: []
---

# Funções básicas de plot

[Analista de Dados](../../00-analista-de-dados.md) › [Visualização de Dados com Matplotlib](../da09-visualizacao-de-dados-com-matplotlib.md) › [Conceitos básicos de Matplotlib](da09-m01-conceitos-basicos-de-matplotlib.md)

← [Introdução ao Matplotlib](../m01-conceitos-basicos-de-matplotlib/da09-m01-a01-introducao-ao-matplotlib.md) · [Quiz – Conceitos básicos de Matplotlib](../m01-conceitos-basicos-de-matplotlib/da09-m01-a03-quiz-conceitos-basicos-de-matplotlib.md) →

Material: <https://drive.google.com/file/d/1hASf_PCkUbK4YHd_vmigGTgJT6JaNvlw/view?usp=sharing>

## Transcrição

**[00:00]** Então, a primeira coisa que eu quero fazer já no começo dessa primeira aula de matplotlib é já começar a usar a função mais simples que ele nos dá para visualizar qualquer coisa. Essa função mais básica não tem muita customização, mas ela é muito útil no dia a dia quando a gente quer visualizar alguma coisa de forma mais rápida. Então, para isso, eu fiz um import aqui do numpy e utilizei a função linspace para que a gente crie alguns valores para que a gente possa trabalhar em cima deles. Então, eu vou executar essa célula aqui e vou mostrar para vocês o resultado dessa operação. Caso vocês não conheçam, o linspace vai criar uma série contendo 11 valores igualmente distribuídos no intervalo 0 e 5. E aí, com o linspace na mão, eu vou dizer que o y vai ser igual ao meu x². Eu criei uma função aqui quadrática bem simples e eu quero mostrar para vocês como é que a gente usa o matplotlib para visualizar como é que essa função se comporta.

**[00:54]** Então, a primeira coisa que a gente vai fazer, que é a mais importante, é importar o matplotlib. O comando padrão de importação é import matplotlib.pyplot e por convenção, isso aqui não é necessário, mas é muito utilizado ao longo de todas as pessoas que programam, em fóruns, vocês vão ver essa prática ser muito comum, é a gente utilizar como um PLT. Então, simplesmente para simplificar esse nosso import, para que eu não tenha que colocar esse trecho de código inteiro, eu vou usar o s do Python para que a gente simplifique essa importação e possa acessar esse mesmo módulo simplesmente através dessa variável. Tendo isso em mãos, eu já posso fazer os nossos plots. Então, o plot mais simples que o matplotlib nos dá, a gente pegaria direto o PLT e usaria o plot. No plot, eu vou passar qual o x e qual o y e vou executar.

**[01:45]** Então está aí, já temos o nosso gráfico. Uma dica que eu queria dar para vocês é, eventualmente, quando a gente está usando no Jupyter, é importante que a gente utilize esse comando aqui, matplotlib inline. Aqui eu errei. matplotlib inline. Em alguns casos, isso aqui é necessário para que o matplotlib consiga fazer esses plots por padrão, da mesma forma como saiu aqui. Em alguns casos, ele tenta plotar isso fora do Jupyter, se vocês estão executando no Jupyter e não no Colab. Mas no caso do Colab, como é o meu caso aqui, isso não foi necessário, ele já conseguiu entender o plot. Feito o nosso plot, é importante que a gente entenda o que a gente tem aqui. O que a função plt.plot fez para a gente. Agora não é visível, mas existem dois elementos existentes aqui dentro.

**[02:31]** O primeiro elemento é um elemento invisível aqui. É como se fosse uma caixa imaginária que está em volta desse nosso plot aqui e que vai conter todos os gráficos que a gente colocar ali dentro. Nesse caso, a gente tem uma caixa imaginária contendo um gráfico. No matplotlib, os gráficos levam o nome de eixo. E essa caixa imaginária leva o nome de figure. Esse conceito vai ser importante logo mais adiante quando a gente conseguir customizar as coisas. Mas nesse caso, a função plt.plot criou uma figure, criou um eixo, colocou o eixo dentro da figure, colocou os nossos dados no eixo, ou seja, os dados pertencem ao eixo, não à figure. A figure é um elemento superior e visualizou isso para a gente.

**[03:16]** A gente tem outras opções de customização com o plt.plot. Eu poderia simplesmente colocar aqui eixos e descrever o que é o eixo x, o que é o eixo y, ou colocar um título para isso, até mesmo mudar as cores do nosso gráfico. Para mudar a cor, eu poderia passar um parâmetro extra aqui, que seria o terceiro parâmetro color do plt.plot, executar, e a gente tem uma cor vermelha aqui. Eu posso acessar e mudar o eixo x e o eixo y utilizando plt.xlabel. Vamos colocar aqui eixo x, vou copiar essa linha e vou trocar ylabel aqui e y aqui. Então está aí, agora a gente tem eixo x e eixo y embaixo. Eu também poderia ter a opção de colocar plt.title.

**[04:02]** Eu vou colocar um título para esse nosso gráfico, que nesse caso é um incrível nome título. Então está feito, temos o eixo x, eixo y e agora título. Então está feito, a gente conseguiu criar nosso primeiro plot. Eu poderia colocar outros dados aqui, se me interessaram, mas essa função aqui é muito útil, porque às vezes a gente só quer visualizar o dado que a gente tem, entender se tem algum problema, a gente não quer mostrar um gráfico mais complexo ou fazer super análises. Então essa é uma função super simples. Como eu disse, é uma função bem pouco customizável, a gente não tem muitas opções de editar muitos desses gráficos, mas o Matplotlib faz tudo isso para a gente. A gente tem uma outra função básica do Matplotlib, que é a função subplot. plt.subplot. Reparem, aqui é subplot.

**[04:48]** Vai ter uma função no futuro que é subplots, com s no final, que ela é muito mais importante. Eu uso muito mais o subplots do que o subplot, mas o subplot também é possível para que a gente crie dois eixos dentro de uma mesma figure. Então como eu comentei com vocês anteriormente, a gente tinha uma caixa imaginária aqui que contém um eixo. O subplot permita que a gente, dentro dessa caixa, crie vários eixos diferentes e coloque vários tipos de gráficos diferentes. Então para isso, eu vou utilizar o plt.subplot. Eu vou passar aqui os parâmetros 1, 2 e 1. E o que esse parâmetro 1, 2 e 1 quer dizer? Se eu entrar no parênteses e der um shift, tab, ele vai abrir para mim e vai descrever que o subplots, ele indica, primeiro parâmetro, qual é a quantidade de linhas que a gente quer.

**[05:35]** Segundo, qual é a quantidade de colunas. E o terceiro é qual o índex do eixo que eu quero editar nesse momento. Então quando eu criar, nesse caso, a gente vai criar uma figure que vai ter uma linha, por conta desse primeiro parâmetro, duas colunas, ou seja, vão ter dois eixos distribuídos horizontalmente. E eu estou dizendo, com esse terceiro parâmetro, que eu quero editar o primeiro elemento, que eu quero colocar valores nesse primeiro elemento por conta do índice dele 1. E essa contagem inicia em 1, 2, 3 e assim por diante. Então o que eu vou fazer agora com esse primeiro eixo? Eu vou dizer plt.plot, vou acessar da mesma forma como anteriormente. Inclusive, eu vou até copiar o nosso plot aqui em cima. Eu vou fazer uma pequena alteração. Existem algumas cores diferentes que a gente pode acessar.

**[06:23]** Na dúvida para ter um padrão inteiro de todas as cores que são possíveis, acessem a documentação na parte colors do matplotlib, que vocês vão conseguir visualizar todos os códigos que a gente tem. Nesse caso aqui, eu estou passando o código que diz para ele que eu quero a cor vermelha tracejada. E eu vou vir aqui embaixo e eu vou executar o plt.subplot novamente. Vou passar dois eixos. Eu quero acessar agora, vou dizer a mesma coisa. E eu quero acessar o índice 2. E eu vou copiar essa célula de cima e eu vou fazer uma inversão. Só para a gente ter um gráfico diferente, vou passar y e x. E eu vou passar o key green com asterisco e traço. E vou executar. Reparem que agora a gente criou aquilo que eu comentei. Eu criei um gráfico vermelho tracejado e a gente estava editando o índice 1. E aqui a gente tem um gráfico em verde com asterisco e traço para representar esse eixo número 2.

**[07:13]** Então, essas funções são duas funções bem básicas que o matplotlib nos dá para que a gente crie gráficos simples. Não são gráficos complexos. A gente não tem muita opção de customização aqui. Mas são úteis para quando a gente quer simplesmente visualizar a cara do dado que a gente tem sem ter que digitar muito trecho de código. Na próxima aula, a gente vai começar a entrar em aspectos um pouco mais complexos do matplotlib. Espero que tenha ficado claro até aqui. Um grande abraço.

---

← [Introdução ao Matplotlib](../m01-conceitos-basicos-de-matplotlib/da09-m01-a01-introducao-ao-matplotlib.md) · [Quiz – Conceitos básicos de Matplotlib](../m01-conceitos-basicos-de-matplotlib/da09-m01-a03-quiz-conceitos-basicos-de-matplotlib.md) →
