---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Onboarding"
aula: 2
titulo: "O que são SQL e Pandas"
duracao: "05:15"
status: transcrita
conteudo_id: 1620
video_id: "451192d6-dee1-4bba-a932-3cbf766f8dff"
temas: []
---

# O que são SQL e Pandas

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Onboarding](da08-m01-onboarding.md)

← [Apresentação do Curso](../m01-onboarding/da08-m01-a01-apresentacao-do-curso.md) · [SQL x Pandas](../m01-onboarding/da08-m01-a03-sql-x-pandas.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Pessoal, antes de eu entrar, de fato, nas explicações do SQL e do pandas, eu preciso que todos vocês compreendam alguns conceitos mais básicos para que a gente consiga responder essas perguntas com clareza. Então, nessa aula, eu vou tentar explicar para vocês o que é o SQL e o que é pandas. O que a gente vai fazer com SQL, o que a gente vai fazer com pandas, como o mercado utiliza o SQL, como vocês vão ver isso na prática e como eu e minha equipe sempre utilizamos o pandas para resolver a maior parte dos problemas que o SQL também resolve e por que eu acho que o pandas é uma ferramenta tão importante e tão forte que pouca gente domina, pouca gente conhece, na verdade. Então, para poder responder todas essas questões, eu preciso que vocês compreendam o que é um banco de dados.

**[00:45]** Eu vou representar pela forma BD. Banco de dados, de forma bem simplificada, é como se fosse um arquivo no nosso computador que vai guardar informações. Por isso que eu levo o nome de banco de dados. Dentro dele, a gente tem dados. Existem muitas formas de a gente armazenar dados no computador para diversos motivos, mas a forma que mais se popularizou ao longo dos tempos é o que a gente chama de banco de dados relacionais. Então, os bancos de dados relacionais, ele contém um tipo de estrutura de informação dentro dele que tem uma relação bem estruturada. E é aqui que o SQL vai agir e eu já explico como. Em geral, esses bancos de dados, a gente tem uma série de tecnologias, talvez vocês já tenham ouvido falar de algumas. PostgreSQL, MySQL, Oracle e assim por diante.

**[01:32]** Tem centenas de tecnologias semelhantes a essa. E, em geral, dentro desses arquivos, um banco de dados contém uma série de tabelas. Ele pode ter quantas tabelas ele quiser. E são nessas tabelas que, de fato, a informação é armazenada. Eu quero que vocês pensem essas tabelas como sendo arquivos em Excel. Então, eu vim aqui para o computador e abri um arquivinho .csv no meu VS Code. Vocês poderiam abrir no Excel de vocês. E aqui a gente tem uma tabela. O que a tabela tem como propriedades? Elas têm as colunas. Em geral, os dados têm um tipo de informação que está armazenado igual nas colunas de cada um deles. Essa tabela aqui é genérica, ela não quer dizer nada em específico. E cada linha é uma entrada.

**[02:18]** Então, a gente poderia fazer a partir dela algumas interpretações. Por exemplo, vamos supor que eu queira criar um banco de dados que vai guardar informações de pessoas cadastradas na minha loja. Se eu fosse representar isso aqui em um formato tabela, cada uma dessas colunas poderia representar um tipo de informação para o usuário, para o cliente, no caso. Aqui eu poderia ter o nome, aqui eu poderia ter a idade, aqui eu poderia ter o e-mail, na coluna B aqui. Poderia ter a renda da pessoa, poderia ter a quantidade de vezes que a pessoa comprou. E cada linha representaria um cliente. Eu teria todas as informações relacionadas de forma igual. É por isso que eu levo o termo relacional, porque todos eles contêm as mesmas informações e estruturado de uma forma bem organizada.

**[03:04]** Então, essa estrutura de dados é muito comum. Esse conceito aqui vai aparecer muitas vezes, independente das tabelas ou dos bancos de dados que vocês forem utilizar. E o SQL é uma linguagem, a gente não pode chamar de linguagem de programação, ela é uma linguagem de consulta, vamos dizer assim. O termo SQL significa Structured Query Language. Então, seria uma linguagem de query, ou seja, de buscas de informações em bancos de dados estruturados. Então, o que diferencia isso de uma linguagem de programação? A gente não consegue construir software com isso, não conseguiria construir lógicas, não conseguia colocar inteligência aqui dentro.

**[03:52]** A única coisa que essa linguagem tem como potencialidade é que a gente tem, a partir dela, uma forma estruturada de conversar com o banco de dados e pedir informações de volta. Então, a gente manda para um banco de dados comandos SQL e a gente retorna com os dados que a gente pediu. Então, é isso que é o SQL. É uma linguagem especificamente utilizada para consultar bancos de dados relacionais. E onde é que entra o Pandas aqui? O Pandas é uma biblioteca dentro do Python que ele vai receber esses dados e aí conseguir fazer o que a gente quiser a partir daqui. Então, eu consigo processar os dados, reorganizar, criar lógicas, colocar dentro das minhas aplicações, colocar dentro de dashboards, aplicativos, fazer perguntas para ele, manipular esses dados, eu consigo fazer o que eu quiser.

**[04:46]** E eu consigo, inclusive, utilizar o SQL dentro do Pandas para poder puxar as informações para dentro do Pandas e o Pandas consegue até salvar esses dados de forma diferente. Vamos supor que eu teria, por exemplo, um banco de dados lá no meu computador, eu poderia puxar as informações para o Pandas com SQL e eu conseguiria manipular essas informações e depois devolver essa informação para o meu banco de dados SQL ou utilizar em alguma outra aplicação do Python no futuro. Então, essa é a principal diferença das duas que eu vou explorar um pouquinho mais na próxima aula.

---

← [Apresentação do Curso](../m01-onboarding/da08-m01-a01-apresentacao-do-curso.md) · [SQL x Pandas](../m01-onboarding/da08-m01-a03-sql-x-pandas.md) →
