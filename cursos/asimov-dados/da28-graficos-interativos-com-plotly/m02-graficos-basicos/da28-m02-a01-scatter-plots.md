---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Gráficos básicos"
aula: 1
titulo: "Scatter Plots"
duracao: "07:55"
status: transcrita
conteudo_id: 1592
video_id: "f3c49eee-61d3-4d1e-8f97-6647f0d2a081"
temas: []
---

# Scatter Plots

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Gráficos básicos](da28-m02-graficos-basicos.md)

← [Utilizando o make subplots](../m01-fundamentos-do-plotly/da28-m01-a03-utilizando-o-make-subplots.md) · [Bar Charts](../m02-graficos-basicos/da28-m02-a02-bar-charts.md) →

Material: <https://drive.google.com/file/d/1lkAZJxeWYnjdJ2nNrmSvW91y2Lau6wm6/view?usp=sharing>

## Transcrição

**[00:00]** Agora que vocês entenderam os conceitos básicos do Plotly, a gente consegue estudar um pouquinho das especificidades de cada tipo de gráfico diferente. Então, eu separei agora em algumas aulas, onde em cada aula a gente vai poder ver um pouquinho de cada gráfico e vocês podem utilizá-las como consulta para se no futuro decidirem precisarem fazer algum gráfico específico. Nessa aula eu vou ensinar vocês a usar o Scatter Plots, que são os gráficos de pontinhos ou os de linha, que a gente pode intercambiar entre eles. Então, aqui eu comecei importando o Plotly.graph objects, que são todas as funções para que a gente crie gráficos, e eu chamei ele de Go, que é um padrão da biblioteca, que toda comunidade utiliza o Go e eu não vou fugir disso. E também importei aqui o NumPy para que a gente possa criar alguns tipos de dados para visualizar eles, como é que eles ficariam nesse tipo de gráfico.

**[00:46]** Então, eu vou começar aqui criando um vetor do próprio NumPy, utilizando o Lean Space, que vai criar 100 pontos uniformemente distribuídos no intervalo de 0 a 10, que é isso que essa função faz. E também eu vou criar uma função, vou aplicar o seno de x nesse vetor, e eu vou chamar isso aqui de y. Então, se eu mostrar para vocês aqui o t, a gente tem 100 valores de 0 a 10 e eu tenho o seno associado de cada um deles. Tudo isso só para mostrar um gráfico do tipo Scatter Plots. Então, vamos criar aqui uma figure, como eu já mostrei anteriormente. Vamos passar aqui o parâmetro data, vamos colocar Go.scatter, x vai ser igual a t e y vai ser igual a y.

**[01:32]** E o mode eu vou passar markers, ou seja, eu quero apenas pontinhos. E vou dar um fig.show. Então, reparem que agora a gente criou o seno de x desse intervalo que eu havia comentado anteriormente, de 0 a 10, todos eles marcados com pontinhos. Então, essa é a função Go.scatter. Eu poderia pegar isso aqui também e substituir por lines. Então, o resultado seria semelhante, a única diferença é que em vez de ter uma marcação por ponto, a gente tem em linha. Em geral, isso aqui é importante quando a gente tem uma certa relação linear entre o x e o y, porque em alguns casos, se a gente for tentar linkar esses pontos, eles estão muito bagunçados, o nosso gráfico faria uma super bagunça. Então, o modes marker, em geral, ele é usado quando a gente tem pontos, que a gente quer marcar no gráfico, e linha, quando a gente tem alguma relação linear entre essas duas variáveis.

**[02:20]** Inclusive, na documentação plotly, vão existir muitas outras formas de modes, essas duas são as principais, mas eu poderia colocar, inclusive, as duas ao mesmo tempo, utilizando mais entre elas. Então, lines, mais markers, eu ficaria com essa representação aqui. Então, fique à vontade para usarem a que vocês bem quiserem. Agora, utilizando make subplots. Agora, de novo, eu vou utilizar o numpy para criar outros três vetores que a gente possa utilizar para criar outras representações desse gráfico do tipo scatter. Então, vamos colocar aqui uma variável n como sendo igual a 100, e eu vou criar uma variável que eu vou chamar de random x, que vai ser igual ao linspace, aliás, numpy.linspace, de 0 a 1, opa, de 0 a 1, n pontos de 0 a 1. Eu vou pegar o x1, aliás, o y0, e eu vou dizer que ela é igual ao x mais 5, então eu vou só deslocar essa variável 5 para cima, vou copiar isso aqui duas vezes e fazer algumas alterações.

