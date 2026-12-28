---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 1
titulo: "Sobre casos de uso"
duracao: "06:19"
status: transcrita
conteudo_id: 11557
video_id: "b162ae4e-d8b4-4a43-af01-ef1c2b130bd0"
temas: []
---

# Sobre casos de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Criando helper de testes para criar instância do Sequelize](../m07-categoria-sequelize/f344-m07-a11-criando-helper-de-testes-para-criar-instancia-do.md) · [Caso de uso de criação de Categoria](../m08-categoria-casos-de-uso/f344-m08-a02-caso-de-uso-de-criacao-de-categoria.md) →

## Transcrição

**[00:00]** Salve, Devs, beleza? Continuamos a sessar aqui no nosso CodeFlix, assistindo o catálogo. Agora viramos a chave para o próximo capítulo sobre casos de uso. Então, nessa aula aqui, a gente vai ter introdução. Vocês já viram casos de uso lá no módulo de arquitetura hexagonal, que está embutido, e no de Clean Architecture também. Então, agora a gente vai matar a pau com isso na prática. A gente vai desenvolver casos de uso mais complexos, mais para frente. Mas a gente vai começar aqui com a categoria. Daqui a pouco, eu vou falar sobre o que a gente vai desenvolver com os casos de uso de categoria, mas eu quero relembrar, refletir a cabeça de vocês sobre o significado dos casos de uso.

**[00:45]** Então, vamos aqui para a tela. Esses casos de uso que o Uncle Bob propôs na Clean Architecture, eles vêm da arquitetura hexagonal, ou Ports and Adapters. Porque nós vamos ter o nosso domínio do software que está preservado, inclusive, na arquitetura hexagonal. O Alistair Kotlman, que é o criador, não diz necessariamente que você tem que ter uma modelagem rica. Ele fala que você tem que ter o que é mais precioso do seu software protegido, da parte que é Driven, da parte que é... Da parte que é, na verdade, Driving, da parte que é Driven. Porque aqui na parte que é Driven, nós vamos ter quem são os consumidores, os clientes que vão acessar esse domínio.

**[01:39]** Eu posso ter um caso de uso, um humano, um front-end, um consumidor de uma fila, qualquer coisa, um command-line. E essa parte de Driven, ela vai se conectar através dessa nossa aplicação que vão ser os casos de uso, com o outro lado, que é o banco de dados, que é o file system, que é a parte de mensageiria ou qualquer coisa do tipo. Então, essa parte do domínio vai ficar preservada, de modo que a gente possa trocar esses agentes sem que tenha qualquer prejuízo nessa comunicação. E também que esses agentes dos dois lados nem saibam...

**[02:25]** Quando eu estou trabalhando aqui com repositório, isso aqui não tem que saber necessariamente que é um teste ou que é um humano, ou que é um front-end. Então, a gente preserva o que é mais precioso do nosso software. E aí que entra a questão de ports e adapters, porque toda a interação com a nossa aplicação, ela vai ser feita através de portas, que é como eu vou acessar essa aplicação, e os adaptadores que vão ser, no caso da orientação a objeto, interfaces. A gente vai tender sempre a trabalhar com interfaces para que eu possa trocar o lado driven quando eu quiser.

**[03:12]** Então, se eu quiser agora trabalhar com banco de dados em memória, eu não tenho que mudar nada ali no contexto da minha aplicação, porque eu estou dependendo de uma interface. Então, a gente tem essa interação nesse fluxo aqui, e o que o Uncle Bob fala lá é que a gente tem essa dependência correndo apenas em uma direção, ela é unidirecional. Justamente porque a gente está fazendo a inversão das dependências, que é um dos quesitos lá do Solid. Vamos começar aqui com a nossa aplicação. Eu vou abrir aqui a parte de Shared. Então, eu vou ter aqui a parte de Application, e a gente vai criar uma interface que é muito simples, mas vai servir como padrão para a gente poder trabalhar com esses casos de uso.

**[04:01]** Então, eu vou colocar useCase.interface. A gente vai ter aqui uma interface que eu vou chamar de iUseCase, para poder manter o padrão. E o caso de uso precisa de duas coisas. A gente sabe que vai ter sempre essas duas coisas. Eu tenho uma entrada de dados e uma saída de dados. O que pode ter na entrada de dados? Pode ser uma informação simples, como um número inteiro, ou até um objeto que eu estou querendo receber aqui, mais dados, de forma mais complexa. No output, eu posso não retornar nada, pode ser void. Como eu posso retornar um valor simples ou um objeto complexo?

**[04:49]** O que os casos de uso vão ter como dependência? Eles vão precisar acessar repositório, precisar acessar outra coisa? Eu não sei. Eu sei que essa é a nossa interface. Então, isso aqui vai padronizar, porque todo mundo vai ter que implementar esse execute aqui. E pronto. O que a gente vai desenvolver aqui nesse módulo? A gente já passou aqui a parte da entidade, a gente está trabalhando com as pirâmides de teste, já passamos também o repositório. Então, agora, com os casos de uso, nós vamos fazer um CRUD. Conversando lá com o nosso fictício Domain Expert, ele falou que a gente precisa criar, atualizar, excluir, consultar a categoria. Então, vai ser um bom exemplo para a gente já começar depois com as outras entidades.

**[05:35]** A gente vai tendo certas peculiaridades, certas decisões que vão ser interessantes, e aí esses casos de uso vão ficando mais complicados. Mas aqui a gente faz aquele CRUD convencional, que a gente sabe bem como funciona, mas a gente vai ver com os casos de uso. Então, não vai ter muita lógica nesses casos de uso, a gente só vai ter um cuidado, às vezes, para poder fazer o retorno das informações, colocar ali tudo bonitinho. Então, essa é a dinâmica do módulo. E a cada caso de uso que a gente vai fazer, nós vamos também fazendo os testes, nós vamos ter testes unitários dos casos de uso e também os testes de integração. Show de bola, pessoal. Então, vamos continuar essa saga. É isso aí e até a próxima.

---

← [Criando helper de testes para criar instância do Sequelize](../m07-categoria-sequelize/f344-m07-a11-criando-helper-de-testes-para-criar-instancia-do.md) · [Caso de uso de criação de Categoria](../m08-categoria-casos-de-uso/f344-m08-a02-caso-de-uso-de-criacao-de-categoria.md) →
