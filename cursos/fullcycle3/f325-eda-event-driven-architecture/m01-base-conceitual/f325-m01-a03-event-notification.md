---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Base conceitual"
aula: 3
titulo: "Event notification"
duracao: "04:59"
status: transcrita
conteudo_id: 10061
video_id: "d1d62291-db8d-40f9-b484-9e2cf85c3c3a"
temas: []
---

# Event notification

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Base conceitual](f325-m01-base-conceitual.md)

← [Iniciando com eventos](../m01-base-conceitual/f325-m01-a02-iniciando-com-eventos.md) · [Event Carried State Transfer](../m01-base-conceitual/f325-m01-a04-event-carried-state-transfer.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou um pouquinho sobre eventos. Eventos é alguma coisa que já aconteceu no passado, tem efeitos colaterais, ele pode funcionar de forma interna, de forma externa. Quando a gente tem evento de domínio é porque alguma coisa mudou no estado interno da nossa aplicação e normalmente isso reflete nas nossas regras de negócio, legal? Porém o que acontece? Nós temos três tipos de eventos que são extremamente importantes você entender quando você tiver contato com eles. Vamos tentar entender aqui três tipos de eventos ou formatos, deixa eu colocar tipos mesmo não tem problema, mas a gente tem aqui três formatos, três tipos de eventos que você tem que se ligar.

**[00:52]** Qual que é o primeiro tipo de evento, o tipo número um? A gente tem algo que a gente chama de Event Notification, o que que significa Event Notification galera? Pra que que serve, aonde eu vou utilizar, o que que acontece? Pessoal Event Notification é quando um sistema quer notificar outro sistema ou outro componente de que alguma coisa mudou. Um exemplo mais simples que normalmente eu costumo dar, vamos imaginar que eu estou aqui gravando essa aula, a minha esposa vem através daquela porta que provavelmente você não consegue ver, escreve num bilhetinho, amor tem sushi hoje à noite, tem comida japonesa pra gente comer hoje à noite.

**[01:50]** Beleza galera, ou seja, isso é uma simples notificação, com essa informação internamente eu posso tomar um monte de decisão, ou seja, não comprar comida, não reservar nenhum outro compromisso, eu vou deixar minha agenda bucada, vou desmarcar algum outro compromisso, mas uma vez que eu já sei dessa informação, normalmente o que eu vou fazer, eu vou jogar o papelzinho fora, porque é simplesmente uma notificação. Legal? Ou seja, Event Notification é a forma mais curta, é a forma curta de comunicação.

**[02:38]** Normalmente a gente encontra um Event Notification algo do tipo, vou dar um exemplo aqui pra vocês, pedido 2.1, status 2.aprovado, normalmente isso aqui é o Event Notification, ou seja, eu não tenho, nem sei qual é o pedido, eu não sei detalhes do pedido, eu não sei o valor do pedido, eu não sei absolutamente nada, a única coisa que eu sei é que ele foi aprovado. Então isso aqui é um exemplo de Event Notification, legal?

**[03:26]** E isso aí galera, esse tipo de evento é muito comum isso acontecer, porque vamos imaginar que a gente está dentro de um leque muito grande, de uma malha de microserviços, sei lá, o pessoal do Mercado Livre tem 26 mil microserviços, eles utilizam sistemas de comunicação de mensageiria. Você já imaginou se para cada operação que acontecesse, eles tivessem que mandar um JSON gigante de tudo que aconteceu, ia ser muito complexo, muito custoso. Então o que eles podem fazer para ajudar nesse tipo de processo de comunicação? Eles podem trabalhar com Event Notification, trazendo simplesmente o que mudou, ou simplesmente o detalhe daquilo que faz sentido para eles.

**[04:26]** Então Event Notification sempre vai te ajudar, e eu vou falar a verdade, é muito comum você encontrar esse tipo de detalhes aí nas empresas. Ou seja, Event Notification é uma das principais coisas que você deve considerar na hora que você está trabalhando com qualquer tipo de arquitetura orientada a um evento, legal? No próximo vídeo a gente vai falar de um outro tipo de camarada, que também vai ser bem importante você entender, beleza? Então vamos nessa!

---

← [Iniciando com eventos](../m01-base-conceitual/f325-m01-a02-iniciando-com-eventos.md) · [Event Carried State Transfer](../m01-base-conceitual/f325-m01-a04-event-carried-state-transfer.md) →
