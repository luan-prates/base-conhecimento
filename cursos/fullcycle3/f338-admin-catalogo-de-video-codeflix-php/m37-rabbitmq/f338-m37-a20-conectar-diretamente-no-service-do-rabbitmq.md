---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 20
titulo: "Conectar diretamente no service do rabbitmq"
duracao: "02:55"
status: transcrita
conteudo_id: 10008
video_id: "3693ae07-69c3-4dd6-9f2b-3fdaca536e0d"
temas: []
---

# Conectar diretamente no service do rabbitmq

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Conectar no rabbitmq no listener de producer](../m37-rabbitmq/f338-m37-a19-conectar-no-rabbitmq-no-listener-de-producer.md) · [Subir containers do keycloak](../m38-keycloak/f338-m38-a01-subir-containers-do-keycloak.md) →

## Transcrição

**[00:00]** Então para desencargo de consciência vou trazer agora as duas formas como a gente pode refatorar essa parte aqui, que é a questão da conexão. Como eu disse, a estratégia que a gente utilizou, eu tive que refatorar aqui aonde a gente enviou para o nosso produtor, onde eu mando conectar. É uma estratégia. Eu vou mostrar o outro formato, aí você utiliza o que achar mais interessante. Então eu vou deixar exatamente como estava. Dessa forma. Vou ver aqui no nosso command, não vou mandar conectar também. Então veja, deixa exatamente como estava. Perfeito. Vem aqui na nossa interface, também removo isso. Maravilha. E eu só vou mudar aqui, só aqui e nada mais. Por que agora estou dando erro? Porque não tem mais esse connect.

**[00:46]** Vou deixar ele como private. Para ser um método interno dessa classe. Private connect. Vou ver por que estou dando erro aqui. Ainda está lendo a interface, a interface ainda está desatualizada, enfim. Mas eu já não consegui fazer o reload, não tem problema. Então o que eu vou fazer? Nesse caso aqui, já tem todos os nossos métodos, vamos fazer um disconnect. A gente vai utilizar um método mágico, talvez. Então antes de fazer a chamada de qualquer um, vai conectar. No final faz um close channel e um disconnect do channel. Perfeito. Vou ver aqui só porque estou dando erro.

**[01:34]** Agora que eu posso até ser mais explícito, por que eu retorno aqui no final desse método? Eu retorno um channel. Eu não retorno nada, então eu posso colocar um void. Void function connect, beleza. O KingCode manda a gente jogar os métodos que vão ser utilizados para baixo. Vou jogar ele aqui para baixo. Está vindo. Vou deixar aqui abrir de novo, para ver se é isso. Vou ter que reiniciar o KingCode aqui para funcionar, mas só para testar.

**[02:21]** Para ver se tem algum problema, roda aqui os testes de novo. Continua funcionando toda a mesma forma, e o que eu poderia fazer também? Obviamente testar o meu microserviço, fazer a integração. Eu sugiro que na hora que você faça isso, e no geral está tudo ok. Então veja, antes de fazer qualquer chamada aqui, a gente conecta antes. Com isso eu garanto que está conectado. E eu mudei apenas aqui, só aqui, e nenhum lugar a mais. Isso facilita bastante também. É isso aí, e bora para os nossos próximos vídeos.

---

← [Conectar no rabbitmq no listener de producer](../m37-rabbitmq/f338-m37-a19-conectar-no-rabbitmq-no-listener-de-producer.md) · [Subir containers do keycloak](../m38-keycloak/f338-m38-a01-subir-containers-do-keycloak.md) →
