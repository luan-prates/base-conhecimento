---
tipo: aula
curso: "Analista de Dados"
disciplina: "Visualização de Dados com Matplotlib"
modulo: "Criando gráficos com Matplotlib"
aula: 1
titulo: "Orientação a objetos no Matplotlib"
duracao: "05:55"
status: transcrita
conteudo_id: 1929
video_id: "68222cde-25b0-4efb-b8f8-cb9083dbfccc"
temas: []
---

# Orientação a objetos no Matplotlib

[Analista de Dados](../../00-analista-de-dados.md) › [Visualização de Dados com Matplotlib](../da09-visualizacao-de-dados-com-matplotlib.md) › [Criando gráficos com Matplotlib](da09-m02-criando-graficos-com-matplotlib.md)

← [Quiz – Conceitos básicos de Matplotlib](../m01-conceitos-basicos-de-matplotlib/da09-m01-a03-quiz-conceitos-basicos-de-matplotlib.md) · [Subplots](../m02-criando-graficos-com-matplotlib/da09-m02-a02-subplots.md) →

Material: <https://drive.google.com/file/d/1hASf_PCkUbK4YHd_vmigGTgJT6JaNvlw/view?usp=sharing>

## Transcrição

**[00:00]** Nessa aula, a gente vai começar a entrar no aspecto de criação de objetos, instanciando objetos que já existem no matplotlib, para que a gente consiga criar, ter acesso a todos os parâmetros e possibilidades de edição nos nossos gráficos. Então, para isso, eu vou começar instanciando aquele objeto que eu comentei na última aula, que é a nossa figure, que é a nossa caixa imaginária, que vai conter todos os eixos que, por sua vez, vão conter os dados. Então, a nossa figure, a gente pode instanciar utilizando o método plt.figure. Eu vou rodar aqui, reparem que ele não disse nada, não tem nenhum gráfico plotado, porém, a figure já existe. E aqui dentro, agora, eu vou adicionar um eixo. E, para isso, eu vou dizer que o nosso eixo, que eu vou chamar de axis, vai ser igual a fig, e eu vou usar o método addAxis.

**[00:50]** Então, esse método addAxis, existem muitas possibilidades de a gente adicionar eixos aqui dentro. Eu vou utilizar a forma mais simples, onde a gente passa como parâmetro uma lista, e essa lista tem que ter quatro valores. Quatro valores que, obrigatoriamente, têm que estar de 0 a 1, que indicam percentualmente. Imagine a nossa figure como sendo uma caixa vazia. O primeiro valor, ele vai dizer qual o percentual na parte da esquerda, onde o nosso gráfico vai começar a se posicionar. O segundo valor, ele vai dizer a parte inferior. O terceiro, ele diz a largura. E o quarto, ele diz a altura. E eu vou colocar os valores aqui, e já vai ficar um pouco mais claro. Então, o que esses valores querem dizer?

**[01:36]** 0.1 quer dizer que o meu eixo vai começar a se posicionar em 10% a partir da esquerda. O 0.1 aqui, o próximo, diz que meu gráfico vai começar a se posicionar 0.1 da parte de baixo. Então, a gente teria um gráfico que, se a figure tivesse esse tamanho, o nosso gráfico estaria deslocado 10% para a esquerda e 10% para cima. E esse gráfico preencheria 80% do tamanho da figure e 80% de altura e de largura da figure. Então, essa é a ideia desse conceito. É um pouco confuso, mas no próximo exemplo que eu for dar, vai ficar um pouco mais claro. E, para finalizar, agora eu vou começar a adicionar os mesmos dados que a gente já viu anteriormente. Então, eu vou utilizar aqui o axis.plot. Reparem que agora eu estou usando o plot do objeto axis, eu não estou utilizando o plt, porque eu estou fazendo tudo na mão.

