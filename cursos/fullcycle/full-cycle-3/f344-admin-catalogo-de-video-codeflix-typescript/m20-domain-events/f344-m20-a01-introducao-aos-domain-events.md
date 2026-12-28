---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Domain Events"
aula: 1
titulo: "Introdução aos Domain Events"
duracao: "08:11"
status: transcrita
conteudo_id: 11974
video_id: "a5bbcc17-b299-43b8-ac04-509ac90398a3"
temas: []
---

# Introdução aos Domain Events

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Domain Events](f344-m20-domain-events.md)

← [Criando test data builder](../m19-video-entidade/f344-m19-a12-criando-test-data-builder.md) · [Criando base dos eventos de domínio](../m20-domain-events/f344-m20-a02-criando-base-dos-eventos-de-dominio.md) →

## Transcrição

**[00:00]** Salve das belezas, continua a acessar aqui nosso CodeFix, nosso time do catálogo. Depois de quase terminado, 99%, quase 100% do vídeo, que só falta a questão de eventos que a gente vai ver nessa aula. Então, agora vamos falar sobre domém eventos. Eu tenho certeza que você estava esperando esse assunto aqui no módulo de TypeScript. Ele vai explodir sua cabeça, tenho certeza disso, porque quando você começa a trabalhar com eventos, estou parafraseando o Valgue Vernon, você não vai querer mais ficar sem trabalhar com esses eventos, porque eles são muito poderosos. Uma vez que eu tenho eventos sendo disparados pelos agregados, a gente abre um leque de possibilidades. Nós podemos fazer com que outras partes da nossa aplicação sejam notificadas desses eventos, algo ocorra quando esses eventos acontecerem, nós conseguimos manter um histórico desses eventos e, nesse caso, uma auditoria dos dados da aplicação. Eu consigo disparar esses eventos para outros domínios, outros contextos que estejam interessados. A gente consegue, baseado nesse histórico que pode ser armazenado, consigo fazer um replay dos agregados, eu consigo pegar o agregado de vídeo, o agregado de categoria, na data tal, porque os eventos são todos catalogados por data.

**[01:28]** Então, nessa aula, eu queria fazer uma introdução para os Domain Events e espero que você tenha visto ali os módulos de Domain Drain Design, os básicos, porque eles falam ali sobre a importância dos eventos, o que são os eventos, apesar da gente repetir isso aqui novamente, mas eu espero que você já tenha visto lá para que você chegue aqui e eventos não seja algo novo para você. Mas a gente tem a primeira questão em relação ao nosso domínio, porque o nosso domínio executa regras de negócio e essas regras de negócio representam fatos e esses fatos podem desencadear outros fatos dentro da própria aplicação ou em outros contextos. O Wesley fala muito disso lá no EventStorming, que é uma técnica para a gente poder fazer a modelagem do sistema baseado nos eventos, porque uma vez que eu sei eventos que estão sendo disparados, eu sei quem são os agregados, porque somente agregados disparam eventos.

**[02:40]** Essa também é uma outra diferença crucial de entidades para agregados. No momento aqui na nossa aplicação, nós não temos as subentidades, nós só temos todo mundo é agregado aqui, mas vamos supor que vídeo, que é mais complexo, ele tivesse uma relação com uma entidade, tivesse uma subentidade. Subentidade não dispara evento, somente agregados disparam. Então quando a gente começa a chegar lá no EventStorming, se você já viu o módulo aí faz um tempo, vale a pena ver de novo. Quando a gente olha aqui para o vídeo, a gente pode delimitar assim, ó. Vídeo criado.

**[03:31]** O pilote realizado, o pilote do banner. Título modificado. Todos esses três aqui são eventos, são acontecimentos. Os eventos, eles coincidem com as operações de negócio que você está expondo no seu agregado. Então isso aqui geraria um evento, poderia gerar qualquer método, qualquer operação de negócio de um agregado, ele pode gerar um evento. O evento é sempre no passado, porque ele representa algo que ocorreu. Então não tem o criar um vídeo, fazer o pilote do banner, modificar o título. A gente não fala no imperativo nunca, é sempre algo que representa um fato, um acontecimento, e não algo que vai acontecer. Lá na categoria também, apesar dela ser bem simples, pegando lá o primeiro agregado que a gente fez. Category.Aggregate. Eu tenho aqui também os meus eventos.

**[04:51]** Eu tenho um evento ao criar a categoria, ao mudar o nome, ao mudar a descrição, ao ativar, ao desativar. Todos esses métodos aqui são operações de negócio. Todos eles podem disparar esses eventos. Cuidado para não confundir evento de domínio com evento do seu ORM, porque a gente tende a comparar isso com, tem lá o ORM, o evento de criar. O evento de criar está ligado a um insert do banco de dados. O evento de update está relacionado ao update do banco de dados. Isso aqui são operações de armazenamento. São fatos de armazenamento. São eventos também que acontecem, mas não são eventos de domínio. Porque veja, no momento que eu tenho um agregado, eu posso estar desencadeando dez inserts para poder contemplar aquele agregado que eu tenho ali. Nesse caso teria dez eventos de insert do meu ORM, mas apenas um de domínio, que é esse evento que a gente tem. Então, o evento de domínio não tem, ele está até indiretamente relacionado com os eventos que vão acontecer do seu ORM, mas eles são totalmente distintos. O evento de domínio é rico, porque ele está representando uma operação de negócio do nosso domínio. Então, o que a gente vai

**[06:36]** acabar fazendo aqui no vídeo vai ser adicionar, eu não vou adicionar os eventos para todas as operações, isso aí fica como dever de casa para vocês, mas a gente vai se concentrar em adicionar as operações em propagar, em emitir os eventos de domínio, que vão servir tanto para a gente poder melhorar esse agregado, mas também para que a gente possa depois notificar o microserviço de encoder do vídeo sobre o novo upload que vai acontecer. Eu recomendo muito, nesse caso, que você leia os livros de Domain Dream Design, principalmente o livro do Vernon, que tem ali a parte mais prática, ele vai falar muito sobre eventos de domínio, sobre as vantagens, boas práticas, e a gente vai ver, na verdade, o resumo disso tudo aqui, mas é muito importante que você leia essas literaturas, pessoal.

**[07:39]** Então, isso aqui é a aula introdutória, acho que ficou claro a ideia do que a gente vai fazer daqui pra frente, e a gente já entendeu também que somente agregados disparam eventos, objetos de valores não disparam, as subentidades não disparam, então por isso que é bom a gente ter lá um eventstorm, que a gente sabe que tem evento, então eu sei que tem um agregado relacionado aqui, você já sabe, tem que criar aquele agregado, não gera dúvidas. Então, a gente já entendeu isso, vamos trilhando aqui mais uma mini saga no curso, é isso aí, e até a próxima.

---

← [Criando test data builder](../m19-video-entidade/f344-m19-a12-criando-test-data-builder.md) · [Criando base dos eventos de domínio](../m20-domain-events/f344-m20-a02-criando-base-dos-eventos-de-dominio.md) →
