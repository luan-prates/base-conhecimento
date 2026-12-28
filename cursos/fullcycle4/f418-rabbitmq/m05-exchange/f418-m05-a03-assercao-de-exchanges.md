---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 3
titulo: "Asserção de exchanges"
duracao: "04:59"
status: transcrita
conteudo_id: 15912
video_id: "884d6140-7c74-4f17-97b2-0e455ff51512"
temas: []
---

# Asserção de exchanges

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Direct Exchange](../m05-exchange/f418-m05-a02-direct-exchange.md) · [Bindings e routing keys automatizados](../m05-exchange/f418-m05-a04-bindings-e-routing-keys-automatizados.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre a acessão de exchanges, como nós falamos da acessão de filas. Então nós podemos fazer também a mesma operação só que para exchanges. E é o mesmo contexto lá das filas. Imaginando que eu estou publicando numa exchange, tudo bem que nós temos as exchanges padrões, mas seria interessante nos certificarmos que essa exchange existe, se não existir ela deve ser criada. Então, no exemplo do código da aula anterior, que nós estamos usando aqui a mqdirect, nós podemos chamar o, a search exchange, passando a exchange.

**[00:48]** E aqui nós recebemos os seguintes parâmetros. O nome da exchange, qual é o tipo dela, que são esses tipos existentes, e determinadas opções. Você veja que a IA acrescentou aqui um durable com o true. Nós temos também o conceito de exchange persistente versus temporário. Às vezes você quer criar uma exchange para fazer uma situação ali, uma exchange para não usar outras, porque às vezes tem uma exchange que está sendo muito utilizada e pode ter algum impacto, a gente vê esse message rate aqui, que é o número de mensagens que estão entrando e saindo por segundo.

**[01:34]** Então é um dado, uma métrica do próprio RabbitMQ. Às vezes eu quero criar uma exchange temporária só para poder fazer alguma questão e aí nesse caso, depois que a conexão for encerrada, ela também é encerrada. O que acontece lá com a fila como nós já discutimos? Então essa seção aqui, ela vai fazer a criação se não existir, mas ela vai tentar bater as configurações passadas com o que já existe no WebMQC, já existe. Então se eu chegar aqui e passar um topic, o que vai acontecer ao executar novamente esse código? Ele vai dar um erro. Ele vai dar um erro justamente de precondition failed, nós já vimos isso aqui. Ele vai falar, olha, o type lá da MQDirect é direct, você está passando como topic, então não pode.

**[02:30]** Então, no caso também, a exchange é imutável. Uma vez criada, você não pode modificar as suas configurações, a não ser que você exclua a exchange e a recrie com as configurações que você quer. Por isso que é muito importante você entender quais informações precisam aqui na configuração. Qual o tipo dela? Nós temos essas informações disponíveis aqui também. Então, nesse caso, eu poderia deixar o código dessa maneira, seria mais seguro ainda, não traria nenhuma consequência, mas se eu chegar aqui e colocar um novo nome, ele vai acabar criando, vamos rodar esse código aqui.

**[03:36]** Na verdade tem esse problema porque eu não posso criar outros nomes com esse prefixo amq direct, eu teria que colocar por exemplo xpto direct. Aí ele vai deixar. Foi até bom ter mostrado esse erro. Pronto, ele vai publicar, porém as mensagens vão ser perdidas, né? Porque essa ele até ativa aqui o message rate. Quando você vê que está zerado, significa que ela foi acessada de alguma forma, mas não teve saída. Porque não tem nenhuma fila com bind nela. E com a configuração padrão, ela é durable. Então, se o ReptMQ reiniciar, essa exchange continua aqui. É o que eu já tinha falado anteriormente. A princípio, não tem necessidade de você criar sua exchange, mas você, às vezes, pode ter muitas aplicações, algo muito complexo, então a segmentação das exchanges, às vezes com nomes específicos de departamentos e coisas assim correlacionadas, podem ajudar a fazer uma separação melhor das cargas de trabalho e também outros detalhes.

**[04:46]** Enfim, isso aí a gente já começa a entender, né? Mas no cenário que você está começando a usar o ReptMQ, você pode usar as próprias exchanges padrões que estão aqui.

---

← [Direct Exchange](../m05-exchange/f418-m05-a02-direct-exchange.md) · [Bindings e routing keys automatizados](../m05-exchange/f418-m05-a04-bindings-e-routing-keys-automatizados.md) →
