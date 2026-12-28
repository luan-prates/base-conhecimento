---
tipo: aula
curso: "Analista de Dados"
disciplina: "Python para Usuários de Excel"
modulo: "Criando gráficos interativos"
aula: 1
titulo: "Criando gráficos com Plotly"
duracao: "09:48"
status: transcrita
conteudo_id: 1194
video_id: "c778ffa6-e129-41ae-9c6d-0196df34be6b"
temas: []
---

# Criando gráficos com Plotly

[Analista de Dados](../../00-analista-de-dados.md) › [Python para Usuários de Excel](../da35-python-para-usuarios-de-excel.md) › [Criando gráficos interativos](da35-m04-criando-graficos-interativos.md)

← [Quiz – PROCV e operações em tabelas](../m03-procv-e-operacoes-em-tabelas/da35-m03-a06-quiz-procv-e-operacoes-em-tabelas.md) · [Miniprojeto 06 – Adicionando gráficos com Plotly](../m04-criando-graficos-interativos/da35-m04-a02-miniprojeto-06-adicionando-graficos-com-plotly.md) →

Material: <https://drive.google.com/file/d/1i3JCUGgg6AHPfKqqAEPEoT0aRP39kJ_x/view?usp=sharing>

## Transcrição

**[00:00]** Então pessoal, bem-vindos a mais uma aula aqui do nosso curso. E nessa aula a gente vai tratar de graficos, criação de gráficos, utilizando a biblioteca plotly. Como eu comentei com vocês, a biblioteca plotly é uma biblioteca bem poderosa. Ela constrói gráficos interativos e visualmente muito agradáveis. A gente escolheu utilizar ela nesse curso justamente por fazer esses gráficos bonitos, por ser uma biblioteca também bem recente, bem atualizada, que está sendo muito utilizada e também por ter uma conectividade rápida e fácil com o streamlit. Então vamos lá, eu vou mostrar para vocês como fácil é fazer gráficos com plotly. Primeira coisa, a gente pode importar a nossa biblioteca plotly com plotly.express.spx Esse vai ser um conteúdo bem introdutório, a gente tem outros cursos dentro da nossa plataforma somente sobre essa biblioteca plotly e como plotar diferentes tipos de gráficos, que a gente não vai abordar tanto aqui.

**[01:00]** Então primeiro eu vou importar o plotly, depois a gente vai pegar as nossas duas tabelas que a gente vai utilizar, tanto a tabela de vendas quanto a tabela de produtos. Aqui a gente já está fazendo o merge das tabelas, a mesclagem, o famoso PROC V. E colocando já o preço nessa tabela de vendas, que a gente já fez em diversas aulas. Então eu não vou mais passar aqui. Então já está aqui o preço também nessa tabela. Beleza? Primeiro tipo de gráfico, o mais simples possível é o gráfico de linha. Então digamos que eu quero saber dia a dia quanto é que eu vendi dos meus produtos em valor financeiro e plotar um gráfico de linhas com esses valores, tá? Primeira coisa, eu tenho que fazer um group by, você lembra que a gente aprendeu nas aulas passadas, para conseguir ver, agrupar as vendas em dias específicos, né?

**[01:48]** Então primeiro eu vou criar uma coluna com o dia das vendas, tá? Vamos ver, acho que mostrando vai ficar mais claro o que eu quero dizer. Dia da venda vai ser igual def vendas.index.date, def vendas. Então aqui, você lembra que a nossa data está com horas e minutos, e eu quero agrupar todas as vendas que ocorreram em um único dia. Então eu quero, por exemplo, 2023, janeiro, 19. Então essas vendas aqui todas seriam agrupadas juntos, essas três primeiras. Depois eu começaria a agregá-las no dia 20. Para isso, então, tem que ter uma coluna que tenha o valor somente da data, sem hora, minuto e segundo.

**[02:39]** Então tá aqui, foi o que eu fiz, pegando o index.date. Lembrando que para conseguir fazer isso, a gente não pode ter aqueles index default, né? 0, 1, 2, 3, não. Já tem que estar a nossa data como index, e a gente fez isso porque quando a gente importou, a gente pediu que o index col fosse 0, que é a data, e demos um parseDate, né? ParseDate, então, a data é salva em CSV como string, quando a gente dá um parseDate, a gente transforma ele em um dateTime do Python, na verdade. Quando a gente tem um dateTime, a gente consegue, um dateTime como index, a gente consegue dar esse ponto date. Esse é o primeiro passo. Agora a gente vai fazer um groupBy. Vocês lembram do groupBy? Se não lembram, dei uma olhadinha nas aulas de agrupando valores. Vendas por dia, aqui, vou pegar, vai ser o app vendas.groupBy.

**[03:31]** Obviamente, eu vou agrupar pelo dia que a venda ocorreu, que é o dia venda, e daí eu posso, aqui, eu poderia já usar o .sum, poderia usar o .count, hoje eu vou usar o .agg, que eu acredito que eu mostrei na aula também, que eu posso fazer diversas operações de uma única vez e operações diferentes em colunas diferentes. Então, na coluna preço, eu vou pegar e vou fazer um sum. Já na coluna produto, eu vou fazer um count. Então, eu vou saber a quantidade de vendas, de produtos vendidos, porque eu estou fazendo esse count, e também estou fazendo o sum do valor financeiro das vendas. Então, o que a gente vai ter? Está aqui o preço, então, no primeiro dia, dia 19, que a gente tem dados, a gente vendeu 3 produtos e o valor total de vendas foi 1.250.