**[02:25]** Eu não estou mais utilizando o plt.plot, porque o plt.plot criaria tudo o que a gente fez aqui. Você não precisaria escrever nada disso. Vou passar aqui x e y, uma cor blue, e vou executar. Então, reparem, uma coisa curiosa é que eu falei tudo isso, de que seria 0.1, 0.1, 0.8, 0.8, nada mudou. Nosso gráfico ficou com a mesma cara. Por que isso acontece? Porque só tem um gráfico. Então, o matplotlib, a nossa figra, como ela é invisível mesmo, ele plotou ela de um jeito qualquer, sem se importar com essas especificações que eu passei, e assim foi. Então, por que eu fiz tudo isso? Porque, quando eu for colocar um outro gráfico aqui dentro, vocês vão reparar agora que isso aqui vai funcionar perfeitamente. Antes de mostrar esse exemplo, eu queria só mostrar como é que a gente faz para preencher agora aqui label x, label y e título.

**[03:13]** Então, da mesma forma como a gente fez anteriormente, aqui a gente vai usar a função set x label. Vamos passar label x. E aqui, set y label. Vou passar aqui o y. E, por último, set title. E vou passar... um título. E eu vou executar. Então, está feito. Conseguimos aqui o mesmo gráfico, praticamente, do que a gente construiu na última aula, utilizando elementos do matplotlib de forma orientada a objetos, mas isso aqui nos dá um poder muito maior, porque, usando esse conceito aqui, a gente consegue editar esses elementos, se chamar a mais coisa e começar a criar muitos outros objetos que dão o poder que o matplotlib realmente nos permite.

**[04:00]** Próximo exemplo agora, eu vou criar uma nova cela, vou copiar tudo que a gente já fez aqui. E a única diferença é que agora eu vou criar um outro eixo que eu vou chamar de axis2. E, nesse caso aqui, eu vou alterar os valores. Então, eu vou botar agora 0,5. Eu vou reduzir aqui. Ele vai ter 40% de altura e 30% de... Desculpa, 40% de largura e 30% de altura. E aí, eu vou plotar os mesmos dados. A única diferença é que eu vou inverter aqui, y e x, e vou colocar a cor-head. Então, pausa, em caso eu tenha feito muito rápido. Mas, a princípio, a gente vai ter agora os dois gráficos, mas esse conceito que eu passei aqui de posicionar os dados, eles vão nos dar um pouco mais de...

**[04:46]** Vão ficar um pouco mais claros. E a única diferença, eu vou colocar aqui x2, y2 e título2. E vou executar. Então, reparem que agora isso aqui fez sentido. Esse cara daqui, a gente não manteve aquelas posições, porque o matplotlib, ele pega a figure, encaixa o maior gráfico como sendo o tamanho real da figure, caso isso seja necessário, e dentro desse gráfico, ele posiciona o outro. Então, reparem aqui, daquele percentual que eu falei de 20% para a esquerda, é o que o nosso gráfico tem. Ele inicia a partir de 20% do que seria o tamanho total em relação a esse primeiro gráfico aqui. A gente tem 50% da parte inferior, e como vocês tinham reparado, esse nosso gráfico aqui é mais largo do que alto, porque a largura dele representa 40% e a altura representa 30%.

**[05:33]** Então, isso aqui é uma forma que a gente tem de colocar e manipular gráficos dentro de outros, utilizando notação por orientação objetos do matplotlib. Isso aqui nos dá muito mais controle para o tipo de gráfico que a gente quer fazer. A partir daqui, a gente pode começar a editar muitas coisas e fazer muitas operações. Mas reparem que é uma forma interessante de a gente começar a manipular esses dados.

---

← [Quiz – Conceitos básicos de Matplotlib](../m01-conceitos-basicos-de-matplotlib/da09-m01-a03-quiz-conceitos-basicos-de-matplotlib.md) · [Subplots](../m02-criando-graficos-com-matplotlib/da09-m02-a02-subplots.md) →
