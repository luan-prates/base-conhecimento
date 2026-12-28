---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 21
titulo: "Implementação da listagem básica do ListGenre"
duracao: "14:30"
status: transcrita
conteudo_id: 8380
video_id: "8b72b249-5ae2-4637-a8f8-48a2d7f5f53b"
temas: []
---

# Implementação da listagem básica do ListGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Primeiro teste do ListGenres](../m08-use-cases-genre/f336-m08-a20-primeiro-teste-do-listgenres.md) · [Refactoring do ListGenres para melhor legibilidade](../m08-use-cases-genre/f336-m08-a22-refactoring-do-listgenres-para-melhor-legibilidade.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, na última aula a gente fez aqui o nosso teste, né, do ListGenerals. Inclusive o teste tá dando erro, né, não tá nem buildando. Agora a gente vai proceder com a implementação, né. Tá dando erro porque tem diversas categorias, né, que nem existem ainda, né. Aqui, ListGenerals, ListGenerals Input. E é isso que a gente vai fazer agora, ok? Então vamos lá, vamos lá na nossa application e vamos criar esses carinhas. Inclusive, deixa eu ver aqui. Application, UseCases, Generals, ListGenerals, tá certo esse cara. Bom, é isso mesmo. Vamos lá então, aqui no nosso application, né, UseCases, Generals. E não temos ainda, vamos criar o ListGenerals, ok?

**[00:45]** Add, New Folder, ListGenerals. E aqui a gente inicia criando aí, vamos primeiro criar o Output, né. Esse é um carinha que vai ser o Output, ele não vai usar o... Na verdade ele vai usar esse Common aqui, que é um objeto, mas ele vai ter uma lista desses caras. Então vamos criar primeiro aí o Output pra gente já ter ele pra depois trabalhar o Request. Alguém Request precisa de um Generic, então a gente tem que passar o Output. Então a gente vai criar ele primeiro, ok? Vamos lá. E aí vai ser o nosso ListGenerals Output, ok? Que vai ser a nossa saída aí da listagem, né. Ok, esse ListGenerals Output vai ser Public. Vamos apagar esse carinha. Ok, e esse cara, ele vai herdar, na verdade, do nosso Common aqui, PaginatedListOutput.

**[01:39]** Então vamos lá, PaginatedListOutput. E ele recebe um Generic, né, falando aí do que que ele... qual que é o objeto, que vai ser o nosso Common aqui. Aí sim vai ser o nosso GenerModelOutput. GenerModelOutput, ok? Belezinha. E aqui ele tá reclamando porque ele precisa então do nosso construtor, né. Então vamos criar um construtor aqui que vai já trazer todos os itens que a gente precisa, né. Todos os parâmetros, na verdade, e já chamar o Base com esses parâmetros, né. Então eu nem preciso implementar nada. Só o Base com esses parâmetros já vai resolver pra gente.

**[02:25]** Beleza, então. Aqui então, agora a gente pode partir pra criar o nosso Input. Então vou abrir aqui, Add, Class. Vai ser o ListGenerals Input. ListGenerals Input. E esse carinha ele vai até se parecer um pouco com o outro, né. Ele vai... vai ser Public, não vai ter esses carinhas aqui. E ele vai herdar do nosso List... PaginatedListInput. PaginatedListInput. Ok, então vamos lá, vamos trazer ele do PaginatedListInput mesmo. Ok, e aí aqui ele tá reclamando também da questão do construtor. Tá agora com o construtor aqui. Ok, e o Base sendo chamado.

**[03:13]** E aí a gente não precisa de nada aqui por enquanto. Ok, então o Input a gente já tem aqui, belezinha, né. Nosso Output também, belezinha. Ah, aqui né, faltou a gente avisar que é um E-Request, né, do Mediator. Onde o Output vai ser o ListGenerals Output. UserMediator. E ele já pegou o Output porque tá na mesma namespace, né. Então perfeito, agora vamos criar a interface aí do nosso UseCase. Interface. E essa interface será i, né, ListGenerals. Já tem aqui, vai ser Public também, Public ListGenerals.

**[03:58]** Vamos tirar esse carinha daqui. E esse cara, ele vai ser um i, RequestHandler, né, do Mediator. E aqui ele vai ser primeiro Input, ListGeneralsInput. Segundo carinha é o ListGeneralsOutput. Ok, vamos importar tudo que a gente precisa. É o Mediator. Bom, só o Mediator, ok então. Já vai ter o contrato que a gente precisa. Só pra simplificar mesmo. E agora a gente vai criar o carinha, né, de fato, que é o nosso UseCase, que é o ListGenerals. Add. ListGenerals. Ok. Esse carinha vai ser Public também, Public. Vamos tirar esses carinhas daqui. E aqui eu já falo que esse cara, ele vai implementar o nosso ListGenerals.

