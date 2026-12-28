---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Base conceitual"
aula: 6
titulo: "Event colaboration"
duracao: "10:47"
status: transcrita
conteudo_id: 10064
video_id: "3c7f8b10-2605-4056-b238-01d6d57ad9d2"
temas: []
---

# Event colaboration

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Base conceitual](f325-m01-base-conceitual.md)

← [Event sourcing](../m01-base-conceitual/f325-m01-a05-event-sourcing.md) · [Entendendo CQRS](../m01-base-conceitual/f325-m01-a07-entendendo-cqrs.md) →

## Transcrição

**[00:00]** Bom pessoal, ainda falando sobre eventos, olha só que interessante, parece algo muito simples, evento é só uma coisa que aconteceu no passado, mas quanto mais a gente fala, mais informação a gente acaba tendo. Olha só que interessante pessoal, existe algo que acaba sendo uma espécie de um padrão que nós chamamos de Event Collaboration, olha só que nome bonito também, é um nome esquisito até, não sei se você já tinha ouvido falar em algum momento, o que é um Event Collaboration? Um Event Collaboration é quando você tem um sistema, ou um set de sistemas, que para qualquer coisa que acontece, ele gera todos os eventos.

**[00:52]** Ninguém está pedindo o evento, ele gera, teve uma mudança interna no sistema, ele gera os eventos. Wesley, mas não é exatamente isso que você acabou de falar? Não, não é, como assim? Olha só que interessante pessoal, vamos imaginar que eu quero comprar um produto, então vamos lá, o Wesley comprou um produto, aí o que acontece? O Wesley vai notificar o estoque do produto comprado.

**[01:39]** Ele também vai notificar o catálogo do produto comprado, legal? Mas olha só que interessante, normalmente não é o Wesley que notifica todo mundo, normalmente as coisas acontecem por efeitos colaterais, como assim? Wesley avisa que o estoque baixa, daí muda o catálogo, emite nota, depois quando a nota é emitida, vai para separação, aí quando ele fala que o produto está separado, vai e continua seguindo.

**[02:35]** Então se você perceber aqui, o que muita coisa acontece nesse nosso caso, é que quando eu disparo um evento, esse evento vai para um sistema, e esse sistema dispara um outro evento para outro sistema, e esse sistema dispara um outro evento para esse outro sistema. Então as coisas, apesar de funcionar de formas assíncronas, elas simplesmente acontecem para que o próximo passo seja realizado, e o próximo passo, a vida o próximo passo. Então isso aí acaba acontecendo, isso aí é o que a gente está acostumado a fazer.

**[03:20]** A gente tem um outro formato aqui nesse nosso caso, que ele é chamado de Event Collaboration. Deixa eu até colocar aqui tradicional, método tradicional. Por que eu estou dizendo que ele é tradicional? Vou colocar aqui, com Event Collaboration. O que acontece aqui galera, é o seguinte, todos os sistemas, em todo momento, geram todos os eventos. Entendeu qual é a diferença? Então Wesley comprou, o estoque mudou, a cor do produto mudou, a nota foi emitida, erro aconteceu, o produto mudou a descrição.

**[04:26]** Agora imagina galera, toda mudança interna que um sistema tem, toda mudança de estado nos nossos agregados, geram eventos. 100% dos tempos. Não é escolher o evento, ah, gerei um produto, deixa, ah, o produto é importante para os outros saberem, então deixa eu gerar. Ah, o produto é importante não sei para que, deixa eu gerar. O Event Collaboration, ele é diferente, porque tudo está gerando a todo momento os eventos. E isso aí, de uma forma geral, é bem positiva, porque basta eu querer saber um pouco mais sobre determinadas coisas, eu fico escutando todos os eventos a todo momento, eu filtro do jeito que eu quiser.

**[05:15]** Por outro lado, a gente sabe que isso, de alguma forma, pode ter alguns resultados muito malucos, porque se tudo está gerando evento a todo tempo, eu tenho sistemas sendo alterados a todo tempo, que está fazendo outros sistemas serem alterados o tempo todo, sem a ideia do que pode acontecer como resultado final. Se eu não me engano, eu tenho um artigo, vamos procurar aqui junto comigo, que é um artigo do Martin Fowler, Martin Fowler, Event Collaboration, se eu não me engano ele tem até aqui, Event Collaboration, vou até colocar aqui, galera, para a gente não esquecer que é importante você descolocar essa referência aqui.

