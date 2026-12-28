---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Eventos de Domínio"
aula: 2
titulo: "Definido a interface de evento de domínio e evento de criação de usuário"
duracao: "07:42"
status: parcial
conteudo_id: 13482
video_id: "e96127ee-3784-4f9a-853f-0141634812d9"
temas: []
---

# Definido a interface de evento de domínio e evento de criação de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Eventos de Domínio](f340-m13-eventos-de-dominio.md)

← [Boas-vindas ao capítulo de eventos de domínio](../m13-eventos-de-dominio/f340-m13-a01-boas-vindas-ao-capitulo-de-eventos-de-dominio.md) · [Definido a interface de evento de domínio e na aplicação](../m13-eventos-de-dominio/f340-m13-a03-definido-a-interface-de-evento-de-dominio-e-na.md) →

## Transcrição

> A legenda da plataforma termina em 05:52 de 07:42. O restante está pendente.

**[00:00]** Então vamos ver aqui na prática agora nossos eventos de domínio. Então a primeira coisa que a gente vai fazer, nós vamos aqui dentro de source, dentro de core, seedwork, como é algo específico daqui, aqui a gente já tem o nosso domínio, e de domínio já temos várias coisas. Nós vamos criar um novo diretório aqui, chamado events, já que são eventos de domínio, e aqui é algo que eu posso utilizar para vários lugares, eu vou chamar de event-domain-interface, se você quiser outro nome pode dar também, e aqui a gente vai depender basicamente da interface do nosso evento de domínio. Namespace, Namespace, nosso Namespace que é core, a gente está dentro de seedwork, domain e events, nossos eventos.

**[00:55]** Então a gente tem uma interface chamada event-domain-interface, e o que que o nosso domínio a gente tem que ter de eventos aqui, de informações do evento. Eu preciso ter no construtor, o construtor a gente não define na interface, mas eu preciso ter um getPayload, com o retorno no array, como eu estou sugerindo aqui, e eu preciso também o nome do evento. Então eu vou ter esse getPayload, deixa eu ver se ele consegue sugerir o resto, e aqui está event-domain-name, chamar simplesmente de event-name. Não precisa ficar redundante, que é um conceito do Clean Code também. Então basicamente eu preciso ter o nome do nosso evento, ou seja, o nome do evento e o payload, os dados desse evento.

**[01:41]** Vou até colocar aqui um event diferente, deixa eu melhorar assim, beleza. Então essa é a nossa interface, então toda vez que eu disparar um evento de domínio ele tem que ter essa estrutura, esse é o nosso contrato. Vamos lá dentro do nosso usuário, dentro de domain, aqui dentro de domain nós vamos criar um novo diretório, chamado events, e aqui dentro de eventos nós vamos criar, por exemplo, um domínio do próprio, ou seja, o que esse evento aqui vai ser? Eu posso ter vários tipos de eventos, eu posso chamar de video-event, posso chamar simplesmente de video-created, para ser bem específico, video-created-event, aqui a gente definiu o namespace, vai ser completo para mim, namespace, user-domain-events, a gente vai criar uma class, chamada video-created-event, que implementa o nosso event-domain interface, uma vez que implementou ele, eu preciso ter esses dois métodos que a gente definiu ali, que é o nome do evento e o payload, qual que é o nome do evento?

**[03:04]** A gente pode chamar aqui, video-created, perfeito? Eu poderia, inclusive, algo muito comum também, eu vejo bastante isso, deixar esse cara aqui bem genérico, porque aqui no nome do evento eu deixo exatamente o que foi a ação, então todos os eventos do domínio desse cara aqui, eu simplesmente chamaria de video-event, por exemplo. Essa aqui é uma nomenclatura super válida também. Aí aqui no nome do evento eu descrevo o que esse evento é, eu poderia ter o nosso video-updated, video-created e por aí vai. Aqui fica até o critério fazer isso aqui, certo? E aqui no return eu vou pegar os dados do nosso domínio, ou seja, da nossa entidade, então eu vou injetar ela aqui no constructor, public function constructor, e aqui no constructor eu vou ter o nosso private, eu já declaro ela aqui, eu estou falando vídeo porque eu estou com um outro microserviço na cabeça, mas aqui não é vídeo, aqui é o nosso user, user-event, tem que lembrar o tempo, user-event, aqui não é vídeo, aqui é user-created, então private, aí a gente recebe a nossa entidade de user, cuidado para pegar a entidade, certo?

**[04:34]** Então temos aqui o nosso user, organizar esse código, perfeito? E aqui eu retorno os dados do usuário que eu quero passar para lá. Então para retornar o usuário completo, mas aí a gente passa o payload, ou seja, dado por dado, o que eu realmente quero mandar? Eu vou mandar o ID do usuário, é útil? Talvez o nome é útil? Sim. E-mail a gente não tem, o que a gente tem aqui do usuário? A gente tem o nome, tem o last name, temos o full name, o full name na realidade eu nem preciso, porque eventualmente eu vou precisar disso no evento, logo eu consigo montar, aí eu posso mandar o endereço se eu quiser, o cpf, no caso o tipo, que é o cpf, a idade, a idade é interessante, vou mandar, vou mandar aqui o age, o que mais?

**[05:36]** O que eu posso mandar aqui? Vou mandar o tipo, o tipo que eu vou descrever, o que é esse tipo? Aqui, o type. E no type que a gente faz aquilo mesmo, é a parada que a gente fez nas outras camadas, então verifico aqui, see user type. Cpf.

---

← [Boas-vindas ao capítulo de eventos de domínio](../m13-eventos-de-dominio/f340-m13-a01-boas-vindas-ao-capitulo-de-eventos-de-dominio.md) · [Definido a interface de evento de domínio e na aplicação](../m13-eventos-de-dominio/f340-m13-a03-definido-a-interface-de-evento-de-dominio-e-na.md) →
