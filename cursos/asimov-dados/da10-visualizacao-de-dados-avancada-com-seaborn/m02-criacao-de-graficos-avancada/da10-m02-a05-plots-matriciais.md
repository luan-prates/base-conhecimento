---
tipo: aula
curso: "Analista de Dados"
disciplina: "Visualização de Dados Avançada com Seaborn"
modulo: "Criação de gráficos avançada"
aula: 5
titulo: "Plots Matriciais"
duracao: "08:38"
status: transcrita
conteudo_id: 1953
video_id: "d425e54a-8008-449d-a015-c17150b8680b"
temas: []
---

# Plots Matriciais

[Analista de Dados](../../00-analista-de-dados.md) › [Visualização de Dados Avançada com Seaborn](../da10-visualizacao-de-dados-avancada-com-seaborn.md) › [Criação de gráficos avançada](da10-m02-criacao-de-graficos-avancada.md)

← [Quiz – Criação de gráficos avançada](../m02-criacao-de-graficos-avancada/da10-m02-a04-quiz-criacao-de-graficos-avancada.md) · [Estilização](../m03-estilizacao-de-graficos/da10-m03-a01-estilizacao.md) →

Material: <https://drive.google.com/file/d/1RRktsnmxujuodbMug2YUeAC9I-NSjFw-/view?usp=drive_link>

## Transcrição

**[00:00]** Dando continuidade ao nosso estudo de Seaborn, agora eu queria entrar com vocês na parte de plotes matriciais, ou os conhecidos heatmaps. Para isso, eu puxei um outro conjunto de dados dentro do Seaborn, chamado flights, que é um conjunto de dados que contém informações de quantidade de voos feitos por uma companhia aérea hipotética ao longo de diversos meses e ao longo de 11 anos. Então, a gente tem 144 linhas e a gente vai trabalhar com esses dados aqui, vamos visualizar, criar alguns mapas de calores para ter um entendimento melhor de como é que esses dados aqui estão ao longo do tempo. O plot mais importante do Seaborn, que permite que a gente visualize informações em três dimensões, é o sns.heatmap. Então, o sns.heatmap vai permitir que a gente crie um mapa contendo três eixos.

**[00:48]** Um eixo X, um eixo Y e um terceiro eixo Z, que no caso é a cor. Ele vai identificar a interseção entre esses dois pontos e, em geral, ele sempre funciona com dois eixos categóricos, mostrando o valor de um eixo contínuo aqui no meme. Então, para isso, os nossos dados precisam estar num formato matricial para que a gente consiga passar ele para um mapa de calor. Então, olhando para esse dado aqui, reparem que seria muito interessante se a gente conseguisse fazer um grupamento de ano, no eixo X, e dos meses nos eixos Y, porque, eventualmente, vão ter várias aparições no mês de janeiro ao longo de todos os anos e assim sucessivamente. Então, vai haver pontos de conexão. Eu vou ter lá o mês de janeiro aparecendo uma vez, comparado com o ano de 1949, depois de 1950 e assim por diante.

**[01:38]** Então, para fazer uso disso, eu vou utilizar uma função do Pandas que a gente viu no curso de Pandas aqui da plataforma, caso vocês tenham interesse, que é a chamada função pivot table. Então, pivot table, lá da parte do Excel, para quem já tem experiência com isso, permite que a gente reorganize o nosso DataFrame e defina que uma coluna vai passar a ser índice e outra coluna pode passar a ser coluna e definir os valores dentro do DataFrame em função dessa nova reorganização. Então, para isso, eu vou dar um shift tab aqui e ele tem alguns parâmetros que ele nos pede, índice e colunas. Então, eu vou dizer que eu quero índice como sendo o year, colunas como sendo month e os valores como sendo passengers.

**[02:32]** Ao executar isso aqui, percebam que o nosso dado agora foi todo reorganizado. A gente tem uma tabela contendo aqui o ano nos nossos índices. Reparem que aqui apareciam várias repetições e o Pandas compreende e reorganiza esses dados de forma que ele faça com que cada valor agora esteja disposto no formato matricial. E isso aqui é importante para que a gente consiga utilizar as funções do Seaborn que são responsáveis por fazer plotes matriciais. Então, eu vou copiar esse DataFrame aqui ou eu vou definir como sendo DF, flights, metrics, vou executar e agora eu posso passar esse novo DataFrame aqui para o nosso seaborn.heatmap. Vou executar. Reparem agora que a gente tem um mapa de calor.

**[03:18]** Algumas considerações. A primeira delas, eu vou aumentar um pouco esse gráfico porque ele está muito pequeno aqui. Existem muitas formas de a gente fazer isso. Eu vou apresentar para vocês uma das minhas principais que, lembrem, o Seaborn é feito em cima do matplotlib. Então, para isso, eu vou vir aqui e vou colocar fig ax é igual a plt.subplots, que a gente já viu na sessão. Eu acho que eu não importei o matplotlib aqui. Então, vou importar.pyplot como plt. Feito isso, eu vou vir aqui e vou definir que eu quero uma fig size com tamanho 28. Aqui faltou um S, fig size. E eu vou dizer que o eixo na qual eu quero que esse plot seja feito seria esse eixo que eu acabei de criar aqui em cima. Então, essa aqui é uma das formas que eu prefiro, que eu acho as melhores para a gente conseguir dimensionar.