**[04:47]** Ok. Já vamos então implementar essa interface. Ok. Aqui ele vai ter esses dois carinhas. Certo então. Bom, a gente sabe aí que a gente vai ter uma dependência aí, que vai ser injetada por dependência, né, vai ser uma injeção de dependência, que é o nosso repositório. Então, Private. WriteOnly. E GeneralRepository. Repository. E GeneralRepository. Repository. Que vai ser o nosso GeneralRepository. Beleza. E aqui eu já vou criar aqui o nosso construtor, né, pra injetar esse cara. Ok, injetado.

**[05:34]** Vou usar o modo expression aqui. E belezinha então. Já tá injetado, né. Aqui então, o que eu vou fazer? Eu vou chamar o nosso método de search. Porém, eu acho que ainda não vai ter o search, né. Search. Ainda não tem. Você quer ainda dar um tempo? Que a gente tem ali. Opa! A gente tem aqui, né, se a gente for no nosso domain. Domain. Aqui no nosso Seedwork. A gente até tem os carinhas aqui, o SearchRepository, né. Que ele tem o SearchRepository, que tem a assinatura do nosso Search. Porém, a gente não colocou ali que o nosso i, GeneralRepository, ele implementa também essa interface. A gente não colocou lá. Então, vamos lá colocar aqui no nosso repositório.

**[06:21]** Dos repositórios. Aqui no GeneralRepository. Além dele ser um GeneralRepository, ele também é um SearchRepository. E recebe o general aqui. Ok, ele é os dois então, né. Ele também pode ter o Search. Então, agora ele vai ter o Search. Se eu for aqui por fora, lá onde a gente estava. Deixa eu voltar. Agora ele vai ter o Search aqui. Search. Ok. E vai receber um. A gente vê aqui. Seedwork. SearchRepository. Um SearchInput que ele recebe, né. Então, vamos até fazer aqui. New. Search. Na verdade, eu vou até fazer aqui. Var. Search. Opa. Search.

**[07:06]** Input. É igual a New. Search. Input. Vamos só trazer esse cara. SearchInput. Ok. E esse cara, ele recebe alguns parâmetros que a gente até tem, né. Ali no nosso... No nosso Request. E, na verdade, eu vou chamar de Input, né. Porque é o Input do nosso Using Case. Input. Ele primeiro recebe a página que eu vou buscar. Segundo momento. Ele recebe a quantidade por páginas. Input. Ponto por page. Ok. Próximo parâmetro é a busca, né. Que vai ser Input. Search mesmo. Input. Search. Ok.

**[07:51]** E o próximo ali é o OrderBy que vai ser o... Opa. Ele não pegou o Search aqui. Ah, é o Input. Search. É. Não entendi bem porque ele não pegou. O próximo é o Input. Search mesmo, né. E o último que é a ordem é o Input. Direction. Input. Direction, né. É a ordem crescente ou decrescente. Ou direção também, né. Que a gente chamou aqui. Ok, então. Então agora eu tenho o meu Search Input. Eu vou utilizar esse Search Input para fazer de fato a minha busca, né. Eu vou ter o Var. Search. Output que vai ser igual ao Age nesse cara, né. Vamos até colocar aqui o Async. Async. Então vamos lá. Agora eu tenho o meu Search Output. E eu tenho que transformar o Search Output.

**[08:36]** Opa, aqui ele também recebe, né. O meu Cancellation Token. Porque é um método assíncrono. Então a gente propaga o Cancellation Token. Ok. E agora a gente tem um Search Output, né. Um Search Output que tem um gênero, né. Então ele tem os itens ali onde tem os gêneros. Então a gente vai retornar. Return. Anew. Na verdade, List Gêneros. List. Gêneros Output. E esse novo List Gêneros Output. A gente vai preencher ele aqui com os nossos itens aí que a gente já tem, né. O Int Page aqui, na verdade, vai ser o Output. Opa, vai ser o Search Output.CurrentPage, né. Que é a página atual que eu estou buscando.

