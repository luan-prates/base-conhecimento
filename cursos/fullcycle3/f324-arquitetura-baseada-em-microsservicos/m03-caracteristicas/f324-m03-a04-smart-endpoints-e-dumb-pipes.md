---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Características"
aula: 4
titulo: "Smart endpoints e dumb pipes"
duracao: "04:40"
status: transcrita
conteudo_id: 9024
video_id: "13bd6c98-acbd-47bc-a2b6-08a2561ff47b"
temas: []
---

# Smart endpoints e dumb pipes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Características](f324-m03-caracteristicas.md)

← [Produtos e não projetos](../m03-caracteristicas/f324-m03-a03-produtos-e-nao-projetos.md) · [Governança descentralizada](../m03-caracteristicas/f324-m03-a05-governanca-descentralizada.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, mais um ponto aqui pra gente falar das características dos microserviços baseados aqui nesses nove pontos do Martin Fowler, tá? E esse ponto aqui é extremamente importante, tá? Eu acredito que se alguma vez você já trabalhou com mensageria, comunicação assíncrona, né, nesses últimos tempos, isso pode parecer até não fazer sentido pra você. Mas quem trabalhou mais pra trás, né, com esse mundo de desenvolvimento, com aplicações distribuídas, sabe o que é utilizar um ESB, né, um ESB, que é o Enterprise Service Bus. Então vamos falar sobre essa característica agora aqui.

**[00:46]** O nome dessa característica é Smart Endpoints and Dump Pipes. O que isso significa? Significa que a sua aplicação, né, ela deve ter endpoints, que ela vai realizar as suas operações, utilizando as suas regras de negócio, ali dentro dos seus microserviços. Por outro lado, tá, como essa comunicação vai chegar nesse seu endpoint, né, é uma outra história. Não deve ter regra, simplesmente deve ser um canal de comunicação de uma mensagem crua. A mensagem sai de um jeito e chega do mesmo jeito através desse pipe, né, pipe é cano em inglês, tá?

**[01:36]** E o porquê que ele está dizendo isso? Porque durante muito tempo, né, nós utilizamos um camarada chamado de Enterprise Service Bus. E o Enterprise Service Bus, no final das contas, ele era um barramento que você conseguia realmente fazer uma comunicação entre uma aplicação e outra. Qual que é o grande problema do Enterprise Service Bus? Na realidade o problema não é dele, somos de todos nós que utilizamos esse cara. Por quê? Porque para uma comunicação, uma aplicação se comunicar com a outra, às vezes essa aplicação trabalhava, sei lá, com XML, esse trabalhava aqui, estou dando um exemplo, com JSON ou com arquivo texto puro e ainda tinha algumas regras. Então quando essa aplicação queria se comunicar com essa, ela mandava mensagem para o USB, o USB fazia um monte de aplicação de regras, conversões e etc, um monte de malabarismo para daí a mensagem ser encaminhada para outra aplicação, para elas poderem se integrar.

**[02:36]** Então você vai perceber que o Pipe, nesse caso aqui, não é Dump, ele acaba mudando a mensagem original e quando você mexe nessa mensagem original, você no final das contas está gerando um acoplamento da sua aplicação no seu USB. Então antigamente as aplicações elas dependiam muito do USB, mas por quê? Pelo fato desse cara também ter regras de negócio. Hoje em dia quando a gente está falando de Dump Pipes, a gente está falando, por exemplo, utilizar o HTTP como endpoint, ou seja, você manda um request, recebe uma response, ou você utilizar sistemas de mensageria como um RabbitMQ da vida, um Apache Kafka ou qualquer coisa desse tipo, onde você vai mandar mensagem, ela vai chegar da mesma forma e daí você acaba processando.

**[03:34]** Então hoje em dia quando você for trabalhar com micro serviços, você tem que pensar que o seu micro serviço deve realizar a operação, mas a forma como você se comunica entre um micro serviço e outro, ela deve ser da forma mais pura possível, sem depender de alguém no meio que realize modificações, principalmente trabalhando com regras de negócio aí nesses pontos. Legal? Então, Smart Endpoints and Dump Pipes, vamos anotar esses camaradas aqui, vamos botar esse cara aqui, vamos lá, Smart Endpoints and Dump Pipes, legal?

**[04:21]** Então esse cara aqui é extremamente importante, principalmente da galera que é mais da antiga, vamos dizer, e sempre foi acostumado a trabalhar com ESBs, beleza? Então essa é a pegada dessa característica aqui, e no próximo vídeo a gente vai seguir. Abração!

---

← [Produtos e não projetos](../m03-caracteristicas/f324-m03-a03-produtos-e-nao-projetos.md) · [Governança descentralizada](../m03-caracteristicas/f324-m03-a05-governanca-descentralizada.md) →
