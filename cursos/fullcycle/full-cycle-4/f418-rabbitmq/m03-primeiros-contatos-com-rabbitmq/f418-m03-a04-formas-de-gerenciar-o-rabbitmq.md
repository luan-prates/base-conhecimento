---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Primeiros contatos com RabbitMQ"
aula: 4
titulo: "Formas de gerenciar o RabbitMQ"
duracao: "02:55"
status: transcrita
conteudo_id: 15880
video_id: "2ee47699-8c7e-44a8-8764-dceabd2d3ada"
temas: []
---

# Formas de gerenciar o RabbitMQ

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Primeiros contatos com RabbitMQ](f418-m03-primeiros-contatos-com-rabbitmq.md)

← [Primeira execução do RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a03-primeira-execucao-do-rabbitmq.md) · [Instalação do amqplib](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a05-instalacao-do-amqplib.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre formas de gerenciar o ReptMQ. A primeira delas é usando o ReptMQ Management, que é essa ferramenta web que nós rodamos na última aula. Através dela, é possível fazer quase tudo o que é necessário com o ReptMQ. Quase tudo, porque algumas coisas nós vamos acabar fazendo com o Command Line. Através dela, nós temos todas as informações do que está acontecendo no nosso cluster de ReptMQ com todos os nós disponíveis olha que interessante aqui que esse nó ele tem aqui os files descriptions que são os recursos que ele está disponível e que ele está usando no momento ele está usando 44 recursos, mas tem vários avaliáveis de acordo com o meu Linux.

**[00:49]** Os processos do Elang, o tanto de memória que ele está utilizando, que é muito baixo, 66 MB, mas 24 GB disponíveis, espaço em disco, o tempo que ele está rodando, o número de cores de processador disponíveis, algumas outras informações básicas, podemos resetar as informações dos nós e tem outras informações estatísticas também. Tudo o que nós precisamos está aqui. Em termos das conexões, depois nós vamos ver, tem a listagem de todas as conexões disponíveis e mais informações delas, sobre os canais, eu posso ter múltiplos canais dentro das conexões, também vão estar disponíveis aqui. As exchanges padrões também têm as suas devidas informações.

**[01:36]** Cada exchange que eu clicar tem várias informações sobre ela. E as filas ou modo stream, nós podemos habilitar no RaptMQ, que também não tem nada, que nós vamos ter muitas informações, as mensagens disponíveis, as que estão sendo usadas pelos consumidores, o throughput dessas filas, enfim. Mas dentro também do próprio RaptMQ, aqui do container que nós estamos executando, se eu rodar o comando docker-compose exec reptmq bash estamos dentro do comando de line e ao rodar aqui reptmq, olhe quantos comandos existem para que nós possamos fazer alguma coisa no reptmq, desde criar coisas lá ou até mesmo consultar alguma informação.

**[02:27]** O comando principal é esse ReptMQ Controller, que nós conseguimos fazer muitas coisas dentro do ReptMQ. ReptMQ Admin serve para poder gerenciar os usuários, mas aqui através dessa plataforma também, aqui na aba Admin, eu vejo o usuário que foi criado, consigo adicionar novos usuários e colocar as permissões dele também. Então é assim que se dá a dinâmica de gerenciar o RAPT-MQ.

---

← [Primeira execução do RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a03-primeira-execucao-do-rabbitmq.md) · [Instalação do amqplib](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a05-instalacao-do-amqplib.md) →