**[03:21]** Então, o y1 vai ser igual a x, e o y2 vai ser igual a x menos 5. Então, eu tenho essas três séries, porque agora eu vou criar um gráfico que vai conter essas três escaladas para vocês verem variações que a gente pode estar fazendo nesse nosso gráfico. Então, vamos começar criando uma figure, utilizando o go.figure. Não vou preencher nada dele, porque eu vou, dessa vez, utilizar o webtrace, mostrar uma outra forma que a gente havia comentado anteriormente, mas que também é possível de a gente ir inserindo valores aqui dentro. Então, vamos lá, fig.webtrace, e aqui a gente passa direto um objeto do tipo data, que, nesse caso, vai ser o go.scatter que a gente está estudando. Eu vou passar o x dele como sendo x, o y como sendo random y0, e o mode desse cara vai ser igual a markers.

**[04:11]** E vou passar um novo parâmetro agora, que é o name. Então, se eu colocar um nome no meu scatter, o plot ali vai colocar uma legenda para poder diferenciar todos os valores que tiverem nome. Então, nesse caso, eu vou chamar ele de marker. E eu vou copiar isso aqui mais duas vezes, e vou substituir por y1 e y2, e aqui eu vou trocar para lines mais markers, e aqui eu vou trocar para lines sem a soma, sem o mais. E vou dar um fig.show. A gente criou esses três gráficos. Ah, só tem uma pequena diferença aqui. Eu queria ter feito np.random.rangeN. Eu quero aleatorizar esse nosso valor, só para que ele fique um pouquinho mais bagunçado nesse nosso intervalo. E aqui eu vou passar de ele.

**[04:57]** Então, está lá. Agora a gente criou três representações diferentes, utilizando esses três modos de markers, dentro de uma mesma figure. Eu também poderia ter combinado isso aqui com subtraces, que nem eu fiz na primeira aula, ou colocado na mesma figure como eu coloquei aqui. Agora eu criei um outro gráfico aqui de scatter, contendo quatro pontinhos, que eu coloquei o intervalo x1, 2, 3, 4, y10, 11, 12, 13. Só que dessa vez, eu vou colocar uma coisa um pouquinho diferente. Eu vou criar um gráfico de bolha, utilizando o scatter. Como é que eu faço isso? Eu vou acessar o atributo marker, que eu coloquei aqui dentro. O marker, eu vou passar para ele um dicionário contendo informações tamanho e cor. E esse vetor, que eu estou passando aqui dentro, tem que ter o mesmo tamanho do vetor que eu passei aqui anteriormente.

**[05:44]** Então, se isso aqui tem quatro elementos, eu tenho que passar um para cada um aqui e um para cada um aqui no color, se eu quiser fazer com color. Eu poderia fazer sem o color. Então, no size, eu vou aumentando o tamanho do pontinho em função do valor que está aqui. Então, reparem que dessa forma, a gente tem um gráfico de bolha feito utilizando scatter, que é possível também. Eu poderia tirar o color também, não é necessário, e todos eles teriam a mesma cor. Então, eventualmente, isso aqui pode ser interessante quando a gente tem muitas informações, mas a gente quer chamar a atenção de alguma informação específica. E um atributo bem interessante do gráfico de bolhas e do scatter, no geral, é que se a gente coloca o nosso cursor em cima, por padrão, ele vem o valor do eixo X e do eixo Y. Mas eu poderia vir aqui embaixo e alterar o que vai aparecer quando eu colocar o cursor em cima, utilizando o hover template.

**[06:34]** Então, aqui, eu vou passar uma string, é importante que a gente passe uma string, e para cada valor, a gente pode acessar algumas variáveis específicas que o Plotly nos dá. Na documentação do Plotly, especificamente no figure, a gente tem uma lista de todas as variáveis que podem ser utilizadas aqui, mas eu vou mostrar alguns pequenos exemplos. Então, vamos supor que isso aqui seja, sei lá, alguma informação de quanto custa algum valor. Então, eu poderia colocar, assim, que esse valor custa, e eu vou passar aqui o Y dele. E aí, para acessar essa variável que eu comentei, eu teria que ter colocado um percentual, abrir chaves, o Y, ou seja, eu vou pegar a variável Y e colocar ali dentro, e aí se eu colocar o cursor em cima, agora a gente tem R$12, não mais aquele X e Y.

**[07:20]** Eu tenho outra possibilidade também, eu poderia colocar o percentual e abrir chaves, e colocar o marker.size, por exemplo. Marker.size. Essa é uma ultra variável que aparece para a gente, nesse caso aqui, e aí ficaria R$12, tamanho 80, por exemplo. E junto aqui, a gente também tem trace0, trace0. Então é isso, esse é o funcionamento básico do scatter plot. Nas apostilas tem mais exemplos de como vocês podem estar customizando e utilizando eles, mas espero que tenham entendido o funcionamento básico, porque a partir daqui vocês já conseguem fazer muita coisa. Então, até a próxima aula.

---

← [Utilizando o make subplots](../m01-fundamentos-do-plotly/da28-m01-a03-utilizando-o-make-subplots.md) · [Bar Charts](../m02-graficos-basicos/da28-m02-a02-bar-charts.md) →