**[04:06]** Eu já me acostumei bastante com isso. E permite que a gente faça todas as manipulações que a gente aprendeu na parte de... Na primeira sessão de matplotlib. E gerencio nossos gráficos da mesma forma que a gente tinha feito anteriormente. Então, essas duas bibliotecas costumam trabalhar juntas. Eu costumo utilizar as duas juntas no meu repertório. Então, aqui a gente tem... Como vocês podem perceber, a gente tem dois eixos categóricos, um eixo x e um eixo y. E a variável contínua, que seria a quantidade de voos que a gente tem, está aqui no eixo z. Então, ele está nos dando uma... É um gráfico tridimensional. A gente está representando aqui três dimensões. Onde a terceira dimensão, no caso, é a cor. Alguns parâmetros relevantes que a gente pode passar aqui. Um dos mais importantes é o parâmetro annot.

**[04:51]** Que ele permite que a gente escreva o número que está aparecendo em cada uma das caixinhas. Nesse caso, a gente está tendo aqui uma formatação que não está muito adequada. Ele preferiu colocar uma formatação de modo científico. Então, eu vou vir aqui e vou colocar o outro parâmetro fmt. E vou digitar .fmt. E vou botar .0f. Então, eu quero uma formatação com zero casas, formato float. E aí, está feito. Ele organizou agora e mostrou apenas os inteiros. Se eu colocasse aqui um, dois, três, ele colocaria duas ou três casas decimais. Mas nesse caso, como são voos, não existe 0.3 voos. É de um em um. É inteiro. Então, está aqui. Vocês podem reparar que a quantidade de voos... Tem duas coisas que esse gráfico nos diz. Primeiro, a gente pode perceber que a gente tem um crescimento ao longo dos anos.

**[05:39]** Então, a medida que os anos vão passando, eu acredito que não tenha nenhum ano aqui que tenha uma quantidade de voos inferior ao ano anterior. Talvez tenha algum mês ou alguma coisa do tipo. Mas, a princípio, esse gráfico cresce ao longo dos anos. E a gente tem aqui um pico no meio do ano. Muito provavelmente aqui, esse dado como foi feito pelo Seaborn, eu acredito que tenha sido uma biblioteca norte-americana. Talvez esses dados aqui se refiram ao período de férias dos Estados Unidos, ou período de verão, onde talvez as pessoas voem mais. Então, esse gráfico aqui, esse tipo de dado é muito importante para que a gente consiga visualizar dados em três dimensões. A gente só tem que lembrar esse conceito de quando é que a gente usa isso. A gente vai usar mapa de calor com gráficos categóricos para plotar uma terceira variável a um gráfico discreto, uma variável contínua.

**[06:26]** A gente só tem que lembrar quando é que a gente usa isso. É quando a gente tem duas variáveis categóricas e a gente quer ver uma terceira variável contínua representada no eixo z. Alguns outros parâmetros que a gente tem aqui dentro. Poderia definir uma espessura de linhas nas divisórias. Então, eu viria aqui e colocaria line, widths. Vamos passar aqui, que tem h, o número 1. Então, repare que a gente tem uma certa espessura aqui agora para poder separar o nosso dado. Eu só vou aumentar um pouquinho mais esse gráfico para ficar um pouquinho mais visível. Então, está aí. Agora ele está bem grande, representando bem esses valores. Um outro parâmetro que, diferente dos outros plots que a gente fez, nesse caso aqui, a gente poderia definir uma paleta de cores especificamente para a parte z, que o seaborn, dentro da função hitmap, ele chama de cmap.

**[07:17]** Então, aqui eu vou passar uma string magma, que ele mudou um pouquinho a cor. É uma outra paleta de cores. Existem diversas paletas de cores para vocês testarem. Um outro plot que eu acho muito interessante é o chamado cluster map. Para isso, eu vou fazer o mesmo tipo de plot que eu fiz até aqui, só que eu vou utilizar a função cluster map e vou aplicar no nosso data frame. O que o cluster map faz? Ele vai reorganizar meses e índices aqui de forma que ele encontre correlações entre esses dados. Então, nesse caso aqui, ele reagrupou e fez com que o nosso gráfico ficasse valores correlacionados mais próximos uns aos outros e valores menos correlacionados de outra ponta. Então, reparem aqui que essas setinhas, essas caixinhas aqui indicam um cluster.

**[08:07]** E esses clusters são agrupados em outros clusters de forma que existem vários subagrupamentos para que a gente possa ter uma ideia dentro do nosso dado, porque muitas vezes a gente plota gráficos grandes assim e fica uma bagunça. Quando a gente plota um cluster map, ele passa por um algoritmo que vai reorganizar isso aqui para a gente e vai permitir que a gente visualize um pouco melhor esses dados e compreenda a sua natureza. Então, é isso. Espero que tenham entendido essa aula. Próxima aula, a gente vai falar um pouquinho sobre estilos. Até mais.

---

← [Quiz – Criação de gráficos avançada](../m02-criacao-de-graficos-avancada/da10-m02-a04-quiz-criacao-de-graficos-avancada.md) · [Estilização](../m03-estilizacao-de-graficos/da10-m03-a01-estilizacao.md) →
