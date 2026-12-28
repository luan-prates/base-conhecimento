---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gerando Relatórios PDF via Excel (projeto)"
modulo: "Introdução e processamento de dados"
aula: 1
titulo: "O que vamos fazer neste projeto?"
duracao: "06:29"
status: transcrita
conteudo_id: 1144
video_id: "700e45f8-28a0-436e-817a-2b27c2a062e3"
temas: []
---

# O que vamos fazer neste projeto?

[Analista de Dados](../../00-analista-de-dados.md) › [Gerando Relatórios PDF via Excel (projeto)](../da37-gerando-relatorios-pdf-via-excel-projeto.md) › [Introdução e processamento de dados](da37-m01-introducao-e-processamento-de-dados.md)

[Processamento inicial da planilha Excel](../m01-introducao-e-processamento-de-dados/da37-m01-a02-processamento-inicial-da-planilha-excel.md) →

Material: <https://drive.google.com/file/d/1LpFdzK5YK8xBx5eOMD5UME_xHGWMXCmj/view?usp=sharing>

## Transcrição

**[00:00]** Fala, galera! Beleza? Aqui é o Juliano e hoje a gente vai para mais um projeto aqui da Asimov Academy. Esse é o projeto Gerando Relatórios PDF via Excel. O que a gente vai fazer aqui é pegar uma base de dados em Excel, analisar essa base, manipular um pouco aqueles dados e gerar um relatório em PDF automaticamente a partir daquele arquivo. E antes de explicar qualquer outra coisa, eu quero que vocês vejam como esse projeto funciona. Então aqui eu tenho uma tabela de Excel, uma tabela bastante simples. Tem aqui as vendas, cada linha representa uma venda, cada venda tem uma data e hora, tem o vendedor, o cliente, o produto que foi vendido, o quanto do produto que foi vendido, qual o valor unitário da venda e qual o valor da venda em si.

**[00:49]** Então o valor unitário seria do produto e o valor da venda multiplicando o valor unitário pela quantidade. Esses dados aqui são simulados, mas tem dados aqui de vários dias. A gente está agora em 17 de janeiro de 2023. Se a gente for descendo aqui na planilha tem dados de fevereiro, dados de março, então chega até o final de março de 2023. A gente tem bastante dados e a gente gostaria então de analisar mesa a mesa o que está acontecendo com as vendas, quem é que vendeu mais, como é que estão indo cada um dos vendedores e cada um dos produtos também. Além dessa tabela a gente tem já pronto aqui assim um arquivo que seria o template, quase que um layout do nosso relatório. Então esse arquivo aqui assim é onde a gente vai depois inserir as tabelas dentro. Claro que assim não está tão inspirado, eu não sou nenhum designer infelizmente, mas vocês poderiam, sei lá, vocês mesmos fazer caso vocês conheçam um pouco mais de design ou então contratar um designer para fazer um template um pouquinho mais bonitinho.

**[01:43]** Mas aqui vocês imaginem que teria o logo da empresa, que assim tem uma estilização, aqui dentro iriam as tabelas, aqui embaixo tem um pouquinho mais de estilização, é simplesmente um outro arquivo PDF onde a gente vai inserir essas informações. E agora pegando o código então e rodando, vou rodar, ele vai falar aqui que iniciou a geração de relatório, já terminou, bastante rápido. E se eu chegar agora na pasta de output, vocês vão ver que tem um arquivo aqui, e já estão os dados aqui dentro. Relatório mensal, mês de referência aqui 2023-01, então janeiro, e aqui tem informações então de número de vendas por vendedor e produto, cada um dos vendedores quanto vendeu, cada um dos produtos quanto que foi vendido, aqui tem o volume de vendas por vendedor e produto, então o quanto que cada um deles faturou, e aqui o ticket médio por cada um dos vendedores. Então já tem todas essas informações automatizadas dentro desse relatório, feitos de forma automaticamente só usando Python.

