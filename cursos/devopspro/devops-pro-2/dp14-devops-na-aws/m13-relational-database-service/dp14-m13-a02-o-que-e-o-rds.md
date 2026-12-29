---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Relational Database Service"
aula: 2
titulo: "O que é o RDS ?"
duracao: "04:34"
status: transcrita
conteudo_id: 1020
video_id: "3163e7c2-d4a6-45c8-a5ef-28c824d3dd16"
temas: []
---

# O que é o RDS ?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Relational Database Service](dp14-m13-relational-database-service.md)

← [Introdução](../m13-relational-database-service/dp14-m13-a01-introducao.md) · [Valores do RDS](../m13-relational-database-service/dp14-m13-a03-valores-do-rds.md) →

## Transcrição

**[00:00]** O que é o RDS? O RDS é o Relational Database Service. É o serviço de banco de dados relacional da AWS. Então, basicamente, você vai ter um banco de dados como um PaaS, um Platform as a Service. Significa que você não vai ter que gerenciar um banco de dados do absoluto zero, tendo que instalar sistema operacional, instalar o banco de dados, cuidar de rotinas de backup, de restore, porque isso tudo a AWS te fornece com o RDS. Você consegue criar um banco de dados, criar as suas políticas de backup e, é claro, ter ali o restore para você restaurar o banco de dados, caso seja necessário. Eu tenho alguns tipos diferentes de banco de dados, eu posso trabalhar com alguns bancos de dados utilizando o RDS.

**[00:50]** Primeiro você pode utilizar o Aurora, que é um serviço específico da AWS que tem compatibilidade com o MySQL e o Postgre. Você tem o próprio MySQL e o Postgre também aqui como um serviço. Tem o MariaDB, Oracle, SQL Server e o DB2 da IBM. Dependendo do momento que você está assistindo aqui o vídeo, você pode ter outros serviços de banco de dados ou até não ter mais disponível alguns desses caras e também a versão vai mudar dependendo do momento que você tiver acessando aqui o vídeo, porque as versões mudam conforme vai passando o tempo. E o legal aqui é que como eu falei, eu tenho já as políticas de backup que eu posso implementar e além disso eu tenho alguns tipos diferentes de criação do meu banco de dados. Quando eu vou criar um banco de dados utilizando o RDS aqui na AWS, eu tenho que vincular esse banco em uma região, colocando na VPC, vinculando também uma zona de disponibilidade com a subnet para poder fazer com que a minha aplicação acesse esse cara.

**[02:04]** Mas eu tenho alguns tipos diferentes de banco de dados que eu posso criar. O primeiro é a instância única, onde eu vou ter uma instância do meu banco vinculada a uma zona de disponibilidade que vai estar vinculada a uma região. E aí, nesse cenário, eu não tenho alta disponibilidade do meu banco de dados. Por quê? Porque caso essa zona de disponibilidade fique fora, fique indisponível, acabou, eu não consigo acessar mais o meu banco de dados. Então, esse cenário é ideal quando você está desenvolvendo uma aplicação, porque também é o modelo mais barato para você trabalhar com o RDS. Já a segunda opção, onde eu tenho uma instância multi AZ, multi zonas de disponibilidade, o que que acontece? Eu ainda vou ter uma instância do banco de dados, mas eu também vou ter uma instância de contingência em uma outra zona de disponibilidade. E aí o que que vai acontecer? Caso essa zona de disponibilidade. E aí o que vai acontecer?

**[03:08]** Caso essa zona de disponibilidade que a minha instância está rodando fique indisponível, a outra vai assumir no lugar. Mas dessa forma eu ainda tenho só uma instância do banco de dados. E eu tenho também o último modelo que é com clusters multi-AZ. Isso significa que eu vou ter várias instâncias do banco de dados formando um cluster, onde eu vou ter uma instância de leitura e escrita para poder imputar as informações e eu também tenho instâncias que vão ter somente leitura. Então, eu consigo fazer com que eu tenha alta disponibilidade do meu banco de dados e eu também tenha mais performance. E é claro que caso o de leitura e escrita fique indisponível, por conta da zona de disponibilidade ou qualquer outro cenário, outro vai assumir esse papel de leitura inscrito, uma outra instância vai assumir esse papel.

**[04:05]** Esse aqui é o cara mais caro, porque ele tem alta performance e alta disponibilidade. E eu também tenho como criar um RDS Proxy, para poder fazer melhor o gerenciamento dos meus pools de conexão. Então, dependendo do que você necessita, você tem vários setups diferentes. Agora, quanto custa fazer essa criação do serviço? Isso a gente vai ver no próximo vídeo.

---

← [Introdução](../m13-relational-database-service/dp14-m13-a01-introducao.md) · [Valores do RDS](../m13-relational-database-service/dp14-m13-a03-valores-do-rds.md) →
