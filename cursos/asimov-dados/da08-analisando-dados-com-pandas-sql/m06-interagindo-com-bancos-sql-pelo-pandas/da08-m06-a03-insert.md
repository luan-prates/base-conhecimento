---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Interagindo com bancos SQL pelo Pandas"
aula: 3
titulo: "INSERT"
duracao: "07:40"
status: transcrita
conteudo_id: 1599
video_id: "40ccd77f-d258-469f-a7ef-a24aabbc0b03"
temas: []
---

# INSERT

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Interagindo com bancos SQL pelo Pandas](da08-m06-interagindo-com-bancos-sql-pelo-pandas.md)

← [Comandos CREATE e DROP](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a02-comandos-create-e-drop.md) · [SELECT, FROM e WHERE](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a04-select-from-e-where.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Na última aula, aprendemos dois comandos básicos do SQL, que seriam o create e o drop. Nessa aula, vou ensinar vocês a como inserir dados dentro de uma tabela, de um banco de dados, e como o pandas faz isso utilizando o tool SQL dele. Então, para isso, eu vou, de novo, copiar esse nosso C.execute, nosso cursor aqui, só vou colocar uma divisão dizendo que a gente vai trabalhar com insert e vou deletar essa query SQL. Esse é o nome que leva para esses códigos, são queries do SQL. E agora, eu vou trabalhar com o insert. O que o insert vai fazer? Ele vai inserir alguma informação em uma tabela já existente. Como a gente faz isso? Eu vou colocar o insert e eu preciso colocar o into, ou seja, inserir dentro de, na. E eu quero inserir na tabela...

**[00:46]** Vamos começar aqui com essa tabela products. Vamos colocar aqui o products. Então, eu quero inserir na tabela products. Lembrem-se, isso aqui é bem parecido com o inglês, esses comandos. Tem uma sintaxe básica que vocês têm que seguir, mas a lógica é muito falada. Insirir na tabela tal e o que eu vou inserir? Vou colocar os nossos campos já existentes aqui. E eu vou fazer uma pequena coisinha. Eu vou substituir essa aspa aqui por três aspas. Isso vai permitir que eu dê um enter e trabalhe com o texto em várias linhas, sem ter problema de quebrar essas informações. Eu acho que uma linha só não funciona. O Python não compreende. Agora, se tu põe três aspinhas, ele entende que é uma string contendo várias linhas. Só para ficar um pouco mais legível aqui.

**[01:32]** E aqui eu vou colocar os valores que eu vou inserir. Eu quero inserir estes values aqui. E aqui eu preciso seguir uma estrutura muito semelhante com uma dupla do Python, ou seja, a gente abre uma aspa e coloca os valores. Eu vou dizer um por um o que eu quero que insira aqui dentro. Então, o primeiro deles é o product ID. Vamos colocar o ID 1. Segundo, eu tenho o product name. Então, eu vou colocar uma aspa para dizer que é uma string. Vamos colocar aqui que é um computer. E o price. O price é um inteiro. Vamos colocar 200. Aliás, 800. É um computador que vale 800. Vamos colocar outros três produtos. Esse segundo aqui vai ser o 2. Vamos colocar o printer. Ela custa 200. E eu vou colocar um outro elemento aqui que seria o 3, que seria um tablet.

**[02:21]** Ele custa 300. Essa aqui é a nossa lógica básica para inserir dados dentro de uma tabela, que já existe. É importante que ela já tenha sido criada previamente utilizando o create table. Insert into products. Aqui eu passo entre parênteses as colunas dos meus dados e os valores correspondentes. Eu passo no formato de dupla separado por vírgula. Ao executar isso aqui, espero que não tenha nenhum problema. Não deu. Agora eu vou vir aqui, vou atualizar. Nada apareceu. Por quê? Porque o dado está dentro da tabela. Então, eu vou ter que clicar com o botão direito, dar um show table e eu vou visualizar o que foi aqui dentro. Aqui nada apareceu. Então, eu vou ver se esse é o caso onde a gente precisa dar um commit. Eu acho que é. Então, eu executei o commit.

**[03:07]** Vamos voltar aqui, atualizar a minha base. Vou dar um show table. E agora sim, o commit fez com que, de fato, a gente gravasse as informações na base. Então, pelo visto, o drop e o create não são necessários se a gente dar o commit. Agora, esse insert aqui é. E aqui a gente já tem essa informação feita à mão. Aqui nesse caso foi um pouco difícil. Eu tive que montar essa query no formato de string. Tive que montar uma string. Não é uma coisa muito comum da gente fazer com Python. Imagina se eu tivesse estruturas de outros formatos que eu peguei da internet ou outras bases de dados, algum arquivo do computador ou alguma base de dados do Panas e eu tenho que traduzir ela para um formato de string para encaixar aqui, para poder inserir desse jeito. Então, não é uma boa prática a gente trabalhar com inserts dessa forma. Por isso que eu gosto de utilizar o Panas para fazer isso. Como que o Panas faria? Eu vou criar de novo a nossa base anterior, que aqui ele criou uma tabela chamada o data.

**[03:58]** Eu vou só rodar essa linha de código aqui. Opa, aqui eu tenho que selecionar o interativo. Eu vou rodar essa linha de código. Aqui ele está dizendo que a tabela data já existe. A gente tem ela. Vamos ver aqui. Ela já existe aqui. Beleza. Então, já tenho ela criada. Agora, o que eu vou fazer? Imaginem que eu tenha um dfdata2, que vai ser igual ao meu dfdata, só que eu vou fazer uma bagunça nesses dados aqui. Eu vou pegar todos eles de trás para frente, só que eu vou pegar de trás para frente de dois em dois. Então, para isso eu uso 2.2.-2. Então, eu gerei um dado qualquer aqui e eu quero inserir esse novo dado aqui, começando em 200 até o B, que no final é invertido, na nossa base que já existe.

**[04:43]** Para isso, eu vou colocar o meu dfdata2 aqui, .2 SQL, eu vou fazer uma exportação para uma base SQL. Vou dizer que a tabela que eu vou escrever é o data. A engine de conexão é o meu connection aqui. Essa engine de conexão é sempre muito importante para ele se orientar em que base ele vai fazer essa escrita. E aqui eu vou utilizar um parâmetro chamado if exists. O que acontece se ele já encontrar esse valor? E eu quero que ele dê um apendo. Por padrão, ele retorna um erro se essa tabela já existe. Eu tenho três possibilidades nesse if exists. E para ver isso, eu posso colocar o cursor aqui em cima do 2.2 SQL. Vocês vão reparar que ele tem aqui um if exists, que seriam os parâmetros dessa função que a gente está trabalhando. Ela pede uma string. If exists tem que ser uma string.

**[05:31]** E aqui embaixo a gente tem a explicação do que é. E aqui ele diz que o if exists tem algumas possibilidades, fail, replace e append. O padrão é o fail e ele explica como ele vai se comportar caso a tabela já exista. Ele está perguntando se a tabela existe. Nesse caso, existe. Se a tabela já existiu, ele pode fazer três coisas. Ou ele retorna um erro, ou ele substitui, se eu passar a string replace, ou ele vai inserir os valores abaixo da tabela, que é o que eu estou fazendo. Eu estou inserindo esses valores aqui embaixo da tabela, que seria a lógica do insert. Se eu não ponho nada, ele vai agir como sendo um create. Se eu colocar um replace, ele vai agir como sendo um update, que o update é um comando que a gente vai ver depois no Pandas, e o append, ele vai se comportar como sendo um insert.

**[06:18]** Vamos ver isso aqui na prática? Então, eu vou fechar a minha query SQL aqui, vou atualizar ela e vou ler ela de novo. Então, o meu banco de dados aqui tem de 1 a 5, mostrando 50 valores, tem 205 entradas, sendo que o último valor é do índice 200. E eu vou dar um append aqui. Aliás, eu dei um append aqui. Ele executou o meu append aqui. Agora eu vou fechar de novo. Isso aqui não é muito produtivo, mas é só para fins didáticos, tá, galera? Vou mostrar agora, e reparem que agora a gente tem sete entradas aqui, sete páginas, sendo que a partir do 200, a gente tem a repetição aqui, 200, eles vão invertidos. Isso aqui, a gente ficar repetindo valores, o índice ter valores repetidos, não é uma boa prática. Eu não sugiro que vocês façam isso. Isso aqui foi só para mostrar como é que o insert funciona.

**[07:06]** Eu deveria manipular esses dados melhor aqui, mas eu fiz o que eu tinha que fazer. Eu inseri valores em uma tabela já existente. É assim que a gente faz. É utilizando o if exists, utilizando esse toSql. E qual que é a vantagem? A gente não precisou escrever um código em SQL aqui, ele já fez isso para a gente automaticamente. E a lógica é muito mais fácil, não precisei ter que decodificar essa informação em velas, trabalhar por strings. É por isso que eu gosto de utilizar o pandas para esse caso aqui. Tem casos que vai fazer sentido vocês usarem dessa forma, tem casos que não. O insert é uma que eu gosto de utilizar com o pandas. Na próxima aula, a gente vai entender como ler informações da minha base de dados.

---

← [Comandos CREATE e DROP](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a02-comandos-create-e-drop.md) · [SELECT, FROM e WHERE](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a04-select-from-e-where.md) →
