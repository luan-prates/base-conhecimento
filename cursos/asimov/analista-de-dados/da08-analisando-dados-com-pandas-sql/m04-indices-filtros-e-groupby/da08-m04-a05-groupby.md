---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Índices filtros e groupby"
aula: 5
titulo: "Groupby"
duracao: "07:46"
status: transcrita
conteudo_id: 1659
video_id: "83063987-bf68-4172-be4e-cac390705d42"
temas: []
---

# Groupby

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Índices filtros e groupby](da08-m04-indices-filtros-e-groupby.md)

← [Tratamento de dados ausentes](../m04-indices-filtros-e-groupby/da08-m04-a04-tratamento-de-dados-ausentes.md) · [Quiz – Índices, filtros e groupby](../m04-indices-filtros-e-groupby/da08-m04-a06-quiz-indices-filtros-e-groupby.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Groupby. Esse foi o método que eu tanto utilizei para resolver aqueles problemas da primeira sessão. E aqui é uma forma que a gente tem de agrupar e fazer umas operações dependendo da função. É um método super útil, vem do SQL, para quem já teve contato. E o pandas, ele extrapolou e puxou isso muito bem. Vocês vão ver o poder que esse método, é um método que a gente vai avaliar que tem quando a gente trabalha com dados. Então, vou começar aqui puxando já algum conjunto de dados que eu já fiz. Podem copiar aí, eu mesmo copiei da apostila. Nada de mais, não é a parte mais importante desse curso. Vou criar um DataFrame, utilizando esse nosso conjunto e vou ver a cara dele. Então, eu coloquei aqui um conjunto com três colunas. Imaginem aqui que eu tenho três tipos de funcionários numa empresa. Um Júnior, Pleno e Sênior. São vendedores com seus nomes aqui, Jorge, Carlos, Roberta, Patrícia. E quanto eles venderam ao longo de uma data específica.

**[00:47]** É o tipo de problema bem simples, que a gente já pode começar a ter algumas perguntas aqui do tipo. Qual foi o total de venda que cada usuário teve? Qual foi o total de venda por categoria, por exemplo, por classe? Isso a gente facilmente poderia utilizar o GroupBy. Quando a gente tem DataFrames muito grandes, com muitas pessoas, com muitas aparições da mesma pessoa, muitas aparições da mesma classe, a gente precisaria de algum tipo de forma de fazer um agrupamento dessas informações. Dentro do Excel, isso aqui vai se assemelhar muito com o SomaC, ou ContaC, ou MédiaC. Todas as coisas que a gente de alguma forma agrupa e faz alguma operação, sempre que alguma condição for verificada. Então, imaginem vocês aqui. Vamos supor que eu queira responder uma pergunta. Qual das classes de vendedores, qual o nível de experiência aqui, definidos por Júnior, Pleno ou Sênior, como é que foi a média de venda de cada um deles?

**[01:37]** Para isso, eu utilizaria o método GroupBy, ou seja, eu estou pedindo para o Pandas fazer um agrupamento antes. E eu vou passar aqui a coluna Classe. Quando eu executo isso, eu tenho algo que não parece nada aqui. Eu tenho pandas.core.groupby.generic. É uma informação bem louca aqui. O Pandas agrupou isso aqui para a gente. Eu até poderia salvar isso aqui em alguma variável, porque essa operação aqui era um pouco custosa. Então, o GroupBy funciona como sendo uma sanfona. Primeiro ele agrupa, depois você aplica alguma operação e depois ele vai expandir, que é o que eu vou fazer agora. Então, eu vou definir uma variável aqui. Isso aqui não é útil. Vocês vão ver que a gente vai usar bastante sem essa variável, mas só para vocês terem uma certa calma e entenderem um pouco do conceito. Então, eu vou definir aqui uma variável que eu vou chamar de Grupo. Vou pegar essa variável Grupo, que tem essa cara louca, e eu vou dizer que eu quero um sum dos valores.

**[02:26]** E olha o que ele faz. Ele olha para os valores, agrupou aqui juniors tudo junto, pleno tudo junto, sênior tudo junto e deu um somatório. Só que ele retornou apenas a coluna Venda. E ele voltou com um somatório de quanto cada um desses nossos tipos de cargos de vendedores venderam durante esse período. Então, os juniors venderam R$320, o pleno venderam R$464 e o sênior venderam perto de R$600. E ele descartou essa última aqui, nome. Por quê? Porque a operação de soma não faz muito sentido quando a gente olha desse tipo. E eu poderia pegar esse nosso Grupo e também fazer a média. Ou seja, qual que é a média quando a gente agrupa os valores das classes nas vendas? E a resposta é aqui.

**[03:12]** Então, a gente também tem um crescimento entre os três. Reparem que eu fiz operações diferentes. Então, agrupar dessa forma, em geral, eu gosto de trabalhar fazendo direto. Eu venho aqui e faço dfgroupby.class.sum, como eu fiz no primeiro exercício. Mas se vocês perceberem que tem algum conjunto de dados muito grande e querem fazer vários tipos de extrapolações aqui dentro, às vezes faz sentido agrupar dessa forma. Eu também tenho algumas outras operações que eu poderia fazer. Eu poderia aplicar o Min. Qual foi o mínimo? Quem vendeu menos? Então, aqui eu estou basicamente mostrando a cara dura. Quem foram os piores de cada classe e quais poderiam ser os maiores de cada classe. E aqui ele até mostrou porque não é uma operação feita entre todos. Ele simplesmente é uma seleção. Ou seja, quem é o mínimo e quem é o máximo.

**[03:59]** Por isso que a coluna Nome apareceu. Então, está aqui. O vendedor de melhor venda dentre os Júniors é o Jorge. Inclusive, a Roberta, mesmo sendo plena, vendeu quase a mesma coisa do que a Vera. Mesmo a Vera sendo senha. Então, olha que interessante. Uma operação tão simples. Num DataFrame tão simples quanto esse, a gente já consegue tirar várias informações. Agora, vamos pegar o nosso conjunto de dados. Vamos dar uma brincadinha nele. Vamos supor que eu crie um conjunto de dados 2, que eu vou dizer que é igual ao nosso conjunto de dados 1. Então, eu tenho aqui DF2. Eu tenho aqui o nosso DF, normalmente. Só que eu vou alterar as vendas aqui do nosso conjunto de dados 2 para uma lista que eu vou simplesmente chutar alguns valores aqui. 150, 430, 190, 230, 410, 155, por exemplo.

**[04:51]** Eu salvei esse valor aqui e agora eu tenho o nosso DF1 e o nosso DF2. Primeira coisa que eu tenho que chamar a atenção de vocês, que eu esqueci, na verdade, mas é que ela é bem importante. Olhem um detalhe que eu fiz. Eu disse que meu DF2 e que meu DF1 são iguais. E quando eu defini essa variável e alterei os valores aqui no final, eu alterei também do DF1. No Python isso acontece porque ele criou o que a gente chama de um ponteiro. Ele não está criando, na verdade, uma variável nova. Ele está simplesmente associando com a original. E qualquer alteração que a gente faz aqui, automaticamente ele altera aqui. Então, para eu ter valores diferentes, como era o meu exercício, eu vou subir, vou redefinir a variável DF1 e no momento que eu for fazer o DF2 igual ao DF1, eu só vou reexecutar para ver se os valores voltaram.

**[05:42]** Eu acho que eu voltei demais. É aqui que eu tinha que ter voltado. Agora vamos voltar. Se eu executar o meu DF, peraí que eu errei. Aqui. Se eu executar o meu DF, a gente tem ele resetado. Para que eu tenha um valor DF2 independente, eu vou utilizar o método .copy. E para que eu quero fazer isso? Porque agora sim, eu alterei o meu DF e o meu DF2. Então, eles têm valores diferentes. Eu vou dar um pequeno spoiler. Eu vou criar o que eu chamo de um DF3, que ele vai ser igual a uma função do Pandas que a gente vai explorar com mais calma nas próximas aulas, chamada concat. Vamos colocar aqui DF1 e DF2. E agora eu teria um DF3, que é um somatório de duas observações de vendas do Júnior, por exemplo.

**[06:28]** Aliás, do Jorge, que é o Júnior, do Carlos. Poderiam ser mesas diferentes. E aqui eu quero apresentar um pouquinho mais complexo algumas análises em relação ao GroupBy. No GroupBy, vocês devem ter percebido, aqui é GroupBy, vocês devem ter percebido que aqui eu estou fazendo seleção em uma coluna só. Porém, eu poderia fazer em múltiplas colunas. Eu posso colocar classe e nome. Nesse caso, faz sentido. Eu tenho duas ocorrências de classe do Júnior, por exemplo. Então, eu quero fazer todas as agrupações do Júnior aqui e eu poderia dar um .sum. E olha o resultado. Agora a gente voltou com uma operação feita em dois índices. Isso foi feito utilizando essa lista quando a gente passa dentro do GroupBy. Então, isso aqui é uma das formas que, em geral, a gente costuma encontrar na prática de trabalhar com índices múltiplos, que é utilizando um GroupBy passando por lista.

**[07:17]** Então, no GroupBy, a gente agrupa normalmente por um elemento só, mas a gente pode agrupar por um, dois, três, por quantos a gente quiser. Então, eu espero que a ideia do GroupBy tenha ficado clara. Se não ficou, eu acredito que ele vai acabar ficando, quando vocês praticarem e tentarem fazer aquilo que eu sugeri de responder alguns exercícios e praticar, pegar um conjunto de dados, levantar uma série de perguntas e tentarem usar as ferramentas que eu apliquei aqui na prática ou quando virem as sessões de projetos mais para frente.

---

← [Tratamento de dados ausentes](../m04-indices-filtros-e-groupby/da08-m04-a04-tratamento-de-dados-ausentes.md) · [Quiz – Índices, filtros e groupby](../m04-indices-filtros-e-groupby/da08-m04-a06-quiz-indices-filtros-e-groupby.md) →
