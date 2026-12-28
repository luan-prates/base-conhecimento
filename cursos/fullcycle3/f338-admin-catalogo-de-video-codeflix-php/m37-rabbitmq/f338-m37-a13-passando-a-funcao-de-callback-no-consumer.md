---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 13
titulo: "Passando a função de callback no consumer"
duracao: "04:55"
status: parcial
conteudo_id: 9365
video_id: "f24b4e70-5872-42a3-a3d8-f8cf07cf200d"
temas: []
---

# Passando a função de callback no consumer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Criar comando do rabbitmq](../m37-rabbitmq/f338-m37-a12-criar-comando-do-rabbitmq.md) · [Detalhes nos nomes das filas e testar encoder](../m37-rabbitmq/f338-m37-a14-detalhes-nos-nomes-das-filas-e-testar-encoder.md) →

## Transcrição

> A legenda da plataforma termina em 03:27 de 04:55. O restante está pendente.

**[00:00]** Retornando aqui a nossa classe de AMQP Service, faltou algo bem importante no nosso consumer. Realmente passou batido por mim. Aqui a gente declarou a QI, beleza, a gente fez o bind da QNXChange, eu poderia ter criado a QNXChange, eu já falei sobre isso, aqui está ok, aqui está ok, o que faltou? O consumer, faltou o básico do básico. Vamos passar aqui, agora eu tenho que passar a QI, segundo parâmetro é o consumerTag, o caso vai ser o valor de FULL, posso deixar de FULL, deixa eu ver o que mais eu vou mudar, aqui está FALSE, FALSE, EXCLUSIVE FALSE, NO WAGE vou deixar FALSE, e eu vou passar o CALLBACK, ou seja, o que é que vai fazer, qual é a operação que ele vai fazer, quer aquela CALLBACK que a gente criou lá, por um fim que a gente não utilizou o nosso CLOUSER, aqui eu chamo essa CALLBACK, e no CALLBACK eu passo a nossa CALLBACK, faltou isso daqui, então volta agora, dá um ctrl J e roda novamente a nossa comanda, agora veja que já travou o processo, porque agora eu já consigo fazer o bind no consumer, ou seja, numa fila, já no exchange, numa fila, já fiz o bind nelas, e está ali consumindo ela, ou seja, eu estou escutando essa fila, então o que mandar para essa fila aqui, eu já estou sabendo, é isso, a gente achou esse bugzinho, um probleminha bem simples, mas que acabou passando batido,

**[01:41]** então agora sim, o nosso consumer está perfeito, está ok, e para a gente delugar, deixa eu ver aqui no nosso PUSHMAN, vamos mandar de novo, vamos ver o que acontece, ok, beleza, deixa eu ver aqui agora, não chegou nada aqui ainda, talvez isso vai chegar, se não, se não, a gente pode vir aqui, é interessante sempre vir aqui, em OVERVIEW, para a gente ver o que está acontecendo, se aconteceu algum processo, aqui também, vamos ver se fez o UPLOAD direitinho, e, ó, fez o UPLOAD, fez o ENCODER também, está aqui o vídeo do ENCODER, que é o que a gente fez o UPLOAD, e esse aqui é o ENCODER, ele tem o ENCODER, aqui processou, vamos ver, aqui não chegou o nosso consumer, pode ser uma TAG, alguma coisa errada, eu vou dar uma analisada aqui agora, mas no geral já está ok, então a gente já travou o processo aqui, e se eventualmente uma coisa nessa, nossa QE que ela está bindada, o nosso microserviço está escutando ele, ele já vai conseguir então processar aqui, e a gente vai ter um debug disso.

**[03:24]** E aí

---

← [Criar comando do rabbitmq](../m37-rabbitmq/f338-m37-a12-criar-comando-do-rabbitmq.md) · [Detalhes nos nomes das filas e testar encoder](../m37-rabbitmq/f338-m37-a14-detalhes-nos-nomes-das-filas-e-testar-encoder.md) →
