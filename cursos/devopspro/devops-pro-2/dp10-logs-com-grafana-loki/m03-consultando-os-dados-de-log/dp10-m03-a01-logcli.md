---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Logs com Grafana Loki"
modulo: "Consultando os dados de Log"
aula: 1
titulo: "LogCLI"
duracao: "05:54"
status: transcrita
conteudo_id: 227
video_id: "93b7ca68-85a9-4562-ad11-0fe52b8ce408"
temas: []
---

# LogCLI

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Logs com Grafana Loki](../dp10-logs-com-grafana-loki.md) › [Consultando os dados de Log](dp10-m03-consultando-os-dados-de-log.md)

← [Kubernetes](../m02-instalacao/dp10-m02-a02-kubernetes.md) · [LogQL](../m03-consultando-os-dados-de-log/dp10-m03-a02-logql.md) →

## Transcrição

**[00:00]** Agora que nós temos os ambientes criados, vamos começar a consultar os dados, começar a consultar os logs da aplicação. Eu tenho duas formas de fazer essa consulta. Eu posso utilizar o Grafana ou o LogSérie I. O Grafana, a maioria da galera já conhece, e eu vou falar mais em detalhes mais pra frente, que é a ferramenta de dashboards amplamente utilizada aí no mercado. E o LogSérie I é a ferramenta de linha de comando para interagir direto com o lock. Agora nós vamos utilizar o Log CLI, vou mostrar como é que faz a instalação e mais pra frente a gente vai ver com o Garfana. Para instalar o Log CLI eu venho aqui no Google mesmo, Log CLI e vai me mostrar aqui a página do Garfana Labs, onde tem falando sobre o Logo CLI.

**[00:47]** E aqui na documentação, eu tenho o Release Page, Release Page, que me mostra qual versão corrente aqui eu posso utilizar. Então eu tenho para Darwin, para Fribsd, Linux, Windows, é só baixar aqui e instalar no seu sistema operacional não tem mistério no meu caso aqui eu já tenho ele instalado pode ser e já tenho ele funcionando aqui na minha máquina já posso utilizar certo então com ele instalado e verificando se está tudo ok eu me conecto ao lock no meu caso aqui o lock está rodando no meu ambiente kubernetes na distro ocean, ctrl, get pod, não get all, menos n, ó eu tenho ir rodando ele no caso tá rodando com cluster ip então eu não tenho acesso externo a ele que que eu vou fazer que eu poderia editar aqui o serviço mas eu não quero expor o lock então para isso eu vou utilizar o port forward porque aí eu vou conectar o serviço a minha máquina local fazer um bind da minha porta local com o service que está lá no meu cluster kubernetes utilizando o kubectl port forward então eu vou abrir aqui um outro console aqui embaixo pra ter isso que eu vou precisar do console também como ele vai ser secundário, eu deixo aqui embaixo sem problema nenhum, só vou dar um zoom, executo aqui, publicctl,

**[02:31]** port forward, no caso vai ser o service, o lock, o service aqui no caso vai ser o lock, o serviço aqui no caso browser e executar localhost opa localhost 3100 barra matrix eu tenho as métricas do lock então já tem a conexão com o lock posso utilizar sem problema nenhum com o log sli então para verificar se o log sli está conectado realmente eu venho aqui vou dar um clear aqui e executo o log seri labels ele vai me mostrar todas as labels que eu tenho armazenadas lá no lock então beleza, estou conectado aqui com o log seri no lock caso eu quisesse fazer conexão direto com o lock através de um service load balance configurar aqui o acesso eu posso fazer de duas formas eu posso passar com

**[04:12]** variável de ambiente aqui utilizando export lock addr e passando aqui o endereço colocando lá o http com o ip aqui como se fosse assim ó http localhost assim eu defino qual é o endereço caso eu não esteja utilizando o localhost que o localhost noi é o default, localhost sem usuário e senha e caso eu quisesse utilizar com usuário e senha eu posso colocar aqui lock username, botar o usuário, vai acessar da mesma forma ou passando aqui ó com o log cli a flag address para endereço e o username com o usuário e agora também com a senha, que é o password. Certo? Então é assim que eu conecto o log CLI ao lock.

**[05:29]** Por padrão, ele utiliza localhost e tem o usuário e senha. Mas eu posso passar essas flags na execução do comando ou utilizar a variável de ambiente do log CLI. Ele vai lá na variável de ambiente para pegar esses dados, certo? Aqui no caso vou utilizar padrão, aqui ó, já está conectando direto sem problema nenhum.

---

← [Kubernetes](../m02-instalacao/dp10-m02-a02-kubernetes.md) · [LogQL](../m03-consultando-os-dados-de-log/dp10-m03-a02-logql.md) →
