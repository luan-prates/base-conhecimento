---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 13
titulo: "Transactional outbox"
duracao: "03:36"
status: transcrita
conteudo_id: 9083
video_id: "447b187b-a91c-4b2d-a256-4a9fc32ef000"
temas: []
---

# Transactional outbox

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Situações complexas](../m04-resiliencia/f324-m04-a12-situacoes-complexas.md) · [Garantias de recebimento](../m04-resiliencia/f324-m04-a14-garantias-de-recebimento.md) →

## Transcrição

**[00:00]** Bom, não sei se você pensou o que você pode fazer no vídeo anterior caso o seu sistema de mensageiria caia, mas eu vou dar um exemplo aqui de um padrão que você normalmente pode utilizar para resolver esses tipos de problemas. Normalmente o nome desse padrão é Transactional Outbox. É algo extremamente simples que você pode implementar no seu software e que vai mitigar esse tipo de risco. O que acontece? Vamos imaginar que você tem um serviço, você tem aqui o seu banco de dados normal e você tem uma tabela de account onde você vai poder dar um insert, um update, um delete. E aí você tem o Kafka.

**[00:48]** Então o que vai acontecer? O serviço mandou uma mensagem, mandou uma transação e você fez o que? Salvou no seu banco de dados para garantir essa transação e mandou essa informação para o Kafka. Legal? Aí o que acontece no meio da história? Vamos imaginar que nessa história o Kafka cai. Como que você mandaria essa mensagem? Você perderia essa mensagem? Você salvou no banco mas o Kafka caiu então você perdeu essa mensagem porque você tentou mandar essa mensagem para o Kafka. Então no caso do Transactional Outbox, o que você vai fazer? Primeiro você manda a mensagem, salva no seu banco de dados e daí você vai salvar a mensagem que você ia mandar para o Kafka em um banco de dados, uma outra tabela, não interessa aonde, chamada Outbox por exemplo, onde você vai fazer um insert. Este insert, quando o Kafka voltar, você manda a mensagem para o Kafka que estava nessa tabela. Então o que acontece?

**[02:01]** Esse Outbox basicamente você cria uma tabela temporária, tabela temporária entre aspas, com os registros temporários e antes de você mandar a mensagem para um Kafka da vida, você grava uma mensagem nesse banco de dados e manda para o Kafka. Quando o Kafka garantir que ele recebeu, você pode deletar esse registro. Quando o Kafka estiver fora do ar, você sabe que você tem todas as mensagens que você vai ter que enviar depois. Essa tabela pode seguir algo desse tipo, uma ID da mensagem, uma key da mensagem, o tópico que vai ser enviado para o Kafka e o payload. Então você já tem a tabela prontinha, guardada, para você mandar para o Kafka quando ele voltar para o ar.

**[02:49]** Então esses dados eles vão ficar sendo gravados ali, conforme o Kafka, ele percebe que quando o Kafka confirmar que ele recebeu, você apaga o seu registro. Então você consegue mitigar esse risco mesmo que o Kafka saia do ar. Algo bem simples, algo bem tranquilo de se fazer, mas que pode salvar a sua vida porque se você não tivesse isso, você ia mandar mensagem para o Kafka e ia perder e ia começar uma grande complicação no meio do seu sistema. Beleza? Então é isso aí, somente um exemplo de uma situação que pode ocorrer e como que você pode mitigar esse tipo de risco.

**[03:34]** Vamos nessa!

---

← [Situações complexas](../m04-resiliencia/f324-m04-a12-situacoes-complexas.md) · [Garantias de recebimento](../m04-resiliencia/f324-m04-a14-garantias-de-recebimento.md) →
