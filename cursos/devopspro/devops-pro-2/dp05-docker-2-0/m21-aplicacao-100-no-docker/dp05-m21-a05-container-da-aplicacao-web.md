---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Aplicação 100% no Docker"
aula: 5
titulo: "Container da Aplicação Web"
duracao: "06:37"
status: transcrita
conteudo_id: 549
video_id: "f83ab88f-b372-4df4-8b67-696111c013dd"
temas: []
---

# Container da Aplicação Web

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Aplicação 100% no Docker](dp05-m21-aplicacao-100-no-docker.md)

← [Container do PostgreSQL](../m21-aplicacao-100-no-docker/dp05-m21-a04-container-do-postgresql.md) · [Atualização da aplicação](../m21-aplicacao-100-no-docker/dp05-m21-a06-atualizacao-da-aplicacao.md) →

## Transcrição

**[00:00]** Então agora vamos subir aqui a nossa aplicação web, que é a última etapa que falta para rodar a nossa aplicação. Se eu vir aqui no terminal, vir aqui em Docker Container RS, eu já tenho o PostGrid, a gente acabou de criar. E para utilizar aqui a nossa aplicação, eu vou rodar aqui com a imagem que a gente acabou de criar, kubedev.io, kubenews, no caso aqui, AV1. E para isso, eu vou utilizar o comando docker container run menos d, para entrar aqui em background. Vou expor aqui a porta 8080, no caso, na nossa máquina local e também aqui no container. E um ponto muito importante é que essa aplicação ela precisa ser configurada, eu preciso passar aqui as variáveis de ambiente para fazer o que?

**[00:54]** Para colocar as credenciais do banco de dados, que eu vou conectar aqui o endereço e tudo mais. Então eu vou ver isso aonde? No repositório aqui do projeto, ó. Aqui no repositório do projeto, eu tenho as variáveis de configuração aqui, as variáveis de ambiente. DB Database, que vai ser o nome do banco de dados, o username, que é o usuário, a senha e o endereço. a senha e o endereço. No caso, eu vou passar aqui então com o "-e", cada um desses parâmetros. O database, eu vou colocar aqui primeiro, vai ser o kubenews, certo? Depois, o próximo, que vai ser aqui o username, também vai ser kubenews.

**[01:41]** E eu estou tirando isso de onde? Lá da execução do nosso container com o postgri que eu fiz no vídeo anterior. Então vai ser kubenews. Aqui no caso, a senha vai ser o pg123. Aqui, opa, peço o word. Vai ser aqui pg123, certo? E agora eu tenho o último parâmetro que é o dbhost. O dbhost é o endereço da máquina que está com o banco de dados. Vou ver aqui, ó, "-e dbhost". No caso aqui eu não vou utilizar uma máquina, eu vou utilizar um container, e eu especifiquei o nome do container para poder fazer essa conexão, se eu vir aqui no outro terminal, docker container s, está aqui eu tenho o kubenews db, então aqui vai ser o host kubenews db, dessa forma aqui, e é importante agora, em seguida, colocar a network, que vai ser a kubenewsnet.

**[02:53]** Vai ser a network, a mesma network que eu coloquei o postgri aqui, também que está em execução. E agora, com isso, com a network também especificada eu vou colocar aqui clube deve aí o barra clube underscore traço na underscore news botar aqui de um certo executo beleza executou aqui a criação do container docker container ls aqui ó os dois estão aqui em execução esse aqui eu não me preocupei em colocar nome gerou aqui um aleatório eu posso verificar aqui também com o docker network inspect se os dois estão na mesma rede posso colocar aqui, ó, kubi underscore news underscore net, pra verificar aqui, ó, os meus containers que estão na mesma rede, ó o kubi news db e também a aplicação web, então agora, se eu abrir aqui no navegador, colocar localhost 8080 tá lá, ó, a nossa aplicação rodando aqui certinho seu está aqui ó tá aqui um teste botar aqui teste teste e salvar funcionando persistindo as informações e se eu vir aqui agora e colocar aqui, matar aqui o banco de dados, vir aqui, doc, container ls, matar aqui o meu banco de dados, doc, container rm-f, matar ele aqui deixa eu pegar aqui é o comando novamente

**[04:48]** matar e executar esse cara aqui de novo vou botar aqui o underscore db a gente achar esse cara aqui ó container run é qual desse daqui? É exatamente esse aqui. Não, esse aqui é o da aplicação. É no caso aqui, ó, o 20 e 37. Pegar aqui esse comando, ó, e eu executar ele de novo. Opa! Deixa eu ver aqui o que aconteceu. Ué, docker container ls. Ué, docker container ls. Ué, ele não matou aqui o container? rm. Ah, eu matei. Puts, eu matei aqui a aplicação web.

**[05:34]** Mas não tem problema. Deixa eu matar esse carinha aqui de novo. Deixa eu ver aqui. Docker container rm menos f, colocando aqui o id beleza docker-container-rs tem agora nenhum rodando se eu rodar os dois novamente o teste fica aqui melhor ainda acabou que fiz um erro aqui mas acabou que vai ajudar mais ainda se eu pegar e matar os dois e rodar de novo, eu vou continuar tendo aqui o estado da minha aplicação. Minha aplicação continua funcionando. Por quê? Porque eu estou trabalhando com o volume gerenciado pelo Docker. Então, se eu deletar o banco de dados, deletar a aplicação, criar ali novamente, vai funcionar numa boa. Eu só não posso deletar ali o volume gerenciado pelo Docker.

**[06:29]** Então, a gente conseguiu rodar a nossa aplicação aqui 100% em container.

---

← [Container do PostgreSQL](../m21-aplicacao-100-no-docker/dp05-m21-a04-container-do-postgresql.md) · [Atualização da aplicação](../m21-aplicacao-100-no-docker/dp05-m21-a06-atualizacao-da-aplicacao.md) →
