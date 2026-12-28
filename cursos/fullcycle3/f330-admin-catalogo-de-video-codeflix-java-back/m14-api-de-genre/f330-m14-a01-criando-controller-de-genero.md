---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 1
titulo: "Criando controller de gênero"
duracao: "14:40"
status: transcrita
conteudo_id: 8865
video_id: "e367178d-4629-4226-94ec-8c98749dfc58"
temas: []
---

# Criando controller de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Testes integrados do caso de uso de listagem de gêneros](../m13-testes-integracao-usecases-genres/f330-m13-a07-testes-integrados-do-caso-de-uso-de-listagem-de.md) · [Testes integrados do endpoint de criação de gênero](../m14-api-de-genre/f330-m14-a02-testes-integrados-do-endpoint-de-criacao-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar finalmente a API de GenRA. Então, vamos lá. O que a gente tem que fazer? Se vocês ainda se lembram, se vocês se recordam como é que a gente expõe um caso de uso, como é que a gente expõe regras de negócio para o mundo externo. Uma das opções é criar uma REST API. Então, a gente vai criar aqui uma nova API que vai se chamar GenRA API. Vai ser uma interface. Lembrem-se, a gente está fazendo um esquema de separar as annotations na interface e a implementação na controller. Então, o que a gente vai pôr aqui? Request mapping, obviamente. Então, o valor vai ser GenRAS, que vai ser o path, o qual a nossa URL vai estar dentro do caminho de uma URL REST.

**[01:01]** E a gente vai também documentá-lo. Então, vamos colocar aqui uma tag do Swagger V3. Então, vamos colocar aqui que vai ser GenRA. Legal. Agora a gente vai começar a criar os métodos da nossa interface, que vai ter as annotations do Spring, as annotations da documentação e esses caras o Spring vai usar para fazer o bind para uma request HTTP que chegar para o nosso servidor. Sem novidade aqui. Então, vamos começar. Primeiro, ResponseEntity. Vamos deixar de interrogação. Create, que vai ser o método de criar um novo gênero. E ele recebe aqui. Então, RequestBody. E ele recebe um objeto que ainda não tem. Ele vai receber um CreateGeneraRequest.

**[01:53]** Então, a gente já vai criar esse cara. Para facilitar, a gente aproveita e vamos criar todos os models. Então, vamos vir aqui dentro de Infrastructure ainda. Vamos no package GenRA e vamos criar o package chamado Models. Legal. Aqui nesse cara, a gente vai criar todos igual a gente criou aqui para o Category. Então, vamos só usar aqui para nos basear no nome. Então, é GenRA. Eu vou até copiar esse comecinho porque ele vai ser praticamente para tudo. Então, GenraListResponse. Vamos criar aqui GenraResponse, que vai ser o do GET. A gente vai criar o CreateGenraRequest. E, por último, o UpdateGenraRequest. Legal.

**[02:47]** Agora, vamos no primeiro aqui, que é o CreateGenraRequest. Ele vai ser um record. E aí, ele vai ter aqui StringName. Então, vamos por aqui o nosso JSONProperty para fazer o bind do JSON que vier é NAME. Como esse cara é uma palavra simples, não é composto, tipo, CategoryIds, por exemplo, eu não precisaria ter o JSONProperty. Mas, como a gente já vai colocar, vamos já deixar para todos, para ficar mais parecido. Então, eu vou duplicar essa linha três vezes. Esse último aqui é o IsActive. E esse aqui é o Categories. Legal. O Categories, ele vai vir num JSON chamado CategoriesUnderlineId. E o IsActive vai ser IsActiveMesmo. Beleza. Então, aqui, na verdade, a gente pode deixar só ActiveMesmo.

**[03:52]** Beleza. Então, já fizemos o... Faltou só colocar uma listinha aqui. Então, lista de String, que vai ser as nossas categorias. Beleza. Vamos copiar isso aqui, porque o do Update vai ser a mesma coisa. Então, vamos converter para Record. E vamos colar aqui. Beleza. E agora, a gente vai fazer, então, o do Response. Então, converter para Record. E vamos começar a colocar aqui todos os atributos. Então, deixa eu colar esses aqui, porque esses aqui vão ser parecidos. Então, o nome também vai ter. Antes do nome, a gente vai ter o identificador. Então, o ID. Depois, as categorias. Aí, o IsActive. Opa, o IsActive... Eu acabei esquecendo de mudar aqui. Então, o IsActive, ele é do tipo Boolean. No Update, a mesma coisa. Eles são do tipo Boolean. Beleza. Então, ok. Agora tá correto. Então, aqui, vamos corrigir também. BooleanIsActive.

**[04:56]** E agora, vem as propriedades de auditoria. Então, CreatedAt, que é do tipo Instant. Show de bola. Deleted e o Updated. Então, o UpdatedAt e o DeletedAt. E aqui, a gente precisa também corrigir. Então, CreatedAt, UpdatedAt, DeletedAt. Bacana. Então, eu vou copiar esse cara aqui, porque o do ListResponse vai ser muito parecido. A única diferença é que na lista, a gente não precisa devolver as categorias e também não precisa devolver a última data de atualização.

