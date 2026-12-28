---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Construindo dashboards com Dash"
aula: 9
titulo: "Callbacks com gráficos"
duracao: "04:19"
status: transcrita
conteudo_id: 1891
video_id: "55657ddd-0f0b-4541-8d45-210b636b209d"
temas: []
---

# Callbacks com gráficos

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Construindo dashboards com Dash](da29-m02-construindo-dashboards-com-dash.md)

← [Callbacks – 1](../m02-construindo-dashboards-com-dash/da29-m02-a08-callbacks-1.md) · [Callbacks com múltiplos inputs](../m02-construindo-dashboards-com-dash/da29-m02-a10-callbacks-com-multiplos-inputs.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Nessa aula, agora eu vou mostrar como é que a gente faz para atualizar dashboards que contêm gráficos. Como é que eu troco a essência do gráfico, os componentes, os elementos internos dele. Então, eu vou construir aqui com vocês, vou passar, na verdade, sobre a construção, porque a gente já viu todas as etapas, desse gráfico aqui. Ele é um gráfico contendo dados que ele chama de Gapminder, que são informações de dados demográficos de diversos países ao longo dos anos. Então, tem, acho que, grande parte dos países do mundo aqui com expectativa de vida, com PIB per capita, com população. E aqui eu estou plotando especificamente expectativa de vida em relação ao PIB per capita de diversos países. Isso aqui em 1952. Então, esse gráfico vai permitir que a gente vá passando ao longo do tempo e vendo como é que os países estão se comportando. Então, a gente tem aqui a China.

**[00:46]** A China está avançando bastante ao longo do tempo. É um país bem populoso. E é isso. Quero mostrar como a gente faz isso. Então, esse gráfico aqui, eu baixei um CSV da internet, eu usei um comando do Pandas chamado readsSV, peguei uma folha de estilos padrão e instancei o nosso app da mesma forma como sempre. O nosso layout é bem simples. Ele contém o gráfico, ou seja, dcc.graph. Eu deixei esse gráfico vazio, ou seja, reparem que eu não passei o atributo figure aqui, que ele tinha que ter passado, e criei um slider aqui, que esse slider vai ser esse id.slider. O valor mínimo desse slider vai ser o menor valor dos anos. O máximo vai ser o maior valor dos anos. Eu optei por começar ele com o valor mínimo.

**[01:31]** E as marcações... Lembram que a gente tem que ter um dicionário contendo o valor, neste caso aqui de marcações, para slider. Não confundam com o options do checklist ou o drop-down menu. Então, aqui a gente tem que ter um dicionário contendo o valor e o label e o valor. Então, eu só iterei pelos valores únicos dos anos e criei uma string contendo um par, ano, ano, ano, ano, ano e assim por diante. Então, esse é o nosso layout, bem simples. E o que eu quero fazer? Eu quero que toda vez que eu clique nesse valor aqui, a gente recalcule os dados que têm que ser plotados aqui. Então, como que a gente faz isso utilizando os callbacks? Lembrem que o callback nada mais é do que uma função. É essa função que eu acabei criando aqui. Então, vou ignorar, por enquanto, essas linhas.

**[02:18]** Aqui eu estou executando o nosso projeto. E eu coloquei aqui o que está ligado no nosso projeto. A gente quer que o output seja uma nova figure do nosso gráfico. Então, é graph with slider, que seria isso daqui. A gente quer que o resultado dessa função seja uma nova figure, que ele vai recalcular e jogar a figure lá dentro. E eu quero que essa função seja chamada sempre que houver qualquer alteração no valor selecionado do nosso slider, que é o que está aqui em cima. Então, para isso, eu preciso devolver uma figure, eu preciso plotar uma figure. E como é que a gente plota figure? Se vocês voltarem no curso de Plotly, a gente tem duas formas, ou usando o Plotly Express, ou usando os métodos de criação de figure normal do Plotly. Nesse caso aqui, eu usei o Plotly Express, por ser mais fácil.

**[03:06]** E o que eu fiz? Eu peguei o valor do ano e eu peguei esse valor e eu coloquei que o meu dataframe vai ser o dataframe.ano selecionado nesse valor. E eu tenho um dataframe filtrado aqui, que eu vou só criar um px.scatter, uma figure qualquer. Vou colocar aqui um transition duration, ou seja, eu não quero que essa transição, quando houver distinção entre os dois, ela ocorra abruptamente. É um parâmetro que o Update Layout tem. Não é necessário, é só para a gente ter aquele efeito devagar. Mas é isso. Em essência, o que a gente está fazendo é essa função vai retornar uma figure. E a figure vai ser calculada sempre pegando o valor que foi selecionado no nosso slider. E ele vai encaixar no nosso valor lá e nos dar esse gráfico. Então é assim que a gente tem uma forma de utilizar o callback para montar um gráfico de plotly, um dashboard com plotly e atualizar essa figura dessa forma.

**[03:59]** Eu acho que esse é o conceito que mais me confundiu quando eu comecei a aprender como é que eu faço para trocar valor de figure, mas em essência é isso, é criar uma nova figure e devolvê-la na função. Então essa aula foi um pouco mais rápida, porque eu já parto do princípio que vocês fizeram as aulas anteriores e entenderam bem os outros conceitos. Mas qualquer dúvida que tenha ficado daqui, deixe nos comentários abaixo.

---

← [Callbacks – 1](../m02-construindo-dashboards-com-dash/da29-m02-a08-callbacks-1.md) · [Callbacks com múltiplos inputs](../m02-construindo-dashboards-com-dash/da29-m02-a10-callbacks-com-multiplos-inputs.md) →