**[02:30]** E além disso, o que é mais legal ainda é que se eu simplesmente chegar aqui assim, nesse dicionário de configurações e mudar agora para, por exemplo, 03, então dados de março, é só rodar novamente, um pouquinho mais de alguns segundos ali, 2, 3 segundos, já rodou, já gerou o relatório de março, e estão aqui agora os valores de março. Mês de referência mudou, e os valores aqui, se vocês compararem com o arquivo anterior, também mudou, porque ele pegou só os dados de março. Então só essa pequena palhinha aqui já deve dar para vocês muita ideia do que vocês podem fazer com isso. Imagine se vocês tiverem, sei lá, 5 clientes diferentes, e cada um de vocês tem que fazer um relatório semanal de como está seguindo as vendas, como estão seguindo os anúncios, qualquer coisa desse tipo, vocês poderiam pegar um template, um layoutzinho desses para cada um dos clientes individualizado, e rodar esse mesmo script em cima dos dados de cada um dos clientes, e ele já vai gerar para vocês, sei lá, 10 relatórios de uma vez, 5 relatórios, dependendo da quantidade de clientes que vocês tiverem.

**[03:25]** Outras coisas que daria para fazer a partir daqui é fazer análises semanais, análises diárias, análises mensais, análises por um intervalo de tempo qualquer que vocês configuram também, através de algum parâmetro, ou até mesmo alguma comparação, né? Ah, eu quero comparar essa semana com a semana seguinte, ou com a semana anterior. Daria para fazer esse tipo de comparação também, usando esse tipo de automação. É claro que aqui eu estou só usando alguns dados simulados para apresentar a ideia para vocês, e entender como é que a gente gera esse relatório, mas eu quero que vocês já imaginem, ou até se vocês tiverem dados, já tentem usar com os dados de vocês, já tentem fazer as manipulações que são interessantes para vocês, porque aí vocês vão começar a ver realmente o poder que tem esse tipo de automação. E o que está acontecendo? Qual é a magia que está acontecendo aqui com esse projeto de baixo das pandas? Basicamente, o que está acontecendo é esse fluxo aqui, pessoal.

**[04:13]** Então, a gente começa com a planilha de Excel, a gente vai utilizar o OpenPixel, que é uma biblioteca que serve para ler a planilha de Excel para dentro do Pandas. Pandas, muitos de vocês talvez já conheçam, mas é a principal biblioteca de manipulação de dados dentro de Python. Então, essa é a parte que a gente vai fazer aqui de manipular os dados, ou seja, pegar aquela planilha grande com muitos dados em cada uma daquelas linhas e transformar no tipo de informação que a gente quer ter no relatório final. Em seguida, a gente vai transformar essas tabelas em HTML, em código HTML. Então, ela fica uma tabela que vocês conseguiriam visualizar, por exemplo, no navegador de vocês. E esse HTML vai entrar para dentro de um arquivo de template, contendo também uma estilização através de CSS. Isso tudo vai ser feito com a biblioteca Jinja 2. Se vocês já conhecem HTML e CSS, então beleza, vai facilitar para vocês.

**[04:59]** Mas se vocês não conhecem, não precisam se preocupar. Aqui a gente não vai abordar nenhum aprofundamento de HTML e CSS, a gente só vai abordar o essencial para vocês entenderem esses relatórios, entenderem como é que vocês podem utilizar esse HTML e CSS para customizar o relatório da forma como vocês quiserem. A partir daí, a gente vai utilizar um outro pacote chamado PDF Kit para gerar um arquivo PDF a partir do HTML estilizado. E por fim, para combinar aquele layout lá que estava naquele arquivo solto, a gente vai utilizar uma outra biblioteca que se chama PyPDF. A gente vai basicamente jogar aquele layout em cima do arquivo finalizado em PDF, que é gerado a partir do HTML. Então, no final, a gente vai utilizar essas bibliotecas aqui, OpenPixel, Pandas, Jinja 2, PDF Kit e PyPDF. Na próxima aula, eu já vou mostrar para vocês como é que a gente instala todas elas do zero.

**[05:47]** Tem algumas outras instalações que a gente tem que fazer ao longo desse projeto, são coisas simples, mas conforme forem acontecendo, eu vou passando com vocês também passo a passo. Então, vocês podem imaginar que esse projeto está estruturado em três grandes partes. A primeira delas é a manipulação de dados, a gente vai ler a tabela de Excel e gerar as tabelas que a gente quer ter no relatório. A segunda é transformar essas tabelas em HTML e estilizar. Então, toda essa parte de transformação, estilização, como é que fica as cores da tabela, como é que fica a fonte da tabela, tudo a gente vai fazer aqui. E por final, pegar esse conteúdo estilizado e gerar aquele PDF final renderizado com o layout por cima. Então, beleza, vamos já seguir para a primeira aula e começar com esse projeto.

---

[Processamento inicial da planilha Excel](../m01-introducao-e-processamento-de-dados/da37-m01-a02-processamento-inicial-da-planilha-excel.md) →
