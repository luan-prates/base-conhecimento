---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Análise de dados de PIB per capita"
aula: 2
titulo: "GDP – pt2"
duracao: "05:29"
status: transcrita
conteudo_id: 1580
video_id: "000bb7cc-45de-4721-b433-6c476c5fe87e"
temas: []
---

# GDP – pt2

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Análise de dados de PIB per capita](da08-m09-analise-de-dados-de-pib-per-capita.md)

← [GDP – pt1](../m09-analise-de-dados-de-pib-per-capita/da08-m09-a01-gdp-pt1.md) · [GDP – pt3](../m09-analise-de-dados-de-pib-per-capita/da08-m09-a03-gdp-pt3.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Agora, tendo o DataFrame em mãos, a gente pode começar a responder as perguntas. Então, a primeira pergunta que é feita é qual o primeiro valor registrado de cada país. Então, essa é uma pergunta relativamente simples de ser respondida. A gente precisaria encontrar qual a menor ocorrência por país. Então, nesse caso, a estratégia que eu vou utilizar vai ser fazer um agrupamento com o groupby por país, acessar a coluna IR e aplicar o método .min, para obter o mínimo de cada um deles. Então, a resposta vai ser um índice contendo todos os países, com os valores mínimos à sua direita. Então, nesse caso, eu vou colocar aqui .groupby, vou acessar o country, vou dar um .min e simplesmente agora acesso a coluna IR.

**[00:52]** E aqui está feito. É isso que é pedido. Então, a gente já poderia exportar esse dado aqui e ver ele de uma forma menor, ou mesmo printar todos os valores utilizando um for. Eu vou só fazer algumas outras operações, mostrar para vocês alguns aspectos. A primeira dúvida que a gente pode ter é todos os países começam em 1901. Como é que a gente poderia responder isso? Poderia pegar e aplicar o max aqui, por exemplo, e a gente tem que o máximo é 1991. Se o máximo fosse 1901, a gente pode concordar que sim. Todos os países começaram em 1901. Porém, a gente tem aqui um país acima. Então, a dúvida agora é que país é esse e que outras datas iniciais a gente tem.

**[01:38]** Então, eu vou começar respondendo a segunda pergunta. Eu vou aplicar aqui um value calc e eu quero saber quantas datas diferentes existem. Reparem agora que a gente tem... A maioria dos países tem 1901, só que a gente tem uma ocorrência de 1991. E a dúvida que fica agora é que país é esse? Então, para isso, eu vou pegar agora o nosso data frame e eu vou fazer uma seleção quando ele for igual a 1991. Quero ter na mão que país é esse. Então, a gente tem Pozovo, que, se eu não me engano, é um país formado recentemente, separado da Sérvia, se eu não me engano. E, por isso, foi só apresentar os dados em 91. Próxima pergunta que se faz. Informe as regiões com maiores crescimentos de PIB per capita no século passado.

**[02:27]** A primeira estratégia que eu vou utilizar aqui para poder determinar o século passado, da mesma forma como a gente fez no problema da obesidade, eu vou separar em dois data frames contendo informações da primeira ocorrência e da última ocorrência. Então, eu vou fazer de uma forma relativamente simplificada aqui, não vou fazer da forma mais adequada, mas é só para a gente ter um pouco da noção, da ideia. Eu vou selecionar os países no ano de 1901. Nesse caso, a gente está descartando esse país aqui, mas não tem problema, porque a variação que a gente teria no resultado final seria muito pequena. A gente teria que fazer uma série de outras operações para conseguir colocar dentro desse país, que eu acho que não faz sentido aqui. E o próximo caso, eu vou colocar aqui...

**[03:14]** Opa! E aqui eu vou colocar GDP end. Só que, para colocar o GDP end, eu preciso saber que data é essa, qual a última data antes da virada do século, porque eu sei que esses dados aqui vão até 2011. Então, o que eu vou fazer? Antes de fazer a seleção ali dentro, eu vou pegar o year, vou fazer quando ele for menor que 2000, e vou perguntar qual o valor máximo para essa ocorrência. Então, nesse caso, a gente tem que o valor máximo é 1996. Eu vou substituir aqui. Executar. E agora eu fiz a variação. E para a gente poder responder a pergunta, eu preciso fazer essa comparação entre os dois dados. Então, nesse caso aqui, eu vou fazer um grupamento por região.

**[04:03]** Vou mostrar os dados para vocês aqui. A gente precisa fazer um grupamento por região, calcular a média por região no final, a média por região no início, e a variação percentual entre ambos para poder concluir qual região teve maiores e menores variações. Então, nesse caso, eu vou simplesmente aplicar aqui um group by region. Eu vou colocar GDP per capita. Eu vou calcular a média. E eu vou dividir isso aqui pelo GDP start. E vou multiplicar por 100. Então, nesse caso aqui, a gente tem a variação percentual de GDP per capita por regiões.

**[04:49]** Então, a gente tem a Ásia aí desde o começo do século passado até agora. A gente teve uma variação de 700%. E regiões aqui como a África subsaariana, com 248%. Então, só para a gente poder ter uma visão geral, eu vou ordenar esses dados utilizando o Sort Values. E aqui a gente tem, realmente, que, na verdade, a região que mais cresceu foi a parte do Oriente Médio. E a Ásia em segundo colocado, a Europa em terceiro. E aqui a América do Sul, a Austrália e a Oceania e a África subsaariana são as que menos cresceram.

---

← [GDP – pt1](../m09-analise-de-dados-de-pib-per-capita/da08-m09-a01-gdp-pt1.md) · [GDP – pt3](../m09-analise-de-dados-de-pib-per-capita/da08-m09-a03-gdp-pt3.md) →
