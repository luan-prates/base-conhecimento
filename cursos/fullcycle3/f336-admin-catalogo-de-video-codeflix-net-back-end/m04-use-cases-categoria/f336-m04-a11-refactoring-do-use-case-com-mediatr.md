---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases - Categoria"
aula: 11
titulo: "Refactoring do use case com MediatR"
duracao: "07:48"
status: transcrita
conteudo_id: 7758
video_id: "2d716fa0-7b66-4f9b-bded-9643a5277e49"
temas: []
---

# Refactoring do use case com MediatR

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases - Categoria](f336-m04-use-cases-categoria.md)

← [Introdução ao MediatR](../m04-use-cases-categoria/f336-m04-a10-introducao-ao-mediatr.md) · [Testes do use case GetCategory](../m04-use-cases-categoria/f336-m04-a12-testes-do-use-case-getcategory.md) →

## Transcrição

**[00:00]** Fala, pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Na última aula, a gente trouxe a questão do Mediator, essa livre bem bacana que nos ajuda bastante. E, nessa aula, a gente vai, de fato, refatorar o nosso código com o Mediator. Então, vamos lá. Esse daqui é o nosso use case, do Create Category, que foi o que a gente fez até aqui. Vamos adicionar aqui uma referência. Eu venho aqui, Manager no GetPackages, e vou adicionar um carinha chamado Mediator. Esse carinha aqui. A gente está a instalar a última versão mesmo, estamos usando o .NET 6, então, a última versão está redonda para ele. Ok.

**[00:48]** Instalado, beleza. Então, aqui, para refatorar, a gente vai, por exemplo, começar pelo input, que eu acho que é o primeiro. Na verdade, o output não precisa, o output continua sendo o Create Category Output. No input, eu vou falar que ele implementa o if request, e vou falar qual é o output desse if request. O output do meu if request é o nosso output de fato, o nosso Create Category Output. Vou vir aqui, Create Category Output. Eu acho que o nome aqui ficou com um i aqui na frente. Create Category Output. Só foi esse i aqui que sobrou.

**[01:35]** Create Category Output, beleza. Create Category Output. Certo, vou copiar esse carinha, e aqui o nosso input, eu aviso qual vai ser o output. Vai ser uma request com esse output dessa request. Beleza. Então, agora, o nosso Create Category mesmo, o nosso carinha que realmente implementa o Create Category, na verdade, ele já implementa a interface, então não vou precisar alterar muito ele. Eu vou lá na nossa interface, que dessa vez, a interface vai implementar o if request handler, e aí eu falo o que vai ser o input e o que vai ser o output desse request handler. O input vai ser o Create Category Input, e o output vai ser o Create Category Output.

**[02:21]** Create Category Output. Ok, até aqui. Então, perfeito. Bom, para o mediator saber quem que ele tem que utilizar, qual que é o handle daquele carinha, que, no fim, vai ser a gente lá no controller ou onde quer que seja que a gente for chamar os nossos use cases, a gente vai ter um input do use case. Então, a gente vai passar para o send do mediator, e aí o mediator utiliza essa interface, então, da if request, ou da if request handler, para saber quais são os componentes que ele tem que chamar, qual é o use case que ele tem que passar o nosso request. Então, perfeito, fiz aqui. Vamos ver se a nossa interface continua casada certinha aqui.

**[03:07]** Bom, parece que a interface a gente nem precisa alterar, porque, realmente, é o handle que ele implementa, inclusive, se eu for aqui, vou por handle com dois s e salvar. Ele já vai começar a chorar aqui, falar que temos que implementar na interface, então, eu posso dar aqui implementar interface, mas a maneira como a gente fez, já implementa a interface, então, nem vai ser necessário. Beleza. E, bom, uma outra pequena coisinha aqui que pode facilitar um pouco nossa vida é esse createCategoryOutput aqui. A gente vê que a gente precisa sempre criar um nil e passar tudo aqui, poderia ter uma maneira um pouco mais fácil, mais bonitinha de fazer. Aí, pensando aqui, eu posso passar esse mapeamento que a gente faz aqui para o nosso próprio category output.