**[06:03]** No Event Collaboration, ele dá dois exemplos aqui, olha só que interessante, ele coloca eu estou saindo, avisou uma pessoa, daí esse cara que fala assim, qual que é a temperatura? Aí a temperatura retorna o quanto é, daí ele fala, ah beleza, baseado nessa temperatura pega o jacket, e beleza. Agora olha só que interessante, você consegue perceber que esse cara mandou uma informação para esse cara, e esse cara acabou mandando a informação, ou seja, trabalha meio que de forma serial, como eu mesmo mostrei agora há pouco. Agora olha só que interessante aqui, aqui é Event Collaboration, olha só que muito louco, ele fala, eu vou sair, perceba que o Zen aqui, ele nem perguntou a temperatura, perceba que você não tem um get aqui no meio da história, o sensor de temperatura já passou a informação de quanto está todo o tempo, por quê?

**[07:13]** E sem ninguém pedir, entende? Esse cara, ele fica mandando a temperatura, mudou, ele manda para todo mundo, entendeu? Mandou para cá a temperatura, mandou para cá a temperatura, estou saindo, precisa do jacket, ah esse cara aqui precisa do jacket, não sei se você conseguiu entender, mas aqui enquanto essa ação faz com que eu complete o meu desejo, essa ação aqui, ela faz completar o meu desejo também, mas o grande ponto é que todos os elementos estão mandando eventos a todo momento, e eu não preciso mais querer ficar pegando informação, eu parto do princípio que eu já tenho todas as informações, por quê?

**[08:02]** Porque eu não preciso pegar mais, entendeu? Então vou até colocar aqui para a gente colocar assim, eu parto do princípio que eu já tenho todas as informações para uma determinada ação, vou dar um exemplo claro no que a gente estava falando agora há pouco, eu comprei um produto, para eu comprar um produto eu tenho que fazer o quê? Checar o estoque, concorda comigo? Aqui embaixo eu não preciso mais necessariamente checar no sistema lá qual que é o estoque, porque o estoque já está armazenado comigo, eu já sei o estoque, eu não preciso dar um get stock, por quê?

**[08:52]** Porque eu já sei o estoque que eu tenho naquele momento, porque quando outra pessoa vendeu já alterou o meu estoque aqui, entende o que eu estou querendo dizer? Então ao invés de eu sair pedindo informações para outros sistemas, o meu sistema já sempre vai ter essas informações, porque todos os sistemas já estão gerando todas essas informações a todo tempo, e o meu sistema também está gerando todas as informações ao mesmo tempo, então todo mundo sempre parte do princípio que ele sempre está atualizado, que o seu estado interno sempre vai estar up to date, é aquela história, eu não preciso checar algo porque eu já tenho esse algo no meu banco de dados, porque eu estou processando, então essa que é a ideia do event collaboration, é complexo galera, é complexo, você tem muito mais mensagens, sua rede é muito mais colocada, eventualmente você pode ter alguns problemas também de consistência dos dados, principalmente em relação a parte de consistência eventual, porque a gente está mandando e recebendo informações, a gente pode ter um sistema que demorou um pouco para processar essa informação, e daí os dados acabam ficando inconsistentes, sim, é aquela história pessoal, não existe bala de prata, o grande ponto aqui é que é uma abordagem diferente, todo mundo fica se atualizando e emitindo tudo ao mesmo tempo, vira uma loucura, já dá para perceber, mas é uma outra abordagem, é uma abordagem diferente, então eu não fico mais pedindo, eu sempre já estou recebendo,

**[10:37]** essa que é a ideia principal, fechou? Então vamos nessa galera, vamos seguir aqui falando sobre event-driven architecture, vamos nessa!

---

← [Event sourcing](../m01-base-conceitual/f325-m01-a05-event-sourcing.md) · [Entendendo CQRS](../m01-base-conceitual/f325-m01-a07-entendendo-cqrs.md) →
