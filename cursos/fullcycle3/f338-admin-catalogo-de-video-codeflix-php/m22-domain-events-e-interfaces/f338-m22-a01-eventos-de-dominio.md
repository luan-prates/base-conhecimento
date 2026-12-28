---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Domain Events e Interfaces"
aula: 1
titulo: "Eventos de domínio"
duracao: "05:07"
status: transcrita
conteudo_id: 8378
video_id: "66bd1e58-83af-40f8-9826-69fab33b58d0"
temas: []
---

# Eventos de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Domain Events e Interfaces](f338-m22-domain-events-e-interfaces.md)

← [Validações avançadas no domínio de vídeo](../m21-notification-pattern/f338-m21-a12-validacoes-avancadas-no-dominio-de-video.md) · [Evento do domínio de video](../m22-domain-events-e-interfaces/f338-m22-a02-evento-do-dominio-de-video.md) →

## Transcrição

**[00:00]** Agora, a gente vai fazer uma das coisas mais legais que vai ter aqui no nosso projeto. É o seguinte, a gente acabou de fazer o upload de um vídeo, aí tem alguns processos que acontecem, quando a gente faz o upload de um vídeo, ou seja, cadastrei ali um novo vídeo, e a gente fez o upload da mídia do vídeo, que é o próprio conteúdo em si, o próprio file. Nesse momento, a gente tem que acontecer um evento que vai pegar esse vídeo, vai mandar para um outro microserviço, através do Reptium Key, mas podia ser o Kafka, podia ser qualquer microserviço, as próprias quest da Amazon, e tem esses eventos. Então, perceba que a gente tem que trabalhar agora com eventos de domínio. Então, toda vez que eu cadastrar, por exemplo, um novo vídeo, e ele tiver mídia, então eu tenho que disparar um evento, e esse evento, por sua vez então, tem que fazer todos esses processos.

**[00:46]** Então, agora, como que vai funcionar? Eu vou criar aqui a nossa interface, que vai definir o padrão de comportamento de todos os eventos de nosso domínio, ou seja, pelo menos a implementação, como vai ficar. E é isso que a gente vai fazer agora, e eu vou mostrar essa dinâmica, como que vai ser interessante isso. Então, aqui dentro de source, dentro de core, a gente vai criar aqui um novo diretório, chamado event, ou event, para todos os eventos de domínio, e aqui dentro eu vou criar um chamado, por exemplo, uma class chamada event interface. Com isso, eu quero definir o comportamento de todos os nossos classes que vão ter o evento de domínio. Eu vou mostrar como vai funcionar na prática, vai ser bem legal.

**[01:32]** E aqui já é um caso real, não é simplesmente um exemplo jogado às práticas, ou seja, aqui a gente vai usar um exemplo prático. É que nesse momento aqui, esse domínio, ou seja, nosso domínio, quando o cara cadastrar a mídia para o nosso vídeo, vai disparar um evento, e o nosso evento a gente vai estar fixando ele no próprio domínio, ou seja, o domínio vai estar bem modeladinho para falar que ele está em um evento de domínio relacionado à parte do vídeo, e depois a gente tem os nossos processos a acontecer ali. Então aqui eu vou criar a nossa interface, o namespace dela está dentro de core, domínio, event, interface, chamada event interface. Ela vai ter a base de como tem que ficar os nossos eventos de domínio.

**[02:18]** Então basicamente a gente vai precisar de um método público, chamado getEventName, que basicamente vai ter o nome do evento, porque tem o seguinte, no caso aqui a gente está aplicando apenas para vídeo, mas eu posso ter depois outras entidades, outros recursos que vão também trabalhar com eventos de domínio. Então logo eu preciso saber esse evento, qual é o nome dele. Então por exemplo, se for um vídeo, eu vou falar vídeoGraded, então tem que ter isso bem claro. Então aqui eu vou botar o seguinte, vai dizer qual é esse cara, ou seja, qual é o nome do evento. Eu vou botar um outro também, chamado payload, que vai retornar aqui, o payload, ou seja, os dados deste evento.

**[03:05]** E como é payload, eu vou falar que é um array. Eu não vou falar exatamente qual é a estrutura desse array, porque pode ser algo muito particular, às vezes eu vou botar um evento e vai retornar algo. Outro evento eu vou precisar de outras informações. Neste caso aqui, pensando já em termos mais técnicos, mais práticos, o que é que a gente vai precisar no vídeo? Então quando eu disparar um evento de domínio para o vídeo, para medir o vídeo, então eu vou precisar do path aonde foi armazenado aquele vídeo. Então por exemplo, eu armazenei esse vídeo lá na Google Cloud Storage, então eu vou precisar ter esse cara, ou seja, ter esse path que está armazenado lá na Storage e mandar isso. Então o payload deste evento vai ter exatamente essa informação, vou ter o ID do vídeo, vou precisar identificar ele, ou seja, o ID da nossa entidade, e eu vou precisar ter também justamente o path.

**[03:52]** Então essa é a dinâmica. Pronto, a gente tem a interface, e agora mostrando aqui um pouco mais a fundo como vai funcionar depois na prática. Então aqui no nosso domínio, eu vou simplesmente definir os eventos, os eventos que vão acontecer do nosso domínio, no caso do domínio que é relacionado à parte de vídeo. Depois, em termos práticos, o que vai acontecer? A gente vai colocar o chat pensando lá na parte mais técnica mesmo. E nem precisaria pensar agora, mas a gente acaba pensando. Eu já vim dentro de App, Providers, aqui temos o nosso Event Search Provider, e aqui eu vou registrar em Listing os nossos eventos. Então eu vou registrar o evento, por exemplo, vou ter o Video Event Created, ou seja, o vídeo acabou de ser criado, o Video Media Uploaded, como você quiser. Então eu vou registrar o meu evento, exatamente como está aqui, e eu registro os likers.

**[04:37]** E aqui acontece a grande mágica. É nesse momento que eu posso ter um License, que pega essa mesma mídia e utiliza o Web Team Queue, eu posso ter um outro para manter duas mensagerias, por exemplo, um com Kafka, pode ter um outro com SQS, aí eu podia mandar um e-mail, aí o céu é o mídia. Então veja, eu tenho um evento, e eu posso encadear aqui quantos Licenses eu quiser para manipular esse evento como eu precisar. Então isso aqui vai ficar muito legal, muito legal mesmo. Um por hora que a gente precisa é ter justamente essa interface dos eventos do nosso domínio.

---

← [Validações avançadas no domínio de vídeo](../m21-notification-pattern/f338-m21-a12-validacoes-avancadas-no-dominio-de-video.md) · [Evento do domínio de video](../m22-domain-events-e-interfaces/f338-m22-a02-evento-do-dominio-de-video.md) →
