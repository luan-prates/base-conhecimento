---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Event Storming na Prática"
modulo: "Event Storming"
aula: 8
titulo: "Origem dos eventos"
duracao: "03:50"
status: transcrita
conteudo_id: 7882
video_id: "cbc0fc08-6abc-4f65-ab46-901b3abc5e36"
temas: []
---

# Origem dos eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Event Storming na Prática](../f320-event-storming-na-pratica.md) › [Event Storming](f320-m01-event-storming.md)

← [Definição de cronologia](../m01-event-storming/f320-m01-a07-definicao-de-cronologia.md) · [Entendendo o surgimento de Agregados](../m01-event-storming/f320-m01-a09-entendendo-o-surgimento-de-agregados.md) →

## Transcrição revisada pela plataforma

Agora, um ponto importante também, você vai perceber que na hora em que vai trabalhar e fazer o mapeamento de eventos que tem ação e ou agregado no meio, você vai ter que começar a perceber que esses agregados, no final das contas, executam ações e essas ações geram eventos de domínio. Mas, o grande ponto que você também tem que ter uma clareza é de onde esses eventos podem surgir. Então, aqui é só uma dica rápida para você se atentar no seguinte: por onde um evento pode surgir? Um evento pode acontecer através de uma ação baseada em um cliente, ou seja, através de um comando que foi executado por um cliente. Eventualmente, um evento pode ser executado, gerado através de um sistema externo, aqui, o Brandolini dá um exemplo para a gente no Paypal. Isto é, temos a nossa gateway de pagamento e a nossa gateway de pagamento gera um evento, isto significa compra aprovada, compra rejeitada, ou seja, um evento pode ser gerado tanto pelo usuário, como por um sistema externo. Tem uma outra coisa interessante, é que existem também eventos que são gerados através do tempo. Portanto, vamos imaginar que você tem uma plataforma de e-mail marketing e você faz um agendamento do envio de um e-mail. Então falamos: “olha, esse e-mail vai ter que ser disparado amanhã, às 08h00 da manhã, logo, o sistema tem ali quando aquele evento deve ser executado”. Assim, perceba, não é um usuário que está clicando em enviar e-mail, o usuário simplesmente gerou um evento de agendamento, mas o evento de envio é feito através do tempo.

 

Um outro evento também que pode acontecer é através de uma policy, ou seja, você faz uma ação que chama uma policy, essa policy faz um monte de coisa gerando um evento final. Então, olha só que interessante, um evento pode, por consequência, chamar uma policy e uma policy, por consequência, pode gerar um outro evento. No nosso caso, o que acontece? Temos assinatura iniciada, portanto, temos um evento que chama uma policy e a policy fala: “efetuar o pagamento em uma gateway”. E isso gera um outro evento que bate em um sistema externo, esse sistema externo fala: “pagamento aprovado” e esses dados são armazenados, por exemplo. Portanto, olha só que interessante quando estamos falando da origem dos eventos, isso é muito bom e fica muito claro na sua cabeça para fazer realmente sentido em quais os momentos que esses eventos também podem ser gerados. Um evento não é gerado somente através de uma ação realizada pelo usuário final. Maravilha! É isso aí pessoal.

## Transcrição

**[00:00]** Agora, galera, um ponto importante também, tá? Você vai perceber que na hora que você vai trabalhar e fazer o mapeamento de eventos que tem ação e o agregado no meio, você vai ter que começar a perceber que esses agregados, no final das contas, eles executam ações e essas ações geram eventos de domínio. Mas o grande ponto que você também tem que ter uma clareza é de onde esses eventos podem surgir. Então aqui é só uma dica rápida para você se ligar no seguinte, por onde um evento pode surgir.

**[00:46]** Um evento pode acontecer através de uma ação baseada em um cliente, ou seja, através de um comando que foi executado por um cliente. Eventualmente, um evento pode ser executado, gerado, através de um sistema externo. Aqui o Brandolini dá um exemplo para a gente no Paypal, ou seja, a gente tem a nossa gateway de pagamento e a nossa gateway de pagamento gera um evento, ou seja, compra aprovada, compra rejeitada. Ou seja, um evento pode ser gerado tanto pelo usuário como pelo sistema externo. Tem uma outra coisa interessante, se você perceber, é que existem também eventos que são gerados através do tempo.

**[01:36]** Então vamos imaginar que você tem uma plataforma de e-mail marketing e você faz um agendamento do envio de um e-mail. E o que acontece? E a gente fala, olha, esse e-mail vai ter que ser disparado amanhã às oito horas da manhã. Então o sistema tem ali, quando dá aquele momento, aquele evento é executado. Então perceba, não é um usuário que está clicando em enviar o e-mail, o usuário simplesmente gerou um evento de agendamento, mas o evento de envio é feito através do tempo. Legal? Um outro evento também que pode acontecer é através de uma policy, ou seja, você faz uma ação que chama uma policy, essa policy faz um monte de coisa, gerando um evento final.

**[02:38]** Então olha só que interessante, um evento ele pode, por consequência, chamar uma policy e uma policy, ela, por consequência, pode gerar um outro evento. No nosso caso, o que acontece? A gente tem uma assinatura iniciada, então a gente tem um evento que chama uma policy e a policy fala, efetuar pagamento numa gateway, legal? E isso aí gera um outro evento que bate num sistema externo, esse sistema externo fala pagamento aprovado, e esses dados são armazenados, por exemplo. Então olha só que interessante quando a gente está falando realmente da origem dos eventos.

**[03:30]** Isso é muito bom e fica muito claro aí na sua cabeça para fazer realmente sentido em quais os momentos que esses eventos também podem ser gerados. Um evento não é gerado somente através de uma ação realizada pelo usuário final. Maravilha? Então é isso aí.

---

← [Definição de cronologia](../m01-event-storming/f320-m01-a07-definicao-de-cronologia.md) · [Entendendo o surgimento de Agregados](../m01-event-storming/f320-m01-a09-entendendo-o-surgimento-de-agregados.md) →
