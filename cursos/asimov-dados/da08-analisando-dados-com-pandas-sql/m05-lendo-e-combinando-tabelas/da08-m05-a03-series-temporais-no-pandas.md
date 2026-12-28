---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Lendo e combinando tabelas"
aula: 3
titulo: "Séries temporais no Pandas"
duracao: "05:43"
status: transcrita
conteudo_id: 1639
video_id: "141d3446-75ef-4dff-bc51-cd0280d1fae6"
temas: []
---

# Séries temporais no Pandas

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Lendo e combinando tabelas](da08-m05-lendo-e-combinando-tabelas.md)

← [Operações com DataFrames](../m05-lendo-e-combinando-tabelas/da08-m05-a02-operacoes-com-dataframes.md) · [Entrada e saída de dados](../m05-lendo-e-combinando-tabelas/da08-m05-a04-entrada-e-saida-de-dados.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Nessa aula, eu quero ensinar vocês a trabalhar com séries temporais aqui no pandas. O que é uma série temporal? É um conjunto de dados, no nosso caso aqui um DataFrame, onde cada linha representa um momento diferente no tempo. Então, isso aqui é muito útil para quando a gente está trabalhando, por exemplo, com dados em produção em tempo real. Vamos supor que a gente plugue algum controlador numa linha de produção. A gente começa a capturar informações, por exemplo, como é que está a pressão de um certo item. A gente vai fazendo aqueles dados e coletando. No momento tal, ele estava assim. No momento B, ele estava assim. Isso é uma série temporal. A gente tem informações em função do tempo. Eu, como trabalhei muito mercado financeiro, cuidava com séries temporais o tempo inteiro, porque eu trabalhava com cotações e ativos no tempo. Então, preço da ação ao longo do tempo, seja valores entre a dia ou valores dia a dia.

**[00:46]** Então, tudo isso é séries temporais. O pandas considera isso bem importante, porque é um conjunto de dados muito útil para diversas áreas. E eu quero apresentar um pouquinho de algumas ferramentas que ele tem, para que a gente lide bem com isso. Então, para isso, eu vou criar um conjunto de dados aqui, relativamente simples. Eu vou um pouquinho mais de calma, porque eu vou usar algumas funções que eu não apresentei ainda. Eu vou criar uma variável chamada o número de dias. E aí, aqui, eu vou criar o que eu chamo de datas, que ele vai ser igual a uma função chamada pandas.dateUnderlineRange. Eu vou dizer para ele qual que é o meu início. Então, no caso, eu vou começar no dia 1 do 1 de 2021. E eu vou passar uma variável chamada periods, que eu vou dizer quantos períodos, em função dessa data, que eu vou preencher depois.

**[01:33]** No caso, eu passaria 100. Se vocês vissem o meu datas, eu teria essa informação preenchida desde essa data, no caso, 1º de janeiro de 2021, até o final. No caso, na verdade, até 100 dias depois, 10 do 4 de 2021. Por exemplo, só uma data aleatória. Então, essa função aqui é uma função útil para que a gente consiga criar valores espaçados no tempo, dessa forma. E eu poderia utilizar o datas para preencher o índice de um data frame arbitrário que eu vou criar aqui para que a gente simule algumas dessas funções. Então, eu vou vir aqui e vou criar pd.dataFrame. Agora, eu vou utilizar o range do meu número de dias para criar valores de 0 até 100. Então, aqui eu vou ter os meus valores. Eu vou dizer que as colunas vão ser iguais a um número qualquer.

**[02:19]** Vou colocar isso dentro de uma lista. Posso especificar dessa forma as colunas. E o índice vai ser igual ao meu datas. Então, olhem a cara desse data frame. Agora, a gente criou números de 0 até 100, só que o meu índice são datas. Ele é utilizado para representar, por exemplo, alguma observação de uma variável em função de dias ou coisas assim. Se a gente vir aqui embaixo e acessar o .index, vocês vão reparar que a gente tem o tipo do meu índice, que é um dateTimeIndex. Ou seja, é um índice que contém informações do tipo dateTime. Isso é bem comum dentro do Python. Existe uma biblioteca chamada dateTime que lida com dados como esse e o Pandas possui a sua implementação e representou o nosso índice dessa forma. Eu poderia pegar esse data frame e acessar um dos valores, por exemplo.

**[03:06]** Aliás, aqui eu só vou utilizar a seleção normal, porque ele não é um data frame para a gente usar o ILOC. E reparem que individualmente a gente tem aqui algumas informações sobre essa data. A gente tem aqui o ano, o mês e o dia, a hora. Como no caso eu não especifiquei hora nenhuma, ele não viu nenhum valor e eu teria aqui a frequência. E eu poderia começar a brincar com esses valores aqui e puxar, extrair algumas informações deles. Então, por exemplo, desse cara daqui, qual é o dia? Ele retornou que é igual a 1. Eu só vou deixar ele printado aqui em cima para vocês lembrarem. Poderia acessar também qual é o mês dele? O mês aqui também é igual a 1. Qual é o ano? Ele teria aqui 2021. Qual é a hora, caso a gente esteja trabalhando com um conjunto de dados que possua hora? É isso.

**[03:51]** E eu também poderia fazer uma seleção utilizando essa lógica, perguntando. Eu quero puxar data frames apenas quando o data frame.index.month, por exemplo, for igual a 1. Ou seja, todos os valores de janeiro. Aqui a minha seleção. Eu poderia puxar todos os valores na qual seja o dia 10. Então, tenho aqui quatro aparições e aqui os respectivos números, por exemplo. Eu poderia, se quiser, criar uma coluna chamada mês, onde eu colocaria que ela vai ser igual ao df.index.month. Eu teria salvo nesse meu conjunto de dados essa coluna aqui, que eu também poderia utilizar no futuro para fazer um filtro ou para lidar com dados de forma diferente. Então, essas são algumas operações e funções básicas de manipulação de dados no Pandas.

**[04:38]** E a gente também poderia pegar a partir de alguma data. Então, eu poderia pegar aqui meu df. Para isso, eu vou ter que importar só uma funçãozinha a mais, uma bibliotequinha a mais, que é o dateTime do Pandas. E eu vou perguntar quando o meu df for maior que o dateTime.date e passo alguma data específica aqui. Por exemplo, o dia, no caso aqui é primeiro mês. Então, eu vou passar... Aliás, é dia. Então, dia 10 de janeiro, por exemplo, de 2021. Aqui, no caso, ele deu um errinho. Aqui, eu precisaria passar .index para o maior que isso. E aqui, dateTime. E aqui, invertido. Agora sim, porque ele faz a comparação. Isso aqui é bem confuso. Vocês vão perceber que vão encarar bastante problemas assim quando forem trabalhar com seus dados, que é... Muitas vezes, o Pandas ou mesmo o Python como um todo, ele inverte.

**[05:26]** Às vezes, ele coloca ano, mês e dia. Às vezes, é dia e mês. Então, essa foi uma pequena confusão aqui. Mas reparem que a gente também pode fazer esses filtros de encontrar dados maiores ou menores que alguma data ou função de algum mês. Então, essas são algumas das formas que a gente tem de manipular datas aqui no Pandas.

---

← [Operações com DataFrames](../m05-lendo-e-combinando-tabelas/da08-m05-a02-operacoes-com-dataframes.md) · [Entrada e saída de dados](../m05-lendo-e-combinando-tabelas/da08-m05-a04-entrada-e-saida-de-dados.md) →
