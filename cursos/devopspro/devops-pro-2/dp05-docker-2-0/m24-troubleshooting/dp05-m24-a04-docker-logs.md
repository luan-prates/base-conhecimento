---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Troubleshooting"
aula: 4
titulo: "Docker logs"
duracao: "08:32"
status: transcrita
conteudo_id: 571
video_id: "fc074f59-5fa8-4c3a-9f13-2791b4bfef65"
temas: []
---

# Docker logs

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Troubleshooting](dp05-m24-troubleshooting.md)

← [Docker events](../m24-troubleshooting/dp05-m24-a03-docker-events.md) · [Docker inspect](../m24-troubleshooting/dp05-m24-a05-docker-inspect.md) →

## Transcrição

**[00:00]** O Docker Logs eu já mostrei aqui antes em outras aulas, ele mostra os logs do container diretamente. Então eu vou mostrar aqui um exemplo com o próprio Nginx. Eu vou criar aqui um container com o Docker Container Run, passando aqui o "-d", para ele executar em modo daemon. Primeiro deixa eu mostrar sem o modo de mão vou mostrar aqui é simplesmente executando ele aqui com o terminal então o seu executador que é container run é menos p botar aqui 80 80 80 e aí o engine ex eu vou executar aqui o meu container com o Nginx, ele vai travar aqui o terminal, e aqui o Nginx mostra as informações de log direto aqui no terminal, ele mostra os logs no output do processo, do container.

**[00:54]** Então se eu vir aqui e executar o comando curl aqui em outro terminal, colocando aqui o localhost, porque eu fiz aqui o bind, o publish da porta, colocando aqui, ó, http:// localhost utilizando a porta 8080, olha lá, ó, eu chamo aqui o endnex, a minha página, e aqui ele me mostra o registro, ó, foi feita uma chamada get no path, né, e ele retornou aqui 200 com sucesso, então ele já me mostra aqui a informação de log, novamente, ele está me mostrando no stdout ali do container então se você também está criando uma aplicação para executar em container e quer mostrar as informações, você tem que colocar os logs no stdout.

**[01:46]** Você até pode colocar em outro arquivo, em colocar em arquivo log e tal, mas para visualizar com o docker logs, você vai ter que fazer aqui a saída também no stdout, certo? Então, aqui, no caso, eu travei o meu terminal, né? Eu estou aqui com ele em execução, mas ele está com o terminal travado. Eu vou matar esse carinha aqui. Ele não vai funcionar aqui, beleza. Mas eu vou executar ele aqui com o dimon, colocando aqui o "-d", em background, modo dimon. E para visualizar agora as informações do meu container, eu posso vir aqui, docker container ls, e pegar aqui o id do meu container, ou o nome do meu container, e utilizar aqui o comando docker logs, ou docker container logs, também vai funcionar o docker container logs funciona também me mostra aqui então agora se eu chamar aqui a página e executar novamente o docker container logs aqui ó ou docker logs ele mostra aqui a informação para mim então quando eu entro em modo daemon, eu consigo ver o output ali do container dessa forma, certo?

**[03:08]** tem algumas coisas que eu posso passar, alguns parâmetros adicionais que eu posso passar aqui que vão me ajudar bastante, por exemplo, eu posso colocar aqui junto com o docker container logs ou docker logs aqui o follow e aí dessa forma, ele vai mostrar aqui continuamente e travar o terminal e mostrando aqui as informações em tempo real, mais ou menos ali como se eu tivesse executando sem o modo demon sem estar executando em background então se eu colocar aqui algumas vezes ele vai mostrar aqui as informações, inclusive se der ruim se eu colocar aqui, ó, algumas vezes ele vai mostrar aqui as informações, inclusive se der ruim. Se eu colocar aqui, por exemplo, barra teste, um path que não existe, ele vai mostrar para mim not found e aí me mostra aqui retornou aqui ó, 404 deu erro aqui nessa resposta e ele vai me mostrando aqui em tempo real, travando o terminal mas, se eu vir aqui e colocar um ctrl c o meu processo, ele não deixa de ser executado ainda tá funcionando, tá dando erro, mas tá funcionando, certo? Então o docker logs follow vai me ajudar aí para visualizar aqui em tempo real.

**[04:31]** Eu posso também utilizar aqui o docker logs, deixa eu voltar aqui por conta do id, né? Eu posso utilizar também aqui o docker logs utilizando também o since e o until. Eu posso colocar aqui, ó, os últimos sei lá, um minuto, aí vai me mostrar aqui, opa cadê? Botei aqui o W, né, não é o W quero aqui, ó, um minuto, aí vai me mostrar as informações de, a partir, né de um minuto atrás até o momento atual. Eu posso utilizar também o until. O until vai me mostrar até um minuto atrás. Vai me mostrar aqui do início até um minuto atrás.

**[05:19]** O since vai me mostrar a partir de um minuto atrás até o momento atual. Eu posso colocar aqui um exato momento também. Eu posso, por exemplo, colocar a partir de uma data e hora. Aqui, deixa eu voltar aqui para o meu comando aqui sem o follow, certo? Vou botar aqui, ó. Ele vai me mostrar todos os logs. E aí, vamos dizer que eu quero a partir aqui de, sei lá, ó, vou botar aqui a partir de 20, deixa eu ver aqui, ó, 22, né, eu posso inclusive pegar aqui, ó, eu quero ver a partir desse momento aqui, eu não quero pegar esse start worker e tal, eu posso executar o Docker Container Lods, passando aqui o SINCE, que é a partir do momento, aí vamos lá, 9 de dezembro, aí no caso aqui eu vou botar 2023, 12, 09, ah, é importante colocar aqui é entre aspas botar aqui entre aspas simples na 9 aí eu coloco aqui ó o tempo que no caso vai ser 22 né E aí eu coloco aqui ó 2200 E aí eu coloco aqui, ó, 2200.

**[06:48]** E aí eu coloco aqui no caso final, tem que botar um Z aqui. Beleza, ó. Ele vai mostrar para mim, ó, a partir de 20 horas e 2 minutos, certo? Eu posso fazer também aqui no Antil, a mesma coisa funciona. Eu posso colocar, então, o momento exato que eu quero inserir ali ou eu posso colocar a partir de 10 minutos ou até 2 minutos, 10 horas e por aí vai. Isso aqui me ajuda bastante quando eu quero ver momentos exatos de uma linha do tempo, certo? Eu posso também utilizar aqui o Docker Logs passando aqui o teu que aí vai me mostrar as últimas linhas então se eu colocar aqui é tenho sei lá dois ou três ele vai me mostrar aqui ó as três últimas linhas eu coloco aqui sei lá é 10 e vai mostrar as 10 últimas linhas então eu posso utilizar aqui o fórum o sim se o antigo o teu e também aqui é sem o fórum que aí ele vai me mostrar só aqui ó um momento é o que que ele tem até agora e libera o terminal para mim. Então, cara, o log é, assim, essencial quando a gente fala em troubleshooting e tentar identificar ali o que está acontecendo com a aplicação.

**[08:14]** É claro que a aplicação tem que estar exibindo os logs de maneira correta, classificando, ter as informações, mas aí é outra história. Mas para você verificar o log da sua aplicação rodando no container você vai utilizar o docker logs

---

← [Docker events](../m24-troubleshooting/dp05-m24-a03-docker-events.md) · [Docker inspect](../m24-troubleshooting/dp05-m24-a05-docker-inspect.md) →
