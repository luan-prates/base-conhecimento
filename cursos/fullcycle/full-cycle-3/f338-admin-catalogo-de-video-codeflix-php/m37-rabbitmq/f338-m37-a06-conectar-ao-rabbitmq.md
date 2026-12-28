---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 6
titulo: "Conectar ao rabbitmq"
duracao: "04:51"
status: transcrita
conteudo_id: 9358
video_id: "fd58ab7d-31d0-42d0-be52-eb43ea753ba8"
temas: []
---

# Conectar ao rabbitmq

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Criando interfaces na infra para nao depender de packages](../m37-rabbitmq/f338-m37-a05-criando-interfaces-na-infra-para-nao-depender-de.md) · [Criar um producer do tipo fanout](../m37-rabbitmq/f338-m37-a07-criar-um-producer-do-tipo-fanout.md) →

## Transcrição

**[00:00]** Continuando então, o próximo passo que a gente vai fazer é conectar esse nosso microserviço ao ReactMQ. Então a gente já tem todas as configurações bem feitas, é importante que você não tenha esquecido nenhum detalhe que eu passei nos vídeos. Então, vou clicar aqui no construtor e vou trabalhar com o Singleton, vale relembrar que o Singleton é o mais antipartner que existe, porque ele fere um dos princípios do Solid, mas nesse caso aqui também acho que ele faz sentido. Vamos clicar aqui no nosso construtor, aqui no construtor eu já vou criar aqui uma propriedade, ela é protegida, pode ser privada, tanto faz, e ela vai ter a conexão, o que a gente precisa é da conexão e do canal, vamos chamar aqui de Connection, o default vai ser no, a gente consegue trabalhar com o Singleton, e aqui eu posso dizer assim, se disconnection, ou seja, se não disconnection, se disconnection, posso simplesmente fazer um return, que já está conectado.

**[01:06]** Fazer esse return assim, que serve às boas práticas, embora fique mais verboso, então se já existe a conexão, simplesmente retorna, se não existe, a gente vai conectar, então faço o disconnection, aqui eu recebo um new amqp connection, e agora a gente passa os dados de configurações, então veja, ele espera aqui, o host, a porta, o usuário, o password, e outras configurações que eu posso passar, a gente já tem essas configurações lá naquele nosso arquivo de config, então se eu pegar essas configurações, chamar ele de config mesmo, o nosso arquivo se chama microservices, vou pegar aqui o nome certinho para a gente não fazer erro, dentro de configs, nós temos o nosso arquivo que a gente criou que é o microservices, aqui nós vamos pegar o .reptimq host, que é o que eu preciso, .reptimq .host, vou chamar até de host direto, vou simplesmente chamar de .reptimq, deixa config mesmo, aí eu vou pegar o 0, se eu fosse trabalhar com failover e tivesse mais de um host, aí eu não pegaria só o primeiro índice aqui do nosso arrede host, beleza, vamos passar aqui os valores, passar até a configuração melhor, deixa eu ver o que ele espera, o primeiro é o host, então vamos passar aqui o host, o próximo port, vamos pegar aqui o config,

**[02:56]** é importante você olhar aqui para pegar certinho os valores, o próximo é user, próximo é password, password, e por último o vhost, então vhost, deixa eu colocar aqui para não ter erro, vhost, beleza, vou colocar o nome de password, password, configuração é isso, próximo passo, a gente já conectou, ou seja, se tiver conexão não conecta, porque por exemplo, eu podia até falar que esse cara aqui é um MQP Connection, mas estou tranquilo, então se um conector conecta agora, neste momento aqui, conectou, a gente pode pegar a nossa conexão, faço um connection, nesse connection aqui a gente pega o nosso channel e pronto, então estou abrindo a conexão com um channel, tem que armazenar isso aqui em uma variável, então vou criar aqui a nossa variável, channel, com o valor de full de novo, e aqui eu pego esse channel e jogo o nosso channel, só isso, então dessa forma a gente já está conectado, para testar, o que a gente pode fazer, pode criar uma rota para testar, simplesmente criar um objeto desse cara aqui para testar, a gente já conseguiu

**[04:39]** testar a conexão, mas a gente vai conseguir testar em algum momento aqui, então por hora é isso, agora o que a gente vai fazer nas próximas aulas é criar as nossas filas, ou seja, criar o nosso produtor.

---

← [Criando interfaces na infra para nao depender de packages](../m37-rabbitmq/f338-m37-a05-criando-interfaces-na-infra-para-nao-depender-de.md) · [Criar um producer do tipo fanout](../m37-rabbitmq/f338-m37-a07-criar-um-producer-do-tipo-fanout.md) →