**[03:53]** O que eu posso fazer? Eu posso ver nele, na verdade, eu vou copiar todo esse carinha aqui. E lá no nosso category output, eu posso ter um método estático que passa o seguinte. Vai ser public, setX, e vai retornar ele próprio, vai retornar um createCategoryOutput, createCategoryOutput. Na verdade, vai ser o fromCategory e vai receber um category. Category. Ok. E vai nos retornar exatamente isso aqui que a gente já estava fazendo ali. Só que ele não vai reconhecer o category.

**[04:40]** A gente vai ter que fazer aquela questão do domênio. Vai ser o username. E aí eu pego todo esse caminho aqui, só que o aplicativo não vai ser o domênio. .domain, .ent. E aqui, na verdade, eu vou ter que falar que eu vou dar um alias, né? DomainEnt. Esse é o alias. Ok. E aqui eu uso o alias, então. Só para ele saber qual categoria é. Mais uma vez, porque o category é o nome da namespace, então ele se perde um pouquinho. E deixa eu só corrigir o nome do nosso parâmetro. Category. Ok. Perfeito.

**[05:26]** Aqui, o que eu estou fazendo? Um método estático, que eu vou chamar só o fromCategory, passar uma categoria, que vai me retornar esse carinha montado de uma categoria, né? Baseado na categoria que eu passei. Então, aqui, para deixar o nosso use case um pouquinho mais compacto, né? Em vez desse carinha todo que eu vou precisar aqui, que eu precisaria, na verdade, antes, eu faço aqui .fromCategory e passo o category. Então ele fica um pouco melhor. Esse carinha aqui de instanciar, para mim, tranquilo instanciar aqui, né? Somente o retorno, para não ficar muito moroso e sempre ter que fazer. Aí eu coloco assim. Na época que eu fiz esse carinha aqui, a gente está tranquilo. A gente está instanciando aqui uma categoria.

**[06:12]** É até bom para legibilidade mesmo, a gente ver tudo acontecendo. Agora, esse cara aqui já é mais simples. É só mapear para o retorno. Então, pode ser um fromCategory mesmo. Simplifica um pouco. E perfeito. A gente já passou aí com o mediator, colocando o mediator, né? Eu vou vir aqui no Test Explorer. Vamos ver se continua tudo rodando bonitinho. E, bom, já estamos com 82 testes, né? Um tanto legal esse teste. E, boa, tudo passou. Na verdade, 79 agora, né? Eu não sei. Algo aqui. Ele tinha marcado 82, agora 79. Deve ser daqueles testes que a gente fez que a gente gerava quadros, né?

**[06:58]** E eu coloquei aqui, né? Eu coloquei aqui, né? Quadros, né? E eu coloquei um valor menor ali pro Data Generator, né? Eu devia ter colocado, deixado um valor menor. Então, eu diminui um pouco. Mas 79 testes, né? Já é bastante coisa aí. 79 é um número legal pro que a gente fez até aqui, né? Com 79 testes, a gente consegue garantir que o que a gente fez até aqui está bem legal. E continua tudo passando. Está tudo certinho, beleza? Acredito que nessa aula é isso, né? A gente fechou oficialmente aí, então, o nosso createCategory, o useCase, os testes, a gente fez bastante coisa legal. Já introduzimos também o Mediator. Então, agora, vamos para o nosso próximo useCase na próxima aula, beleza? Espero que você tenha gostado.

**[07:45]** E, bom, vamos que vamos até a próxima aula. Abração.

---

← [Introdução ao MediatR](../m04-use-cases-categoria/f336-m04-a10-introducao-ao-mediatr.md) · [Testes do use case GetCategory](../m04-use-cases-categoria/f336-m04-a12-testes-do-use-case-getcategory.md) →