**[09:21]** O segundo carinha vai ser o Search Output. Aqui é a quantidade por página. Então continua sendo por page. O próximo carinha que a gente tem é o Total. Então Search Output.Total. Ok. Que já veio ali também. E aí a gente tem os itens de fato, né. Então eu vou pegar os nossos itens que são gêneros, né. E os nossos itens estão aqui dentro do nosso Search Output. Opa, é Atribute não, né. Search Output.Items. Aí a gente tem os nossos gêneros aqui. E a gente quer transformar esses caras no nosso List Gênero Output. Na verdade não, né. A gente quer transformar cada carinha desse no Gênero Model Output. Então eu vou pôr um Select aqui.

**[10:07]** Select. Aí ele vai pegar cada um desses carinhas. E aí eu já tenho uma função ali que faz essa transformação, né. Eu posso vir aqui. Gênero. Model. Output. Vamos ver se ele já reconhece. Ok. Gênero Model Output. From Gênero. Ok. E eu dou um To List aqui. To List. Então ele já vai transformar esse carinha numa listagem, né. To List. Transformou numa lista, né. E aí ele já faz o convert automático. Por isso que a gente vê aqui é um ERAD ONLY. Mas o ERAD ONLY, ele consegue já receber esse carinha aqui. Ok, então. Então, beleza. Peguei um Search. Eu recebi aí o meu Input, na verdade, né. O meu Paginated List Input.

**[10:56]** Paginated List Input, né. Mas aí eu acabei criando uma classe dele, né. Que foi o List General Input, que vem com meus dados. Então, eu crio um Search Input novo aqui com esses dados. Faço meu Search. Feito meu Search, retorno um Search Output. Esse Search Output eu preencho aqui e retorno. Então, acredito eu que tá ok aqui. Vamos ver se agora vai rodar. Vamos ver se não faltou nada ali. Use case could not be found. É, acho que faltou aqui. Use case List Generals. Vamos ver. Ah, tá. É, acabei nem colocando o Use Case aqui também. Colocar. Vai ser Use Case aqui, né. Use Case. Vai ser Full Cycle. CodeFlix. Catalogue.

**[11:41]** Application. Use Cases. General. List Generals. Isso. Aqui que é o nosso Use Case. Nosso ELLIS. Use Case. E aí a gente vai colocar aqui. Falta o Use Case. É, é isso. Restante aparentemente tá ok. Vamos tentar rodar pra ver. Opa, deu uma falha. Vamos ver. Inverted Cache exception. Unable to cache objects of System Collection Generic List. To type System Collection Generic List.

**[12:30]** Entity Genre. Descarinha verde. Column. Genre Model Outputs. Ele não conseguiu converter. Ah, ele não conseguiu converter aonde? List Genres. Line 50. Vamos ver. Foi aqui, né? List. Domain. E... Ah, é verdade, né? É que esse Output aqui, ele é o Output do meu List Genres, né? Ele não vai retornar um Genres mesmo. Ele não vai retornar a entidade, né? Não é legal a gente retornar a entidade do nosso Use Case. Ele vai retornar aquele Output Model. O cara que realmente vai ter as entidades, vai ser o nosso... O nosso repositório mesmo. Ele vai retornar as entidades. Uma lista com as entidades para o nosso Use Case.

**[13:16]** Mas o nosso Use Case mapeia para o Model Output antes de voltar. Então, esse cara aqui, na verdade, ele é o nosso... Genre Model Outputs. Isso mesmo, né? Genre Model Outputs. Ok, vamos tentar trazer ele aqui. Isso. E agora sim, vamos rodar novamente. Agora ele vai conseguir converter esse cara. Tem que conseguir. Boa! Ah, e é isso aí, então. O nosso primeiro teste, que era a listagem básica. Eu passei ali, eu moquei o retorno. Então, aqui eu não tenho que me preocupar com coordenação, etc. Porque eu que dei o retorno. Então, o que eu tenho que verificar mesmo é se o mapeamento, se o Use Case seguiu os passos certinhos.

**[14:01]** Se o mapeamento foi ok. Se ele chamou, de fato, o Search, passando tudo que eu esperava que ele passasse. E, de fato, foi o que aconteceu. Então, tudo certinho aqui. Beleza. E na próxima aula a gente parte para os próximos testes, para estar finalizando o nosso List Genres. E também, por consequência, estar finalizando a parte do Application, o nosso Application e os Use Cases referentes ao nosso Genre. Beleza? Muito obrigado por estar comigo mais uma aula e até a próxima. Abração. Valeu!

---

← [Primeiro teste do ListGenres](../m08-use-cases-genre/f336-m08-a20-primeiro-teste-do-listgenres.md) · [Refactoring do ListGenres para melhor legibilidade](../m08-use-cases-genre/f336-m08-a22-refactoring-do-listgenres-para-melhor-legibilidade.md) →
