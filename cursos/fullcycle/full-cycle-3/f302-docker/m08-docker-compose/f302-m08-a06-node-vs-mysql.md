---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Docker-compose"
aula: 6
titulo: "Node vs MySQL"
duracao: "08:41"
status: transcrita
conteudo_id: 6746
video_id: "755f008c-08ac-4d7c-b8c0-eb1d294cc36a"
temas: []
---

# Node vs MySQL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Docker-compose](f302-m08-docker-compose.md)

← [Errata - Criando banco de dados MySQL](../m08-docker-compose/f302-m08-a05-errata-criando-banco-de-dados-mysql.md) · [Dependência entre containers](../m08-docker-compose/f302-m08-a07-dependencia-entre-containers.md) →

## Transcrição

**[00:00]** Bom pessoal, agora o nosso objetivo aqui é realmente acessar o nosso banco MySQL, criar uma tabela, ir na nossa aplicação Node.js e fazer o que? Fazer um comando, gravar os dados num banco de dados. Lembrando que todos os dados do nosso MySQL estão na nossa pasta MySQL. E também os arquivos aqui do nosso Node.js estão aqui na nossa pastinha. Eu já estou dentro do meu container do Node.js aqui, mas o que acontece? Eu não consigo digitar MySQL aqui, porque eu não tenho MySQL Client. Então nesse caso, o que eu vou fazer? Eu vou criar um novo terminal e eu vou acessar o meu Docker Compose app-d, ele vai subir aqui o meu container db, onde tem o meu MySQL lá dentro, e eu vou dar um docker exec-it e depois eu vou colocar db bash.

**[01:04]** E agora eu estou dentro aqui do MySQL, mysql-u root-p, digito a senha root e eu estou dentro do meu MySQL, vou dar um show databases e está aqui o nosso banco de dados que foi criado automaticamente, e ele só foi criado automaticamente porque no meu Docker Compose eu tinha essas variáveis de ambiente e essa minha imagem docker que eu estou utilizando do MySQL, que é oficial, ela cria por padrão um banco de dados do ar e senha aqui pra gente. Legal? Então agora, o que eu quero fazer aqui? Se Deus me ajudar e me lembrar de como que se faz isso, eu quero criar uma tabela na mão pra gente poder fazer um programa Node.js que grava nessa tabela de banco de dados. Então vamos lá, eu vou dar um create, ah não, antes disso eu tenho que dar um use node db, agora sim, eu vou dar um create table people, o nome da minha tabela, onde eu vou ter aqui um id, que vai ser um inteiro, not new, auto increment, e eu vou ter uma tabela, um name que vai ser varchar 255, legal?

**[02:27]** E depois disso eu vou ter aqui a minha primary, que vai ser o meu id, eu acho que é isso hein? Vamos dar um enter, eu tive um erro na hora de criar a minha tabela, vamos lá, o que que eu fiz de errado? Ela é a create table people id, ah, faltou o n do int, prontinho, criou, então eu vou colocar desk people, e ele já trouxe a minha tabela aqui, totalmente vazia e etc, beleza? Agora qual que é a minha ideia?

**[03:12]** Eu fazer meu programa Node, criar um registro aqui dentro, somente isso eu já vou estar feliz. Como que eu faço? Eu vou voltar aqui para o meu terminal, e aqui nesse meu terminal, eu tenho todos os meus arquivos do Node, onde eu estou aqui dentro também, onde eu consigo editar, legal? Como que eu vou fazer aqui logo de cara? Eu preciso instalar a paradinha do MySQL aqui, para o Node rodar, então eu acho que é npm install mysql, menos menos save, ele vai instalar o MySQL aqui para mim, beleza, show de bola, e agora aqui eu vou fazer a nossa mágica, então vamos lá, eu vou fazer o seguinte, eu vou colocar const config é igual a o host, e o host vai ser db, porque vai ser o nome do nosso container, que é o nome do nosso serviço que o docker compose criou, que basicamente é o nome do nosso container, db, tá aqui.

**[04:31]** O que mais que eu preciso? User, vai ser root, password vai ser root também, o database vai ser node db, aqui para a gente, legal? Feito isso agora, que eu tenho o meu arquivo de configuração aqui no final das contas, o que eu vou fazer aqui vai ser o seguinte, eu vou colocar const mysql é igual a require mysql, vou colocar const connection que vai ser igual a mysql.createConnection baseado na minha configuração, config, legal?

**[05:40]** E agora aqui em teste eu tenho a minha configuração com o meu banco de dados, e agora finalmente eu vou ter o meu comando de insert, legal? Então vou colocar aqui, const sql é igual a, vou colocar assim, insert into people, aqui eu vou colocar name, e aqui eu vou colocar values, eu vou colocar Wesley, aqui para mim, e aqui eu vou colocar connection.query, vou colocar aqui o meu sql, depois connection.end, aqui para mim, beleza?

**[06:44]** Então em tese, se eu não fiz nenhuma besteirinha aqui, essa parada aqui é pra funcionar, legal? Como que eu vou saber se isso aqui vai funcionar? Eu vou fazer o seguinte, eu vou entrar agora aqui, vou rodar um node index.js, vamos dar um enter, em tese não deu nenhum erro. Vou chegar agora aqui no meu mysql e vou dar um select, asterisco from people, e opa, tá aqui o Wesley. Então olha que maneiro galera, pela primeira vez agora aqui dentro do nosso curso, nesse módulo aqui de Docker, nós tivemos um ambiente de desenvolvimento, cujo nós temos um banco de dados, onde os dados não são perdidos, porque o volume está compartilhado, onde nós conseguimos programar no Visual Studio, mas executar os comandos dentro do container, e fazer com que o nosso container consiga se comunicar com outro container, nesse caso o nosso mysql, para gravar o dado lá no banco de dados.

**[08:06]** Então se você perceber, você vai começar a se ligar que cada vez vai ficando mais fácil, mais tranquilo, você pegar o jeito de conseguir trabalhar com containers, utilizando o Docker. Então vai facilitando realmente muito a nossa vida, beleza? Então era isso que eu queria passar nesse vídeo, um grande abraço e até a próxima. Legendas pela comunidade Amara.org

---

← [Errata - Criando banco de dados MySQL](../m08-docker-compose/f302-m08-a05-errata-criando-banco-de-dados-mysql.md) · [Dependência entre containers](../m08-docker-compose/f302-m08-a07-dependencia-entre-containers.md) →