**[04:22]** No segundo dia, a gente vendeu 8 produtos, o valor total de venda foi 2.850, assim por diante, tá? Como é que a gente, então, plota esses dados? Agora vocês vão ver quão difícil é. PX, você lembra que PX foi como a gente chamou, a gente pegou o módulo do Plotly, que é o Express, e chamou ele de PX, px.line dfVendasDia. Ah, tem que instalar só uma bibliotecazinha, que já funciona perfeitamente, mas senão ele fica gritando um aviso. Então, eu vou dar um pip install, que é o nbFormat, tá? Perfeito, só pra...

**[05:07]** tem que reiniciar o kernel, daí começar de zero. Está aqui o nosso gráfico, assustadoramente difícil criar esse gráfico, concordam comigo ou não concordam? Aqui, você pode ver que ele é interativo, então se eu colocar sobre o dia, ele vai mostrar exatamente o dia e os valores. Claro que a gente tem o valor aqui, financeiro, bem gritante em cima, e aqui assim, a quantidade de vendas, como é uma escala muito menor, nem dá pra ver, mas também a gente pode fazer, ocultar, ocultar o preço, e aqui, ó, fica só a quantidade de produto vendido, é a quantidade. E o dia que mais vendeu foi no dia 23 de fevereiro, 16 produtos vendidos.

**[05:56]** Legal que a gente já pode ver isso, né? Mas no dia 23 não foi o dia com o maior valor financeiro vendido, isso foi no dia 13, mesmo com menos produtos, interessante, né? Caso a gente quisesse plotar apenas uma das colunas, vocês viram que a gente tem duas, a gente pode colocar o y igual a preço, por exemplo, que é uma das colunas, e a gente plota só uma. É só isso, gente, é bem simples mesmo. A gente pode aproximar esse gráfico também, e retornar, ó, aumentando o zoom, diminuindo o zoom, a gente pode criar uma imagem png a partir disso, pra enviar pra quem quiser, então, acredito que vocês também achem isso aqui algo agradável de se visualizar e fácil de se utilizar. Beleza, vamos criar agora gráficos de barra, e vocês vão ver também o quão assustadoramente difícil é criar gráficos de barra.

**[06:51]** Aqui, px.bar, né, o outro foi px.line, agora deve dar um dia. Tá aqui o nosso gráfico de barra, simples assim, gente. Mesma coisa, é iterativo, né, então ocultei as colunas de preço, ocultei o produto, claro que a gente quase não consegue ver, o produto tá lá embaixo. Se eu quiser plotar apenas um deles, eu coloco y igual a produto. Perfeito, simples assim. Difícil, gente? Acho que não, né. E agora a gente vai criar aqueles famosos gráficos tipo pizza, vocês lembram disso?

**[07:38]** Pra isso, a gente utiliza direto o nosso DataFrame original, o dfVendas, vamos ver o dfVendas aqui de novo. dfVendas.head, tá? Então, por exemplo, eu quero saber percentualmente quanto cada vendedor vendeu, tá? Como é que eu faço isso para analisar isso através de um gráfico de pizza? px.pie, pie em inglês é torta, né? Não é pizza, que no Brasil a gente fala pizza, lá é só uma torta. dfVendas, que é o DataFrame que a gente tá analisando, o names, que são as colunas que a gente vai analisar, no caso o vendedor, e os valores que são analisados, então eu quero saber no percentual financeiro quanto cada vendedor vendeu, e pra isso eu utilizo a coluna preço, né? Se eu quisesse uma contagem, eu teria que ter uma coluna com um count.

**[08:35]** Fazer, e tá feito. Simples assim. Então o Luiz Fernando foi o que mais vendeu, ele fez 10% do total de vendas, se eu excluo o Luiz Fernando da análise, clicando sobre o nome, ele já atualiza sem o Luiz Fernando. Vamos ver percentualmente os 4 que menos venderam, são quase 25% cada um, não é uma grande diferença significativa, se eu colocar o Luiz Fernando junto, pode ver que o Luiz Fernando vendeu 26%, excluindo toda essa galera da análise, e o resto vendeu esse tanto. Posso colocar filial, por exemplo, aqui, quanto cada filial vendeu, então pode ver que Porto Alegre foi a filial que menos vendeu para esses nossos dados, e assim por diante.

**[09:23]** E é isso. Fácil, não é gente? Então podem explorar um pouquinho mais do Plotly, é uma biblioteca bem legal, bem poderosa, como eu comentei, e faz diversos outros tipos de gráfico que a gente não vai explorar aqui neste curso, mas é que nem eu comentei, a gente tem cursos específicos apenas de Plotly, vocês podem ir lá para se aprofundar no assunto. Então obrigado, espero que tenham gostado, e nos vemos na próxima aula.

---

← [Quiz – PROCV e operações em tabelas](../m03-procv-e-operacoes-em-tabelas/da35-m03-a06-quiz-procv-e-operacoes-em-tabelas.md) · [Miniprojeto 06 – Adicionando gráficos com Plotly](../m04-criando-graficos-interativos/da35-m04-a02-miniprojeto-06-adicionando-graficos-com-plotly.md) →
