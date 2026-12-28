---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Interagindo com bancos SQL pelo Pandas"
aula: 4
titulo: "SELECT, FROM e WHERE"
duracao: "08:21"
status: transcrita
conteudo_id: 1598
video_id: "6bcf69a6-70f5-4132-b0d4-4e4a7001ee9b"
temas: []
---

# SELECT, FROM e WHERE

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Interagindo com bancos SQL pelo Pandas](da08-m06-interagindo-com-bancos-sql-pelo-pandas.md)

← [INSERT](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a03-insert.md) · [UPDATE e DELETE](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a05-update-e-delete.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Próximo comando que a gente vai trabalhar é um bem popular, e aqui eu também vou introduzir a vocês algumas lógicas que a gente pode utilizar no SQL. Então, o comando aqui é o SELECT. A gente vai selecionar dados que existem em alguma base. Então, para isso, eu vou pegar de novo o nosso C.EXECUTE, vou deletar tudo o que eu coloquei aqui dentro e vou escrever umas lógicas do zero. Eu vou substituir essas três aspas aqui por um padrão. O nosso objetivo vai ser ler todas as informações que existem dentro de uma base qualquer. Só quero fazer uma coisa antes. Eu não gosto muito de ter em uma base de dados índices com informações repetidas. Eu acho que não funciona muito bem, não é uma boa prática. O índice, em geral, é para poder segregar os dados e ter um identificador único.

**[00:46]** Outras informações que se repitam, agora o índice não. Vou deletar essa tabela aqui e vou reiniciar ela com aqueles dados que tinham índices únicos. De novo, venho aqui em cima, vou dar um DROP TABLE aqui. Eu vou dar um toSql de novo aqui dentro. Então, vou carregar o meu dado, ler essa minha informação e agora eu tenho colunas de novo com índices únicos. Feito isso, vamos continuar. Como é que eu faria para ler informações do meu banco? Eu vou utilizar aqui o comando SELECT. Ele vai selecionar valores de algum banco de dados. E o SELECT sempre vem junto de um FROM. No SELECT, eu preciso passar o que eu quero selecionar. Quando eu digo o que eu quero selecionar, eu estou dizendo quais são as colunas de uma tabela que eu quero voltar na minha seleção.

**[01:35]** Eu poderia fazer uma lista contendo, eu quero a coluna A, eu quero a coluna B, eu quero a coluna C e assim por diante. Mas tem uma forma mais fácil de eu puxar tudo, simplesmente colocando um asterisco. Eu vou dizer, eu quero selecionar tudo que existe em uma tabela e eu tenho que dizer FROM, ou seja, de qual tabela. E aqui eu vou colocar a tabela de A. Isso aqui já é um comando que vai permitir que a gente faça uma leitura. No meu cursor, eu tenho algumas operações que seriam interessantes aqui, que seria o FET1 ou FETO. Eu vou trabalhar com FET1 e FETO, vou mostrar para vocês o que ele faz. Aqui ele vai pegar o resultado dessa query que eu executei e vai mostrar para vocês apenas a primeira execução. Querem ver? Eu executo aqui. Reparem que agora a gente tem uma tupla contendo exatamente a primeira execução.

**[02:24]** Vamos checar. Vou dar um show table aqui. E aqui eu tenho essa informação. B, timestamp, A, B, C, ela está toda aqui. Eu também poderia pegar isso aqui e digitar um FETALL. E aqui eu executaria, ele retornaria uma lista de tuplas. Reparem, eu tenho um colchete por fora, então isso aqui é uma lista. Depois eu tenho um parênteses que separa cada um dos elementos. Então, cada um deles é uma tupla com os seus valores associados aqui. E esse FETALL retorna tudo. E eu poderia, inclusive, pegar uma variável DF e definir como sendo um pd.dataframe, instanciar o dataframe e aqui dentro eu passo um C.FETALL. Vou fazer essa leitura e já salvar no meu banco de dados, na minha tabela aqui em pandas.

**[03:12]** Só que uma coisa curiosa é que a gente executa a query, ele mostra tudo para a gente e depois não mostra mais nada. Poderia executar de novo aqui, o resultado é vazio. Por quê? Como se ele lesse e uma vez que ele dá o FETALL, ele apresenta para a gente e deleta. Então, eu vou garantir que eu fiz a leitura aqui e vou gastar, entre aspas, o FETALL dentro da execução do meu dataframe. E aqui eu executo e eu tenho meus dados organizados. Detalhe importante aqui, pessoal, é que olhem o que ele fez. Ele não entendeu as colunas. Ele colocou colunas com nomes arbitrários aqui, eu precisaria fazer uma outra lógica para poder puxar quais são as colunas desse dado e usar na instanciação do dataframe. Então, isso aqui, essa linha 40, não é uma boa prática. Eu não sugiro fazer assim. Já vou mostrar como é que vocês podem fazer dentro do pandas essas leituras de dados.

**[04:02]** Mas antes de mostrar o pandas, eu queria explorar um pouquinho mais a QuerySelect e mostrar algumas lógicas de filtros que podem ser feitos utilizando ele. Então, vamos pegar o nosso conjunto de dados aqui. Vamos supor que a gente queira puxar todas as informações, só que eu quero apenas quando a coluna A for maior que 200. Reparem que a gente tem algumas informações aqui, 217, 213, só que eu não quero pegar ela quando ela for menor do que 200. Eu quero só quando for maior que 200. Como é que eu faço isso? Eu executo ela normalmente aqui, select tudo, quero puxar todas as colunas da minha tabela data e aqui eu vou usar a primeira instrução de filtro do SQL e vai ser uma das poucas que eu vou apresentar para vocês, porque, como eu comentei anteriormente, essas operações mais complexas, groupBy, orderBy, uma série de outras, eu não vou discutir tanto com o SQL, prefiro fazê-las no pandas.

**[04:54]** Então, aqui eu vou passar um filtro que eu vou dizer, eu quero puxar todos os dados, sempre que, seria como se fosse um quando, um onde, na verdade. Então, seria onde a minha coluna A for maior do que 200. Então, aqui ele já faz um filtro para a gente automaticamente. Eu executei isso aqui, aqui embaixo, e eu vou dar um fetchAll, eu vou fazer, na verdade, aquela definição do meu DF aqui de novo, e vocês vão ver que o resultado do DF só tem valores na coluna 2 aqui, que seria a minha coluna A, com valores maiores que 200. Então, esse é um dos primeiros filtros que a gente pode fazer com o SQL. Esse filtro aqui também poderia ser modificado, poderia fazer um filtro condicional, poderia colocar ou AND, ou OR, que no SQL é AND e OR.

**[05:45]** Vou botar quando o A for maior que 200 e o B for maior que 100, por exemplo. Então, ao executar isso aqui e rodar essa linha de código de novo, aqui embaixo, eu teria esse segundo filtro sendo feito, garantindo que o A e o B são maiores que 200. Então, é assim que a gente faz filtros em uma leitura, é assim que a gente lê dados de uma base como essas. E, claro, a última coisa, eu poderia selecionar apenas algumas colunas em específico. Vou pegar só a coluna A, B e C dessa minha query, apenas quando ele cumprir essas condições aqui. Então, eu executaria esse comando aqui, daria o meu fetchAll, e reparem que agora a gente tem menos colunas aqui. Como é que a gente faz isso dentro do Pandas?

**[06:30]** Aqui no Pandas, eu vou definir, vamos supor aqui uma string que eu vou chamar de query e eu vou começar com ela bem simples. Depois eu vou colocando essas complexidades, vocês vão ver que a lógica é bem simples. Definir essa variável aqui, query, ela é o SELECT TUDO FROM DATA dessa tabela, e eu vou colocar que o meu DF vai ser igual a PD.READSql. E aqui eu passo a query, ou seja, essa string, eu poderia colocar a string de cara aqui. E a variável de conexão, a engine de conexão, é a de sempre, a connection. Ao executar isso aqui, olha que legal, a gente tem o nosso dado lido, ele até voltou com as colunas aqui. O único problema é que o índice não foi definido certinho, mas isso a gente consegue resolver colocando indexCall como sendo indexName, que a gente sabe que é o nome na tabela contendo as informações do índice.

**[07:26]** Então, ao executar isso aqui, a gente tem agora o nosso conjunto de dados carregado perfeitamente no Pandas e já organizado, sem que a gente tenha que fazer uma lógica adicional para setar as colunas aqui em cima. E aqui, é claro, vocês entenderam o conceito, eu poderia colocar outras queries mais complexas dentro de uma leitura de dados de um READSql aqui, e poderia fazer exatamente essa mesma leitura aqui. Eu quero selecionar apenas as colunas A, B e C. Nesse caso, eu não vou ter o indexCall, eu acho, vamos ver. É, ele não tem o indexName, então eu vou deletar o indexName. Vou executar isso aqui, e agora eu tenho apenas o A, B e o C com o índice arbitrário aqui no canto. Então, é isso. Esse é o comando SELECT. Reparem que ele é bem simples. Aqui a gente foi apresentado o SELECT, a WHERE, a como selecionar colunas na minha leitura, o FROM, que eu especifico a tabela, e como que o SQL conversou com o Pandas para poder fazer essas leituras.

---

← [INSERT](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a03-insert.md) · [UPDATE e DELETE](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a05-update-e-delete.md) →
