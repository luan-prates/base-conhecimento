---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Análise de dados de obesidade mundial"
aula: 4
titulo: "Análise de dados da obesidade – pt2"
duracao: "09:49"
status: transcrita
conteudo_id: 1582
video_id: "1536a9b0-27da-40bf-9088-3a4128d5487e"
temas: []
---

# Análise de dados da obesidade – pt2

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Análise de dados de obesidade mundial](da08-m08-analise-de-dados-de-obesidade-mundial.md)

← [Análise de dados de obesidade – pt1](../m08-analise-de-dados-de-obesidade-mundial/da08-m08-a03-analise-de-dados-de-obesidade-pt1.md) · [GDP – pt1](../m09-analise-de-dados-de-pib-per-capita/da08-m09-a01-gdp-pt1.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Então, continuando aqui com a resolução do projeto, próxima pergunta, quais são os cinco países com a maior e a menor taxa de aumento nos índices de obesidade no período observado? Essa pergunta aqui é um pouquinho mais chatinha de ser respondida, porque a gente tem que definir o período inicial, definir o período final, encaixar as obesidades, verificar a taxa de aumento, ordenar e selecionar. Essa seria a estratégia. Então, tem alguns passos que a gente tem que fazer que complicam um pouco, mas nada muito complexo. O que eu optei por fazer a minha estratégia de resolução? Eu vou criar um DataFrame que eu vou chamar de DF-obesidade-start. Então, vai ser o início do período. A gente sabe que o primeiro índice é igual a 1975.

**[00:48]** Então, eu vou colocar aqui. Eu quero pegar a coluna, a DataFrame-obesidade apenas no ano de 1975. E, da mesma forma, eu vou colocar aqui um end, que ele vai ser igual a 2016. E o que eu faço com isso? Se eu executar essas células aqui, vocês vão ver que a gente tem essas informações. Porém, reparem que o nosso índice agora, para ambos, ele é um pouco inútil, porque ele não nos diz nada. A gente sabe que todo mundo aqui é 75. E a gente quer fazer um encaixe por país. A gente quer verificar, a gente quer escolher qual país tem a maior taxa de aumento. Então, faria muito mais sentido que a gente tivesse como índice, neste caso, os países. E a gente tem o valor de obesidade aqui para que depois o Pandas consiga encaixar países com países, utilizando, como sempre, o índex como ponto de conexão, e fazer os cálculos na obesidade.

**[01:42]** Então, para isso, eu vou vir aqui e vou definir como índex de ambos o país. Vou executar. E está feito. Para responder essa questão, eu poderia fazer com sexo masculino, sexo feminino, mas para simplificar, eu optei por fazer com ambos os sexos. Então, como é que a gente faz aqui? Eu vou chamar de dxdefobesidadeev, de evolution, para eu ver a evolução da obesidade. Eu vou escolher quando o sexo for igual a both sexes. For igual a both sexes. Vou pegar apenas a coluna obesidade. Eu vou tirar um pouquinho, vou dar um Ctrl-X para recortar aqui a obesidade, só para a gente ver a cara desse dado.

**[02:32]** Então, repare que a gente tem a obesidade de todos os países no ano final, aliás, por país. Eu vou voltar isso aqui. E eu vou fazer a mesma operação agora. Vou dar um menos, porque eu não vou dividir, eu tenho que dar um menos, porque os valores já estão em absoluto. Então, se eu fizesse dividir e menos um no final, eu estaria calculando o percentual de crescimento do percentual. Não passa dando sentido. Como é percentual, eu posso fazer simplesmente o menos. E aqui no final, eu vou selecionar o end, dar um Ctrl-D, colocar start e salvar. Então, eu tenho aqui as evoluções percentuais no período observado de todos os países. Aqui eu poderia ordenar primeiramente, dar um Sort Values.

**[03:22]** E no Sort Values, a gente tem alguns países que a gente não tem informação, ou de 75 ou de 2016. Então, eu vou jogar fora esses países, não me interessa. Vou colocar aqui um Drop Na. Então, ficamos com os países agora. E para ver os cinco primeiro, eu vou dar um Head, 5, para ver a cabeça, os países com menor evolução dessa taxa. E os países com maior evolução dessa taxa. Então, o primeiro país é Tuvalu. Se vocês colocarem no Google, é uma ilha, se não me engano, na Oceania, próxima a Oceania, que tem uma população bem pobre, é um país que tem um grande problema crônico, assim, de obesidade. Então, se eu pegar e visualizar o dado final, Tuvalu.

**[04:07]** Então, vamos colocar aqui, com o Ctrl, a gente vê o valor absoluto. Aqui, no caso, é índice. A gente tem um país que ambos os sexos possuem uma média de 51% da população obesa. É bem relevante. Então, é isso, está resolvido essa questão. Próxima questão. Quais os países com maior evolução dessa taxa? Então, a gente tem o Brasil, que tem uma população bem pobre, e o Brasil tem um país com maior evolução dessa taxa. Próxima questão. Quais os países com menores níveis percentuais de obesidade em 2015? Essa, como eu tinha comentado, é bem simples. Eu vou começar aqui definindo como sendo DF2015, como sendo DFobesidade, quando DFobesidade.index for igual a 2015.

**[05:00]** E, feito isso, eu vou colocar DFobesidade, quando DFobesidade for igual a DFobesidade.max. Então, eu vou pegar e vou escolher, dentro desse corte, qual que é o país, no caso, quando a obesidade dele for igual à obesidade máxima observada do período. Então, nesse caso, a gente ficou com o Nauru, onde a população feminina, no caso, 63% das mulheres do país podem ser consideradas obesas. Próxima pergunta. Qual a diferença média percentual de obesidade entre os sexos ao longo dos anos para o Brasil?

**[05:51]** Então, novamente, vamos criar aqui um data frame chamado Brasil. Eu vou definir ele baseado quando... Opa, fiz uma cópia errada aqui. Quando a obesidade, quando aqui, no caso, o country, for igual ao Brasil. E vamos começar a trabalhar com isso. Então, nesse caso aqui, a gente tem os dados do Brasil. Opa, Brasil, eles escrevem lá fora com o Z. Eu poderia colocar aqui com o Z. E, nesse caso, eu vou colocar que eu quero ver a diferença média percentual entre os sexos ao longo dos anos.

**[06:38]** Então, vamos fazer o seguinte, vamos ver. Para o sexo feminino, então vamos colocar e-mail. Vamos colocar menos o sexo masculino, no caso, o male. Ele vai fazer essa operação, aqui a gente teve um probleminha. Aqui a gente não pode fazer operações entre strings. Porque, no caso, eu preciso selecionar a obesidade antes. Senão ele estaria fazendo operações entre colunas que são strings e ele não consegue fazer essa operação de subtração. Então, a gente tem aqui os valores. Essa aqui é a resposta. A diferença média percentual entre a obesidade e os sexos para o Brasil. Para facilitar um pouco esse entendimento dos dados, eu poderia mostrar para vocês um gráfico.

**[07:23]** Então, eu coloquei tudo sobre parênteses. Vou colocar aqui um ponto plot. E vou executar. Então, está aqui. Então, a gente está vendo também que as mulheres no Brasil, ao longo desses últimos anos, acabaram se tornando mais obesas do que os homens, percentualmente. Isso aqui não diz nada se os homens cresceram, ou a sua obesidade, ou as mulheres. As mulheres reduziram menos do que os homens reduziram. Simplesmente diz que as mulheres percentualmente se tornaram mais obesas do que os homens. E aí, a última questão que a gente vai responder dessa primeira parte do nosso projeto, seria perguntando, você conseguiria plotar um gráfico mostrando a evolução da obesidade para ambos os sexos no mundo?

**[08:08]** Então, essa questão é relativamente simples, como é que a gente faria? Meu método aqui, ele vai ser pegar e selecionar sempre na coluna both sexes, que ele fala sobre para ambos os sexos. Então, vou descartar análises individuais de homens e mulheres. Vou fazer uma análise global. Vou fazer um plot dessa forma, bem simples. Então, vou começar aqui digitando o df both, que seria todos os sexos. Vou colocar com o nosso df obesity. Obesity. Quando ele, sexo, for igual a both sexes. Espero ter feito uma seleção apenas dos momentos onde a gente estava analisando dados de ambos os sexos.

**[09:01]** Então, está aqui. E aí, para isso agora, eu vou simplesmente fazer um grupamento por ano, de todos os países. Então, vou dar um group by na coluna year. Pegar o obesity. E vou fazer uma média. Uma média por ano. Vou descartar os outros colunas. E aqui eu tenho, ano a ano, como é que se comportou a obesidade. E vou dar um plot. E vou visualizar esse valor. Então, nesse caso aqui, a gente tem um crescimento bem constante. Até, de certa forma, um pouco exponencial da obesidade. Então, é isso. Está feita a nossa primeira parte do nosso projeto. Então, na próxima aula, a gente vai começar analisando dados de PIB per capita. Que seria a segunda parte do projeto. Um pouquinho mais complexo.

**[09:46]** Até mais.

---

← [Análise de dados de obesidade – pt1](../m08-analise-de-dados-de-obesidade-mundial/da08-m08-a03-analise-de-dados-de-obesidade-pt1.md) · [GDP – pt1](../m09-analise-de-dados-de-pib-per-capita/da08-m09-a01-gdp-pt1.md) →
