---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Introdução"
aula: 1
titulo: "Agenda"
duracao: "04:32"
status: transcrita
conteudo_id: 17833
video_id: "7b7676c7-c83c-498c-af5f-752f654d31c4"
temas: []
---

# Agenda

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Introdução](f420-m01-introducao.md)

[Projeto prático](../m01-introducao/f420-m01-a02-projeto-pratico.md) →

## Transcrição

**[00:00]** Olá, pessoal. Sejam muito bem-vindos a mais um curso aqui da Fullcycle. O meu nome é Igor e eu serei responsável por guiar vocês através desse curso, onde nós falaremos sobre Domain Driven Design e arquitetura baseada em eventos. O nosso objetivo principal, na verdade, é focar nessa última parte, arquitetura baseada em eventos, principalmente falando sobre Event Sourcing. Porém, é impossível nós falarmos sobre esse assunto sem nós falarmos também sobre Domain Driven Design. Isso porque, como nós veremos, Então implementar Event Sourcing é praticamente impossível se nós implementarmos também CQRS. E a implementação de CQRS geralmente ela vem junto com DDD ou então o contrário. A implementação de DDD geralmente é possibilitada pela adoção de CQRS.

**[00:47]** E isso não sou eu quem estou falando. Na verdade... Quem disse isso foi o próprio Eric Evans, que foi quem popularizou a ideia, o conceito de Domain Driven Design. E ele disse em 2012, em um tweet, que CQRS é um estilo arquitetural que geralmente viabiliza a adoção de DDD. Então nós entenderemos como isso funciona, como se dá essa relação. Por isso que nós precisamos trazer ali vários assuntos para que então nós estejamos preparados. para falar sobre Event Sourcing, porque de fato é um assunto muito complexo, muito avançado, que definitivamente você não vai aplicar na maioria das suas aplicações. Na verdade, o conceito de DDD também é muito importante, porque o CQRS, esse estilo arquitetural e o próprio Event Sourcing, eles são padrões, eles são estilos que nós vamos adotar em balde de contextos específicos.

**[01:45]** Então, não é nenhuma decisão arquitetural a nível de sistema, mas sim a nível de bounded context. Então você pode ter um sistema composto por vários subdomínios, vários bounded contexts, que não implementam nem CQRS, nem Event Sourcing, porém você pode ter um específico que vai se beneficiar da adoção de ambos. E nós veremos também que a adoção de CQRS não depende de adotar Event Sourcing. Você pode adotar somente CQRS e não adotar Event Sourcing, Porém, o contrário geralmente não é verdadeiro. E você pode também, geralmente, adotar DDD sem adotar CQRS. Porém, nós veremos como CQRS nos auxilia na implementação de DDD.

**[02:31]** Beleza? Além disso, nós veremos também alguns assuntos adicionais e que estão relacionados com esse tema. Bom, eu vou trazer aqui as seções que nós teremos, o que nós veremos no decorrer desse curso, para que... nós estejamos aí na mesma página quanto às expectativas, para que vocês não tenham nenhuma surpresa. Nós primeiro teremos uma recapitulação de Domain Driven Design com foco em Domain Events, porém eu já adianto que essa recapitulação será muito simples, será bem superficial, porque é um pré-requisito que você já conheça do DDD. Então, se você já está, inclusive, com esses conceitos muito bem fixados, talvez você até possa... pular essa sessão, porque nós falaremos mesmo aí em bem alto nível.

**[03:19]** Dando um foco maior em Domain Events. Depois nós falaremos sobre o padrão Unit of Work, falaremos sobre lock pessimista e otimista, falaremos ali sobre controle de concorrência, como implementar esse tipo de lock e partiremos então para CQS e CQRS. Todos esses três módulos ou sessões anteriores aqui, vocês verão que serão sessões mais resumidas, que serão mais breves, até porque os assuntos são mais simples, mas aqui, quando nós começarmos a falar sobre CQRS, realmente nós teremos várias aulas, é um assunto bem denso. E também quando nós falarmos sobre Event Sourcing, que é outro assunto aí muito complexo, e nós veremos tudo isso na prática. Então nós teremos ali um pouco de teoria, porém o nosso foco maior será em implementação.

**[04:09]** E por fim, nós falaremos sobre Event Storming, que é uma técnica que nos auxilia a modelar o nosso domínio. Bom, essa última parte aqui será uma parte mais breve também, com menos aulas, até porque é uma sessão mais teórica, nós não veremos muita coisa prática nesse último módulo.

---

[Projeto prático](../m01-introducao/f420-m01-a02-projeto-pratico.md) →
