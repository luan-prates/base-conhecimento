---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 4
titulo: "Subindo mysql"
duracao: "03:00"
status: transcrita
conteudo_id: 10544
video_id: "b9b5be93-abca-471f-8388-dfd4a5d06746"
temas: []
---

# Subindo mysql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Ajustando teste de create transaction](../m04-ajustando-arquitetura/f325-m04-a03-ajustando-teste-de-create-transaction.md) · [Iniciando criação de dependências](../m04-ajustando-arquitetura/f325-m04-a05-iniciando-criacao-de-dependencias.md) →

## Transcrição

**[00:00]** Agora que a gente conseguiu disparar esse evento, o que nós vamos fazer? Eu vou subir, de uma forma bem simples, um webserver, para a gente conseguir realizar essa transação, e depois disso, o que nós vamos fazer no final das contas, a gente vai botar o Apache Kafka, toda vez que a gente soltar uma transação, a gente dispara essa transação para o Apache Kafka. Então qual vai ser o nosso principal ponto agora que a gente vai fazer? Primeira coisa, eu vou criar um arquivo chamado docker-compose.yml, e no meu docker-compose, eu vou passar aqui no final das contas, um services, e esse services aqui vai ser o meu MySQL.

**[00:52]** Vou passar aqui a imagem do MySQL a 5.7 mesmo, vou colocar aqui platform, Linux MD64, eu estou rodando o M1, então eu vou passar dessa forma, eu vou colocar environment, e aqui no environment, eu vou passar MySQL root password, o nome do banco de dados eu vou chamar de wallet, o nome do user não precisa, e o meu password vai ser esse cara aqui, MySQL root password database, eu acho que era só isso na realidade. E agora aqui, a port aqui que a gente vai colocar, vai ser 3306, e eu vou criar um volume para ele guardar esses dados aqui.

**[01:47]** Esse volume, eu vou criar ele numa pasta .docker-mysql aqui pra gente, legal? Vamos ver se esse cara aqui, ele consegue subir, legal? Então vamos lá, docker-compose app-d, está subindo, a pasta .docker foi criada, e a pasta do MySQL está sendo criada aqui com os arquivos. Então provavelmente o meu MySQL subiu, beleza? Então com isso aqui galera, eu já estou muito feliz porque eu já tenho um banco de dados no qual a gente vai conseguir trabalhar. Um outro ponto importante aqui é que assim que a gente sobe o banco de dados, depois obviamente vai ser importante aí pra gente conseguir criar as nossas tabelas e tudo mais.

**[02:45]** Então o principal ponto agora mesmo vai ser de conseguir subir esse serviço facinho aqui pra gente, pra que nós possamos fazer o teste do disparo dos nossos eventos. Então vamos nessa, até o nosso próximo vídeo.

---

← [Ajustando teste de create transaction](../m04-ajustando-arquitetura/f325-m04-a03-ajustando-teste-de-create-transaction.md) · [Iniciando criação de dependências](../m04-ajustando-arquitetura/f325-m04-a05-iniciando-criacao-de-dependencias.md) →
