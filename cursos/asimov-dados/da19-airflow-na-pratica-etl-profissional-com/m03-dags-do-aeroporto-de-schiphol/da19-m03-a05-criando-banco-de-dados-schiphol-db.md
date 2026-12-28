---
tipo: aula
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "DAGS do Aeroporto de Schiphol"
aula: 5
titulo: "Criando Banco de Dados: Schiphol_DB"
duracao: "13:32"
status: transcrita
conteudo_id: 69812
video_id: "674a8bfe-499d-47e7-bf5d-097c9af420c8"
temas: []
---

# Criando Banco de Dados: Schiphol_DB

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [DAGS do Aeroporto de Schiphol](da19-m03-dags-do-aeroporto-de-schiphol.md)

← [Instalação do DBeaver](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a04-instalacao-do-dbeaver.md) · [AircraftTypes: Criando Tabela](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a06-aircrafttypes-criando-tabela.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula. A gente já consegue fazer a extração e transformação desse endpoint do aeroporto de Skipool. Você está vendo que em termos de código é pouca coisa. A gente só teve que ter uma rotina de transformação e algo para paginação. A gente já viu essa rotina de paginação. Mas o HTTP Operator está fazendo uma partida mágica para a gente controlar a lógica. Só que a gente precisa salvar agora. Então eu queria dedicar essa aula a criação da base de dados. Então vamos lá. Vamos primeiro sair do DevContainer e reabrir a pasta localmente. E eu vou querer ver o Docker Compose. E vamos começar a observar o Docker Compose a partir dessa aula.

**[00:49]** Então o primeiro serviço que eu queria mostrar são os serviços auxiliares com o Postgres. O que o Postgres faz? Ele utiliza um usuário Airflow com um password Airflow. Então é tudo Airflow porque está tudo padronizado. E tem um banco de dados chamado Airflow que é criado. Que controla todos os metadados do Airflow. Todas as DAGs são salvas. As execuções, os logs e por aí vai. E tudo é salvo num volume. Então está aqui. Primeiro quando você vai utilizar o Docker Compose, você diz Services e o nome do serviço. Qual a imagem que ele está usando lá no Docker Hub. A imagem do Postgres. Hostname é opcional.

**[01:34]** Eu fiz isso porque em testes eu loguei dentro desse container e eu queria que aparecesse o hostname como Postgres. Aqui tem as variáveis de ambiente necessárias para criar o banco de dados. Eu estou expondo a porta 5 4 3 2 que está dentro do container para a porta 5 4 3 2 que está fora do container. E estou associando a esse volume esse diretório que é exatamente onde o Postgres salva os dados. Esse health check é uma coisa que é opcional, mas é um comando do Postgres que vai ser executado no intervalo de 10 segundos. No máximo 5 vezes a cada 5 segundos. A partir dos 5 segundos, melhor dizendo.

**[02:21]** Então a cada 10 segundos, 5 vezes, a partir dos 5 segundos, ele vai verificar se o Postgres foi levantado. Se o serviço está saudável, que é chamado. E aqui está dizendo que sempre reinicie. Se você parar esse serviço, ele sempre reinicia. Se der algum problema, ele sempre reinicia. E esse volume está sendo colocado aonde? A regra para montar esse volume, em vez de você colocar na linha de comando como a gente fazia lá com somente o Docker, eu posso colocar um volume lá embaixo em volumes e declará-lo aqui. Quando você levantar o serviço com o Docker Compose Up, ele vai verificar esse volume e onde deve montá-lo de acordo com alguma regra. No caso, a regra está sendo definida aqui no Postgres, no serviço Postgres, que é bem aqui.

**[03:10]** Aí está aqui a regra do volume. Está sendo salvo dentro desse volume esse diretório aqui. Então, no caso, o sistema faz isso tudo para você. Você faz a definição do serviço e aí quando você faz Docker Compose Up, ele vai levantar todos os serviços. E existe uma certa dependência também, porque tem alguns serviços que podem depender desse daqui. Vamos ver aqui se aparece algum que depende dele. Acho que nenhum depende diretamente desse serviço em si. Deixa eu colocar aqui. Postgres. Não, acho que nenhum depende dele totalmente não para levantar. Mas existem sistemas de dependência também. A gente vai ver. Tem outro serviço que depende um do outro aqui.

**[03:59]** Bom, esse foi o primeiro serviço. Isso significa que quando eu executar o Docker Compose Up, eu tenho um Postgres executando na porta 5, 4, 3, 2, localmente dentro do container e localmente também. Então, isso significa que eu devo poder acessá-lo. Então, para isso, eu vou usar o Debiver, o Debiver CE, Community Edition. Fechar isso aqui, fechar. E eu vou fazer uma conexão de banco de dados. É aqui em Database, New Database Connection. Aí você procura aqui Postgres SQL Next. Aí alocar o host na porta 5, 4, 3, 2. Era isso? 5, 4, 3, 2. Está padrão. Database Postgres. Acho que Database vai ser Airflow. A Username vai ser Airflow e Password Airflow.

**[04:55]** Deixa eu só ver se eu digitei isso aqui certo. Airflow. Vamos ver se dá para conectar. Vamos testar a conexão. Ele está pedindo para eu fazer o download de um driver para poder testar a conexão. Conecto. Conectou. Ok. Então, eu vou finalizar. E agora eu tenho a minha conexão dentro do banco de dados do Airflow, que está lá no Postgres SQL. Então, está aqui os bancos de dados. O banco de dados do Airflow. Ele tem vários esquemas aqui. Várias tabelas dentro dele. A gente não mexe diretamente nesse banco de dados. Se você criar tabelas agora diretamente, ele vai cair dentro desse banco de dados. Então, é melhor que você tivesse outro. E é isso que a gente vai fazer agora. Então, antes de criar a DAG que vai criar nossa base de dados, vamos entrar novamente aqui no Container. Bom, novamente no Container, podemos criar o arquivo chamado AirflowDatabase.py e ele vai ter a DAG que vai criar o banco de dados específico para o aeroporto de Esquipul.

**[06:09]** Lembrando que a gente poderia fazer esse tipo de coisa aqui direto no Debiver. Mas como eu quero aproveitar para falar de outros operadores e outras coisas específicas do Airflow, eu vou fazer isso dentro de uma DAG. Então, vamos voltar lá no editor e vamos importar de Airflow DAG. Então, vamos criar uma DAG. A ID dessa DAG vai ser create-esquipul-database, porque a base de dados do Airflow já tem. Vamos colocar aqui uma descrição. DAG para criar o banco de dados post-greysql e conceder permissões ao usuário Airflow.

**[07:02]** A primeira tarefa vai ser para criar a base de dados e a segunda tarefa vai ser para dar permissões para o usuário Airflow escrever nessa base de dados. Então, para isso a gente vai usar um operador SQL. Então, a gente vai fazer a importação, que é from Airflow.providers.common.sql.operators.sqlimport. Os caminhos são horríveis. SQL Execute Query Operator. Então, vamos colocar na variável create-database o resultado do operador SQL Execute Query Operator.

**[08:01]** Vamos colocar aqui a ID da task, sendo o próprio create-database e uma conexão com a base de dados que eu vou chamar de post-greysql-con e logo após isso o próprio SQL. No caso, eu vou ter que criar lá no Airflow essa conexão. Então, eu vou fazer isso por último. Então, a primeira coisa vai ser create-database, vou chamar essa database a base de dados ISKPOL-DB com o proprietário sendo Airflow. Como eu estou usando tudo aqui no usuário Airflow, não preciso me preocupar com quem está executando a DAG. Mas, tem parâmetros que você pode passar para a DAG, por exemplo, como owner, que aí vai dizer quem está usando a DAG e por aí vai.

**[08:55]** Mas, lá na conexão acredito que eu vou ter o login e o password também. Então, não vai ter problema nenhum. Então, o encoding, acredito que vai ser definido mesmo, vai ser na conexão. Quem tem direitos de escrever, vai ser o TF8 e eu coloco local, como sendo inglês dos Estados Unidos, o TF8 e a template, template 0. Como é um create, eu preciso que exista um auto-commit. Então, tem uma vírgula aqui, auto-commit true. Pronto, o primeiro operador está feito. Agora, vamos para o segundo operador, não, tarefa. Então, essa aqui é task 1 e vamos para a segunda task. A segunda task eu estou chamando de grant permissions, aí está aqui o ID dela.

**[09:49]** Vou usar a mesma conexão e vou usar os comandos grant, que é todos os privilégios da base de dados para a base de dados Qpool, DB para o usuário FTP. Aqui você pode conectar a base de dados, e por aí vai. Depois das permissões necessárias, eu vou precisar definir o fluxo. Create Database, maior, maior, grant permissions. Esses comandos SQL poderiam ser executados diretamente no PostgreSQL através do BeaverDB. Mas eu estou colocando aqui para a gente aprender a usar esse operador SQL Execute Query Operator e aprender a fazer uma conexão com o PostgreSQL.

**[10:42]** Você entra aqui na parte de administração, conexões. Vamos iniciar uma nova conexão. Eu tinha colocado o nome da conexão como PostgreSQLCon. Vou colocar aqui, e ela é do tipo Postgres. Coloquei aqui Postgres. Então vou colocar aqui, conexão com banco de dados. O host é Postgres. Como está definido o hostname aqui no serviço do PostgreSQL. Então o nome aqui é Postgres, venha calhar. E é o nome do serviço também. Quando você não coloca o hostname, eu acredito que só o nome do serviço é suficiente. A porta 5 4 3 2.

**[11:29]** Porta 5 4 3 2. Nós não vamos conectar com nenhum banco de dados. Usar Airflow sem Airflow, que eu acho que já está como padrão, mas eu prefiro colocar para ter certeza. Então vamos salvar. Vamos ver se a nossa DAG está aqui. Ele carregou, mas mesmo assim eu vou, aqui no VSCode, vou carregar o manual. Tá, carregou. Então realmente não está sendo nenhum problema até agora. Vamos entrar aqui, e vamos ver se essa base de dados vai ser criada. Lembrando que você poderia fazer isso direto no PostgreSQL.

**[12:15]** Isso é só para a gente aprender um pouco mais sobre o Airflow. Tá, foi criado. Possivelmente foi criado. Só que quando a gente for lá no Dbiv, na verdade eu estou conectado na base de dados Airflow. Então eu vou criar uma nova conexão. Do PostgreSQL. Localhost. Aí a base de dados vai ser sqpdb. Se eu não me engano foi assim que a gente colocou. Aqui sqpdb, copiar e colar que é mais garantido. Onde que eu estava? Aqui, Dbiv. Usuário Airflow e passo hoje Airflow. Ok. Vou testar a conexão. Ok. Vou finalizar. E ele conectou já no banco de dados que foi criado.

**[13:02]** Só que não tem nada. Não tem nenhuma tabela. Então as tabelas vão ser criadas nas próximas aulas. Então a gente já conseguiu criar a base de dados. Do airporto do SQL. E daqui pra frente pra cada endpoint ele vai ter uma tabela. Que vai ser criada também utilizando aquele operador de SQL. Tá certo? Então a gente fica assim. E até a próxima aula. Tchau, tchau.

---

← [Instalação do DBeaver](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a04-instalacao-do-dbeaver.md) · [AircraftTypes: Criando Tabela](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a06-aircrafttypes-criando-tabela.md) →
