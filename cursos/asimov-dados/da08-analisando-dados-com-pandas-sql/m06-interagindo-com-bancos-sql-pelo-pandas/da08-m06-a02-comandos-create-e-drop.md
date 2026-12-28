---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Interagindo com bancos SQL pelo Pandas"
aula: 2
titulo: "Comandos CREATE e DROP"
duracao: "07:34"
status: transcrita
conteudo_id: 1600
video_id: "8554fc18-de70-4d92-a91e-b3cac2ab3f77"
temas: []
---

# Comandos CREATE e DROP

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Interagindo com bancos SQL pelo Pandas](da08-m06-interagindo-com-bancos-sql-pelo-pandas.md)

← [Inserindo dados em uma BD](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a01-inserindo-dados-em-uma-bd.md) · [INSERT](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a03-insert.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Agora eu quero apresentar para vocês alguns comandos SQL. A gente vai escrever código, entre aspas, SQL de fato, e também entender que código que foi executado lá na última aula, quando a gente usou esse tsu SQL do pandas. Então, para executar código SQL, eu vou partir de onde eu terminei na última aula, com essa conexão no meu banco de dados já criado. Aqui está a nossa tabela, eu vou fechar ela por enquanto, vou reduzir aqui. E o que eu vou fazer? Para poder executar código SQL, eu preciso criar o que eu chamo de um ponteiro na minha base de dados. É como se fosse um elemento aqui do Python, que ele vai navegar aqui dentro e vai permitir que a gente se comunique usando o Python, com o strings do Python, com o nosso banco de dados, usando a linguagem de comunicação SQL. A gente vai, de fato, fazer o Python conversar com essa base, usando SQL e vamos aprender SQL para isso.

**[00:48]** Como é que eu crio esse ponteiro? Eu pego minha variável de conexão aqui, que seria a minha engine de conexão, é o termo certo, e eu vou instanciar aqui o que eu chamo de um cursor, aqui com um R no final, cursor. Eu vou executar esse cursor, e é isso aqui que vai ser utilizado esse C para que a gente passe comandos lá para dentro. Para poder passar comandos SQL, eu vou ter que usar o método execute dele. E aqui dentro a gente vai usar código SQL. Então, vamos escrever agora o nosso primeiro código em SQL. O que eu vou fazer? Aqui, a nossa base anteriormente, a base já foi criada, quando a gente criou a engine aqui em cima, e uma tabela foi criada. Então, eu vou mostrar para vocês o primeiro código mais simples, a primeira instrução, que seria o create.

**[01:34]** Vocês vão ver que o SQL se parece muito com o inglês. Vocês dominam o inglês, ele é bem compreensível, o que a gente quer fazer com ele, porque é simplesmente uma frase que eu estou dizendo para o meu banco de dados. E os comandos em SQL, em geral, eles ficam todos em maiúsculo. Isso é algo muito importante de vocês lembrarem, porque tudo que for comando em SQL é maiúsculo, e vocês vão ter algumas variáveis ou outras coisas que não necessariamente precisam ficar em maiúsculo. Então, vamos começar aqui com o nosso objetivo, criar uma outra tabela qualquer para reproduzir o que o Pandas já fez na última aula. Então, eu vou criar uma tabela que eu chamo de produtos, e aqui eu vou dizer, create table, ou seja, eu peço para o meu banco de dados criar uma tabela, que é isso aqui. Aqui vai o nome da tabela, nesse caso, ela vai ser products, letra minúscula, e aqui eu preciso dizer para a minha base de dados qual é a formatação dessa tabela.

**[02:28]** Tem uma série de regras que vocês precisariam aprender, vocês poderiam setar para cada uma dessas tabelas, tipos, qual que é índice, que tipo de informações aceitariam ali. Reparem que o Pandas já fez grande parte disso para a gente, ele criou ali integer text. E como é que a gente criaria, por exemplo, uma tabela de produtos com informações, como, por exemplo, ID, nome, preço, eu abriria parênteses e eu colocaria todas as variáveis uma a uma aqui dentro. Então, vamos colocar product ID, vamos começar da forma mais simples, product name e price. Então, isso aqui já é um código SQL, bem simples, estou utilizando a notação create, e aqui eu criei a table, produto com esses campos. Se eu executar, ele diz que executou, só que se eu vim no meu conjunto de dados e atualizar, a gente já tem a informação aqui criada.

**[03:22]** Em alguns casos, vai ser importante que vocês utilizem o método commit para, de fato, executar essas transações. Esse aqui, se eu não me engano, não é o caso, que é connection, na verdade, a gente pega a conexão e não o nosso C e dá um commit. Nesse caso aqui, eu acho que não precisou, mas tem algumas operações que vão ser o caso. Então, aqui a gente já criou a nossa tabelinha produto, reparem que ela tem aqui certinho, um campo product ID, product name e price, e eles não têm os seus tipos definidos, ela existe, mas a gente não tem essa tipagem feita aqui dentro. Então, esse comando aqui foi, de fato, o que o Pandas fez lá dentro, só que ele também fez outras coisas, ele definiu os tipos dos dados e inseriu as informações uma atrás da outra, a gente vai ver isso aqui na próxima aula. Como é que eu faria agora para deletar essa tabela, se eu quisesse?

**[04:10]** Aqui eu poderia utilizar o comando drop, eu colocaria de novo aqui o C.execute, eu vou substituir esse nosso código SQL, eu vou criar um outro código, e aqui eu vou usar o comando drop, ele vai deletar a table products. Ao executar isso aqui, vamos ver se ele executa, ele executou automaticamente, a gente não está precisando do commit, tem algumas situações que precisam do commit, mas para ser sincero, eu não estou lembrando qual é, mas aqui ele já deletou a nossa base de dados também. E eu poderia, de fato, também deletar o meu data aqui. Ele executou, eu vou dar um atualizar, também deletou. Então, aqui a gente aprendeu como criar esses dados e como deletar essas informações. Como é que eu poderia pegar essa lógica aqui e definir tipagem para o meu create table?

**[04:59]** Eu viria aqui e eu precisaria enriquecer um pouco esse trecho aqui específico, que é no momento onde eu estou dizendo quais são os tipos dos dados. Então, o que eu vou fazer? Eu vou colocar um colchete por fora do Product ID e vou colocar algumas informações referentes a ele. Então, aqui é importante que vocês entendam que cada tipo de banco de dados vai ter a sua lógica de tipagem. O que eu vou passar aqui é referente ao SQLite, que é esse tipo de banco de dados que a gente está utilizando, mas nem sempre é essa lógica que SQL vai funcionar, ela vai ser peculiar para cada banco de dados e vocês vão precisar ver no banco de dados de vocês quais são os tipos aceitos. Esse curso aqui eu não vou entrar em todos os detalhes deles, porque eu acho que não faria sentido, tem muito banco de dados diferente, muito tipo de banco de dados e eu acho que uma simples consulta na documentação de cada um desses bancos vai orientar vocês de forma muito mais rápida do que eu aqui ficar passando todos eles.

**[05:55]** Quero que vocês só peguem a ideia da coisa, que na criação vocês podem setar o tipo deles. O que eu vou fazer? Eu vou dizer que ele é do tipo integer, ou seja, é um inteiro, esse Product ID, e eu vou colocar que ele é um primary key, ou seja, todo banco de dados precisa de um índice, entre aspas, que seria o índice do Pandas, aquela informação que fica na esquerda que diferencia todos os elementos. Eu disse agora que o meu Product ID é essa chave primária. Posso fazer aqui a mesma coisa com o Product Name e eu vou dizer para ele que ele é do tipo texto e eu vou pegar aqui no cantinho e botar colchetes em volta do price e eu vou dizer que o price é um integer também. Agora eu vou executar esse meu comando, atualizar o meu banco de dados aqui. Reparem agora que a informação tem algumas diferenças.

**[06:41]** Primeiro, primary key agora, que é o Product ID, ele está com uma chavezinha aqui do lado e eu tenho um integer setado, text e integer. Todas as informações que eu for colocar ali agora tem que respeitar essa tipagem. Por que a tipagem é importante? Porque o banco de dados no computador já vai prealocar um espaço em disco para guardar aquelas informações e quando a gente diz a priori qual é o tipo que espera, ele consegue dimensionar melhor o banco de dados. Se eu não digo para ele, ele tem que se preparar para tudo, ele vai alocar muito espaço ali dentro. Então esse tipo de coisa que faz com que a gente melhore a performance em termos de armazenamento de dados dentro dessa estrutura aqui. Então dessa aula é isso, a gente entendeu como criar tabelas no nosso banco de dados utilizando o Create Table, como definir tipagem ali dentro e até mesmo como deletar essas tabelas.

**[07:28]** Próxima aula a gente vai começar a inserir dados nos bancos de dados e explorar outros comandos.

---

← [Inserindo dados em uma BD](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a01-inserindo-dados-em-uma-bd.md) · [INSERT](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a03-insert.md) →
