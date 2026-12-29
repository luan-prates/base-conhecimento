---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Troubleshooting"
aula: 3
titulo: "Docker events"
duracao: "07:32"
status: transcrita
conteudo_id: 570
video_id: "5817b2a4-7155-4850-96b0-da63c80c659e"
temas: []
---

# Docker events

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Troubleshooting](dp05-m24-troubleshooting.md)

← [Docker Info](../m24-troubleshooting/dp05-m24-a02-docker-info.md) · [Docker logs](../m24-troubleshooting/dp05-m24-a04-docker-logs.md) →

## Transcrição

**[00:00]** Um outro comando que vai ajudar você a entender o que está acontecendo no seu ambiente Docker é o comando docker events. O docker events vai mostrar para você todos os eventos que acontecem no Docker. Então, por exemplo, criação de containers, criação de imagem, criação de network, exclusão, tudo isso aparece aqui no docker events. Ele vai travar aqui o teu terminal e vai começar a te mostrar os eventos. Então, por exemplo, vou abrir aqui um outro terminal para poder visualizar e vou executar aqui, docker container run-d nginx. Se eu olhar aqui, criei o container e ele mostra aqui, um container foi criado, ele mostra a imagem, aqui o nome que foi utilizado, que foi criado, ele mostra aqui também, network connect, eu conectando o container na network bridge, a gente sabe já que sempre que eu crio um container por padrão, ele conecta nessa network que já vem no docker eu tenho aqui o container start então ele vai mostrando isso pra mim se eu vir aqui ó docker container ls eu tenho aqui outros containers também então eu esse aqui foi o que acabei de criar eu posso vir aqui ó pegar aqui o container id executar ó docker container rm-f excluo aqui, ó, e ele mostra, ó, ele matou o container, ele desconectou da network, ele fez aqui a exclusão do container e depois destruiu, ó, tudo isso mostra e mais imagem mesma coisa seu executar aqui doc e mais de um maio quer ele vai

**[01:49]** baixar aqui pra mim a imagem do mais quer e aí ele vai fazer aquilo download vai baixar que tudo se eu ficar olhando aqui quando ele terminar de baixar a imagem vai mostrar que o ataque no cont container de só, vamos ver aqui, pá em algum momento ele vai, ó baixou aqui a imagem, fez o pull da imagem, se olhar aqui, terminou eu posso também, vir aqui ó, e excluir ó, docker image rm se eu executo, ele vai lá, ó exclui, deleta a imagem então ele bota aqui, ó aqui o untag, depois o delete. Então, ele vai me mostrando aqui os eventos dos objetos aqui do Docker. Se você olhar na documentação aqui do comando do Docker Events, eu vou colocar aí embaixo na plataforma, você vai ver aqui os objetos que ele mostra, container, imagens, plugins, volumes, networks, daemons, tem até objetos que a gente ainda nem viu e os eventos relacionados a esses objetos.

**[02:55]** Então você consegue ver o que está acontecendo aqui com o Docker. Mas como você deve ter visto, se executar aqui docker event sozinho ele trava aqui o console e vai me mostrando os próximos eventos e putz legal isso aqui ajuda na para algo futuro naquele momento mas não me ajuda a verificar o que aconteceu mas eu posso utilizar o docker event combinado também com alguns outros parâmetros. Por exemplo, docker events, colocando aqui, since, ele vai me mostrar a partir de qual momento eu quero que ele exiba os eventos. Então, por exemplo, se eu colocar a since, sei lá, duas horas atrás e executar aqui, horas atrás e executar aqui ó ele vai me mostrar todos os eventos que aconteceram na desde duas horas atrás a partir de duas horas atrás então consigo determinar isso aqui eu também consigo colocar aqui a no caso ele tava aqui o terminal mas eu consigo também utilizar o docker event combinado com o Antio, ele vai me mostrar todos os eventos até um determinado momento.

**[04:09]** Então por exemplo, se eu colocar aqui a 30 minutos atrás, ele vai me mostrar todos os eventos que aconteceram até 30 minutos atrás. Agora são 4h44, ele está me mostrando aqui desde 4h desde 4 e 6, né? Ele me mostraria até 4 e 14, mas no caso não teve mais e ele não está mostrando. Então, eu consigo utilizar o SINCE para ele me mostrar desde um determinado momento, né? A partir até um determinado momento eu consigo combinar com o docker events e eu também posso utilizar o docker events junto com um filtro eu posso adicionar aqui o filter e falar assim cara, eu só quero que você me mostre eventos de criação e aí eu vou executar e ele vai ficar ali observando os eventos de criação. E aí eu vou executar e ele vai ficar ali observando os eventos.

**[05:09]** E se eu executar aqui novamente docker container run menos dng-next eu vou criar o container e ele vai me mostrar o evento de criação. E se você lembra quando eu executei anteriormente o docker container run, ele me mostrou lá o create, me mostrou lá o attach, o connect na network, e aqui ele só me mostrou o create. Por quê? Porque eu filtrei aqui por criação. Se eu vir aqui, ó, docker network create sei lá, teste rede, né? Ele vai me mostrar lá, criação de network. Por quê? Porque é o evento de criação. E eu posso também combinar isso com o Synth e o Antil.

**[05:56]** Eu posso vir aqui, utilizar docker events, sim, sei lá, duas horas atrás, event sim sei lá duas horas atrás colocar aqui um filter event também sei lá create ele vai me mostrar só os eventos de criação de network de container aqui não tem de volume não criei também nenhuma imagem mas ele já mostra aqui eu posso também combinar aqui um evento, não só com evento, mas também com o tipo. Eu posso colocar aqui um tipo imagem e ele vai me mostrar os eventos de imagem. Olha lá, one tag, delete, aqui também delete. Eu posso colocar também tipo network e aí ele me mostra aqui também, olha lá, connect, disconnect.

**[06:48]** Eu posso combinar também, junto aqui com o tipo network, eu posso adicionar outros filtros, passando o filter event, e aí o create vai me mostrar, olha, eu só quero os eventos de criação de rede vinculados à rede que seja de criação então cara o docker event ele ajuda muito na hora de saber o que está acontecendo aqui no seu ambiente doc então com ele você vai saber se um objeto foi realmente criado se ele foi excluído qual o momento é os parâmetros dele. Cara, isso aqui ajuda muito na hora de resolver problemas e também de investigar o problema.

---

← [Docker Info](../m24-troubleshooting/dp05-m24-a02-docker-info.md) · [Docker logs](../m24-troubleshooting/dp05-m24-a04-docker-logs.md) →
