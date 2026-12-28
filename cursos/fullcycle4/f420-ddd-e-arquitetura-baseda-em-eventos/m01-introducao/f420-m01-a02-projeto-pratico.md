---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Introdução"
aula: 2
titulo: "Projeto prático"
duracao: "05:38"
status: transcrita
conteudo_id: 17834
video_id: "2c5342c6-937e-43a1-8632-c01a0052a3f3"
temas: []
---

# Projeto prático

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Introdução](f420-m01-introducao.md)

← [Agenda](../m01-introducao/f420-m01-a01-agenda.md) · [Recapitulando DDD](../m02-eventos-de-dominio/f420-m02-a01-recapitulando-ddd.md) →

## Transcrição

**[00:00]** Pessoal, na minha opinião, a forma mais eficiente de nós aprendermos uma arquitetura, um padrão ou um estilo arquitetural é através da implementação prática desses conceitos em um projeto. Então, para as nossas aulas, nós teremos muita parte prática e para isso nós vamos utilizar aqui um único projeto para nós não precisarmos ficar mudando de contexto, de domínio, enfim. Nós vamos realizar todas as atividades aqui nesse projeto, que é um projeto de... é um sistema, né? de reserva de quartos de hotel. Então, eu resolvi escolher essa aplicação porque ela tem um domínio relativamente simples, um domínio que nós já conhecemos, e nós vamos focar principalmente em um único bounded context, que é o bounded context de reservas, um dos principais aqui do nosso domínio.

**[00:46]** Nessa aplicação, nós temos implementado aqui... quatro bounded contexts, porém nosso foco é em reservas, onde nós temos o agregado de reserva, falando aqui, por exemplo, o ID do hotel, qual é o tipo do quarto, qual é o período, quantidade de quartos, o valor e assim por diante. Temos o Room Type Inventory, que é a disponibilidade por tipo de quarto, ou seja, quantos quartos existem daquele tipo, quantos já foram reservados. Qual é a disponibilidade, isso tudo para uma data específica em um hotel específico. E temos também informações aqui do hóspede, que é o agregado mais simples, na verdade ele vem aqui de um outro bounded context, que é o de hóspedes especificamente. Essa daqui é simplesmente uma, vamos dizer assim, as informações são replicadas de Guests para dentro de reservas.

**[01:38]** Então ele é bem simples aqui dentro desse contexto. Certo? Então... É algo simples, nós não precisamos entrar em muitos detalhes de lógica, de implementação, porque é algo que à medida que nós formos fazendo aqui a parte prática, nós vamos entendendo, beleza? E talvez você já tenha inclusive visto esse projeto, porque eu utilizei esse mesmo projeto em um outro curso. Então, antes ele era um monolito simples. Depois, no decorrer desse curso, nós modularizamos essa aplicação, transformamos a aplicação em um monolito modular e depois nós começamos uma decomposição em microserviços. E tudo isso nós fizemos aqui no decorrer das aulas desse curso, decomposição de monolitos para microserviços. Então, caso você queira se aprofundar na implementação desse projeto e queira realmente conhecer como tudo foi criado, de começar aqui a parte prática do nosso curso de CQRS, de Event Sourcing, você pode dar uma olhada nesse curso, tá?

**[02:44]** Então assista aqui, pelo menos a apresentação do módulo, onde eu apresento o código fonte, falo sobre cada uma das camadas, domínio, aplicação, infraestrutura, Web API e teste de integração. Depois nós começamos a delimitar os bounded contexts, então modularizamos. E eu vou mostrando cada passo de modularização aqui dentro deste módulo, tá? Inclusive um módulo aqui bem grande. Não é obrigatório que você assista essas aulas, mas, novamente, caso você se sinta perdido, você não entenda ali como funciona a aplicação, você pode se aprofundar a partir dessas aulas. Então, só mostrando aqui para vocês como vocês conseguem acessar, aqui na página inicial do Fullcycle 4.0, nós temos sistemas legados e monolíticos, modernização e decomposição, e aqui nós temos o curso de decomposição de monolíticos para microserviços.

**[03:36]** Beleza? Então, voltando aqui, além aqui da apresentação do diagrama, mostrando os bounded contexts, eu gostaria também de falar um pouco sobre, pelo menos os diretórios que nós temos aqui, para que você se familiarize, caso você ainda não conheça a aplicação. Nós temos todos os módulos, cada módulo representa a modelagem de um subdomínio, de um bounded context. Nós temos uma pasta de sandbox, onde nós colocamos arquivos aqui que vão nos auxiliar a testar a aplicação, a rodar a aplicação localmente, como o Docker Compose, arquivos de inicialização de banco de dados. Temos uma pasta shared, com projetos compartilhados. Geralmente nós não temos muita coisa compartilhada, não é uma... Geralmente não é uma boa prática nós fazermos isso, porém acaba que... Nós criamos aqui algumas classes, tá?

**[04:25]** Para facilitar um pouco a nossa vida. Aqui em source, nós temos... O ponto de entrada da aplicação, já que é uma aplicação web, nós temos a nossa Web API aqui dentro de Source e nós temos os nossos testes. Bom, em cada um desses módulos nós temos uma camada de aplicação, de domínio e de infraestrutura. Aqui em pagamentos e em reservas nós temos alguns projetos adicionais, que eu explico novamente em detalhes lá no outro curso, porém que... acaba que nós falaremos sobre eles também, principalmente essa parte aqui de consumidores e de eventos. Beleza? Bom, Clean Architecture para você já deve ser algo bem tranquilo, você já deve estar dominando Clean Architecture para que você faça esse curso. Arquitetura Hexagonal também, acaba que nós falamos um pouquinho sobre arquitetura hexagonal, testes automatizados, principalmente testes de integração, tudo isso daqui são...

**[05:22]** pré-requisitos para que você faça esse curso. Se você não conhece esses conceitos, DDD também, muito importante, eu recomendo que você primeiro procure entender esses conceitos, se familiarizar para então fazer esse curso aqui sobre arquitetura baseada em eventos.

---

← [Agenda](../m01-introducao/f420-m01-a01-agenda.md) · [Recapitulando DDD](../m02-eventos-de-dominio/f420-m02-a01-recapitulando-ddd.md) →