**[05:46]** Então, pronto. Vai ser apenas isso. Agora sim, a gente consegue continuar aqui com o nosso cadastro. Então, CreateGeneraRequest. Então, Input. Beleza. Agora, a gente vai documentar esse cara também e anotar que ele é um PostMapping. Então, ele consome MediaTypeApplicationJsonValley e ele produz também o ApplicationJsonValley. Além disso, ele vai ser Operation. Então, vamos colocar aqui o nome, o descritivo do que é esse método. Então, Summary. Create a New Genre, pra ficar bonitinho lá no Swagger. E vamos colocar aqui, então, os tipos de resposta. Desse tipo de resposta, a gente pode copiar o da categoria, porque não vai mudar. Então, pra gente encortar mais o tempo, vamos copiar esses caras aqui.

**[06:50]** Na verdade, são estes aqui. E vamos trazer pra cá. Então, 201. Opa, eu copiei os errados. Esses aqui. Beleza. Então, 201, CreatedSuccessfully. 422, EvalidationErrorWasThrown e 500, InternalServerErrorWasThrown. Ok. Então, vamos pro próximo. O próximo agora é o List. Então, ele vai retornar um ListGeneraOutput. Opa, na verdade é GeneraListOutput. Beleza. Então, List. E esse cara tem alguns bons parâmetros aqui. Então, vamos começar a colocá-los.

**[07:42]** O primeiro deles é o Search. Então, vamos lá. Final. A gente nem precisa colocar Final aqui, porque é a interface. A gente vai pôr depois lá. StringSearch. Ah, como esse cara também é a mesma coisa, vamos agilizar e vamos pegar aqui o do próprio de categoria. Vamos copiar os parâmetros, não vai mudar nada e vamos trazer pra cá. Beleza. E aí ele é um GetMapping, a gente não precisa colocar nada nele. Ele também tem um Operation, cuja descrição é ListAllGenerousPageNated. E os tipos de respostas, API Responses, Value igual API Response. Então, o primeiro, ResponseCode, 200, Descrição, ListedSuccessfully. Legal. Vamos pros outros então. Aí depois a gente tem o 422, a InvalidParameterWasReceived.

**[08:51]** E por último o 500, que é o famoso UninternalServerErrorWasThrown. Então, deu algum erro totalmente inesperado. Beleza. Ah, esse aqui não é Output, é Response. Show de bola. Agora vamos pros demais. Então, GetById, ele vai retornar um GeneralResponse, GetById, e ele vai receber aqui um PathVariable com o nome id e a string id aqui.

**[09:36]** Então, ele é um GetMapping com o valor id. Legal. Operation. Opa, e aqui a gente pode falar que ele produces MediaType ApplicationJsonValley. Operation, Summary, Get a GenreByItsIdentifier. Show de bola. E o Produces, vamos copiar o Produces aqui do categoria, porque esses caras não variam, não tem muito segredo. Então, copiar aqui e a gente só muda aqui pra Genre. Legal. Agora vamos pro próximo. Então, agora sim é o PutMapping. Então, ResponseEntity de genérico, vai ser UpdateById.

**[10:43]** Ele vai receber o PathVariable, pra fazer o bind do identificador que veio na rota. E ele vai receber um RequestBody, vai receber no Body um UpdateGeneraRequestBody. Legal. Agora, vamos copiar aqui esses caras também, pra facilitar. Não tem muito segredo, não vai mudar nada. E a gente só muda esse cara pra Genre, e esses dois caras pra Genre. Show de bola. Agora vamos pro último, mas não menos importante, o VoidDeleteById. Então, ele recebe o PathVariable, NameId, StringId. Vamos lá no CategoryApi, copiar esses caras, trazer pra cá.

**[11:43]** DeleteAidGeneraByIdentifier e GeneraDelete. Ok. Perfeito. Então, trouxemos todos os métodos. Deixa eu só ver se tem alguma coisa não. Beleza. Então, agora a gente pode criar o nosso controller. GenreController, e ele recebe a notation de RESTController, e ele implementa a GenreApi. Vamos colocar todos os métodos aqui, mas por hora, a gente não vai implementar nada. A gente vai começar fazendo os TDDs pra depois implementar. Agora, só vamos finalizar a aula colocando os Finals em tudo.

**[12:56]** É isso. Por hora, a gente não vai além. Na verdade, o seguinte, tem um cara que é importante a gente já fazer, que é o Presenter. Da mesma forma que a gente fez o de categoria, a gente vai fazer esse cara pro Genre. Então, eu vou copiar e colar ele aqui, que a gente também vai precisar dele. Só vou mudar o nome pra GenreApiPresenter, e aqui vai ser GenreResponse, recebendo um GenreOutput. Vamos corrigir isso aqui, ele não tem esse cara, ele tem categorias.

**[13:42]** E aqui a gente vai mudar pra GenreListResponse, e ele recebe um GenreListOutput. E aqui a mesma coisa, e aqui a categorias. Ah, o nosso ListOutput não tem o ID, então, importante. Vamos colocar aqui o ID, e aqui a Genre.getID.getValue. Legal. Tá trocado esses caras? Deixa eu só ver. Ah tá, aqui o Response não tem categorias. Beleza, pronto, agora sim. Presenter já criado, a API já criada, o Controller já criado, então estamos prontos pra começar a fazer o TDD e o método individual de cada um dessa nossa API.

**[14:36]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de listagem de gêneros](../m13-testes-integracao-usecases-genres/f330-m13-a07-testes-integrados-do-caso-de-uso-de-listagem-de.md) · [Testes integrados do endpoint de criação de gênero](../m14-api-de-genre/f330-m14-a02-testes-integrados-do-endpoint-de-criacao-de-genero.md) →
