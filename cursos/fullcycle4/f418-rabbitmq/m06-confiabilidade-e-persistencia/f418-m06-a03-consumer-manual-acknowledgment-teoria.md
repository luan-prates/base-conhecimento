---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 3
titulo: "Consumer Manual Acknowledgment - Teoria"
duracao: "08:08"
status: transcrita
conteudo_id: 15985
video_id: "3e19ad03-c913-4886-923f-7224c7681fdd"
temas: []
---

# Consumer Manual Acknowledgment - Teoria

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Consumer Automatic Acknowledgment](../m06-confiabilidade-e-persistencia/f418-m06-a02-consumer-automatic-acknowledgment.md) · [Consumer Manual Acknowledgment - Prática](../m06-confiabilidade-e-persistencia/f418-m06-a04-consumer-manual-acknowledgment-pratica.md) →

## Transcrição

**[00:00]** Vamos falar nessa aula sobre o Consumer Manual Acknowledgement, ou confirmação manual do consumidor. Podemos chamar também de Manual EC ou EC Manual, abreviando Acknowledgement, que é um nome muito grande. Mas será uma confirmação manual desse consumidor. Então, se nós queremos confiabilidade de que o consumidor leu e processou essa mensagem, nós temos que trabalhar com a confirmação de forma manual. E dessa forma também nós evitamos perda de mensagens, porque do modo automático, uma vez que a mensagem sai do ReptMQ, ela já é descartada. Agora, com o modo manual, não. Nós teremos que fazer uma confirmação espontânea e a essa confirmação, que é um ID da mensagem no canal. Isso é importante.

**[01:13]** E dentro daquele canal eu tenho a identificação dessa mensagem, isso tudo é gerenciado pelo Raptime Q, para que ele saiba qual mensagem tem que ser descartada. Então seria essa última aqui. Esse id é um int autoincrementado. Então nós vamos ver nas mensagens que é 1, 2, 3, 4, 5 e 6. Mas quando o ReptMQ no modo manual faz a entrega, é comum dele não fazer somente a entrega de um. Como nós já vimos lá com o WorkQueue, que é mais comum, nós podemos entregar várias mensagens de uma vez. Então, aqui nós podemos receber, por exemplo, 500, 100, o que for.

**[02:04]** nós podemos receber, por exemplo, 500, 100, o que for. Isso é o que está definido, o que é chamado de pré-feto, nós já conversamos um pouco dele aqui no curso. Então, quando o ReptimeQ faz a entrega desses 500, o consumidor fica com essas 500 mensagens na memória, ele já vai processando sem ter que ficar recebendo novas mensagens do Reptimi, que obviamente, sem menos operações de rede, faz com que seja mais eficiente. Mas essas mensagens, elas continuam no Reptimi Q. Todas essas 500 só vão ser removidas quando tivermos a confirmação de cada uma delas. Quando é realizada essa entrega, ela sai aqui de Ready, quando tivermos a confirmação de cada uma delas. Quando é realizada essa entrega, ela sai aqui de Ready e vai para Unnecked, ou seja, não confirmadas. Nós estamos esperando o que vai acontecer, nós, ReptMQ.

**[02:59]** Se por algum acaso o consumidor falhar, não conseguir processar, acontecer qualquer bug, não importa, acontecer uma falha de rede, essas mensagens que foram entregues ao consumidor, elas voltam a Ready novamente e o Reptime Queue vai entregando quantas vezes forem necessárias. Nem todas as mensagens recebidas pelo ReptMQ podem ser processadas corretamente. Vamos supor que chegou um JSON inválido, num formato inválido, ou os dados do JSON são inválidos. Não tem o que fazer. Eu não consigo mudar essa mensagem. Quem publica vai ter que republicar novamente para processar.

**[03:47]** Então, nós podemos fazer uma outra operação chamada de reject, passando também a mensagem para rejeitar a mensagem. Em questão de efeito no ReptMQ, será o mesmo. Quando o RabbitMQ receber esse sinal, ele vai remover a mensagem da fila, permitindo que outras mensagens, as próximas, sejam consumidas. Mas a questão é o significado da operação. O ECK nós usamos para falar que está tudo ok. A rejeição significa algo que deu errado. E isso é colhido pelo RabbitMQ, depois nós podemos ter métricas das mensagens, quantas mensagens foram rejeitadas, quantas mensagens foram confirmadas com sucesso.

**[04:38]** Esse tipo de mensagem que nós não conseguimos reprocessar, se dá o nome de não reprocessáveis. Não tem o que fazer. Mas nós temos um outro tipo de mensagens que são as reprocessáveis. São mensagens quando eu tenho um erro que eu, reprocessando, vou conseguir fazer o processamento acontecer com sucesso. Então, quando o banco de dados está fora, tem algum bug no software ou algum erro, etc., que aconteceu de forma inesperada, mas que se eu jogar a mensagem novamente para ser reprocessada, ela sim vai ser reprocessada.

**[05:32]** O Eject permite fazer isso. Nós conseguimos passar um segundo parâmetro para poder informar a operação, como um True, que eu estou rejeitando, mas recoloque a mensagem na fila novamente. Então o RabbitMQ vai tentar colocar a mensagem o mais próximo de sair da fila, porque nesse intervalo posso ter outros consumidores que já estão consumindo, então a mensagem não volta necessariamente para a última posição aqui. Mas, além desse reject, tem uma outra operação também que pode ser feita, que é o neck.

**[06:22]** Então, tem o neck passando a mensagem, aí tem um parâmetro que eu não quero falar dele agora, e aqui o requie ou não. O que acontece é que no protocolo AMQP se tinha antes o ECK e o REJECT. Esse criou esse NEC como uma extensão do REJECT, então ele é um tipo de REJECT com mais poder. Mas no final das contas, em questão de efeito vai ser o mesmo, mas o uso desses três aqui vão afetar as métricas depois na hora de colher as informações do RebtMQ. O NEC significa o Negative ECH. No final das contas é uma rejeição, apenas uma palavra diferente.

**[07:09]** Então nós podemos usar de forma conceitual para esse reprocessáveis. Isso assim, é a visão que muitas pessoas têm, mas muitas pessoas acabam usando o Reject para tudo, mas para erros reprocessáveis, aí nós podemos fazer, em vez do reject, se faz ali um NEC passando a mensagem e esse true aqui. Por que eu omiti esse segundo, esse outro parâmetro nessa operação? É porque nós podemos fazer esse negativo do NEC para um grupo de mensagens, e isso vai em cenários em que nós queremos mais performance. Mas, de modo geral, são essas três operações que nós temos para confirmar de forma manual se a mensagem foi lida com sucesso ou não.

**[08:01]** E aí, você que vai determinar como isso vai ser construído no meio do seu código.

---

← [Consumer Automatic Acknowledgment](../m06-confiabilidade-e-persistencia/f418-m06-a02-consumer-automatic-acknowledgment.md) · [Consumer Manual Acknowledgment - Prática](../m06-confiabilidade-e-persistencia/f418-m06-a04-consumer-manual-acknowledgment-pratica.md) →
