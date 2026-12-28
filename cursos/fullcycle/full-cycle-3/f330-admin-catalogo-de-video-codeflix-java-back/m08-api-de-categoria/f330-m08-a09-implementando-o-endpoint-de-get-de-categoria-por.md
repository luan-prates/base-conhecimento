---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 9
titulo: "Implementando o endpoint de get de categoria por id"
duracao: "14:10"
status: transcrita
conteudo_id: 8522
video_id: "7f03c294-5f0f-48d6-b3fa-db71068895d6"
temas: []
---

# Implementando o endpoint de get de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Testes integrados do endpoint de get de categoria por id](../m08-api-de-categoria/f330-m08-a08-testes-integrados-do-endpoint-de-get-de-categoria.md) · [Implementando o error handler para not found exception](../m08-api-de-categoria/f330-m08-a10-implementando-o-error-handler-para-not-found.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E, bom, dando continuidade aqui, agora a gente vai implementar, de fato, o nosso get-by-edit. Mas antes, tem um detalhe aqui. Esse twistring aqui, vamos tirar ele, porque o delete-edit vai estar nulo. Então, esse cara aqui não faz sentido. E aí, se a gente tentar dar um twistring aqui, ele vai quebrar no pointer. Ele provavelmente até deve ter quebrado em algum lugar postado no pointer. Bom, vamos lá. Vamos implementar, primeiro de tudo, o category API. A gente tem os métodos que a gente já tinha criado. Agora a gente vai criar o get-by-edit.

**[00:45]** Então, vamos colocar aqui, lá embaixo. Vamos lá. Então, category-output. Na verdade, é category-API-output. Esse cara ainda não existe. A gente vai criar. Get-by-id. E aí, ele vai ser o quê? Ele vai ser um get-mapping, com a URL sendo apenas id. Lembrando que eu não preciso pôr o barra aqui. Pode pôr? Pode pôr, mas não é obrigatório. O próprio Spring já coloca. A gente pode também colocar o primeiro aqui. Então, consumes e produces. Já é padrão o JSON, mas vamos colocar aqui.

**[01:41]** E a gente também já pode pôr as nossas anotações de documentação. Então, operation, summary, get a category by its identifier. E a gente pode colocar também as possíveis respostas. Então, 200. Category retrieved successfully. 422, acho que talvez nem tem. Vamos mudar esse cara para 404.

**[02:28]** Category was not found. 1501, internal server error. Ok. Então, vamos criar esse nosso model de resposta. Então, vamos vir até aqui. Category API output. Deixa eu colapsar. Ele vai ser um record class. E aqui a gente vai colocar todas as nossas propriedades. Então, vamos colocar aqui name, description, executive e vamos colocar as outras três. Instant, created at, deleted e updated.

**[03:14]** Então, updated, deleted. Beleza. Então, aqui vai ser created at, updated at, deleted at. Ai, tá faltando uma aqui que é o ID. Show de bola. Agora a gente pode falar que ele devolve esse cara e tá faltando também o nosso parâmetro de entrada. Então, a gente não falou que na URL ele recebe um ID. A gente tem que receber esse ID na assinatura do nosso método. Como que a gente faz isso? Arroba path variable. Esse cara vai fazer o bind do ID pra gente, pra esse string. A gente pode até colocar aqui também o name identifier aqui.

**[04:01]** Show de bola. Vamos até o nosso controller. Ele vai estar reclamando porque ele ainda não tem esse novo método. Então, vamos implementá-lo aqui. Final. Vamos criar aqui também. Vamos injetar o private final getByIdUsingCase. Vamos colocá-lo aqui no nosso construtor. Da mesma forma que a gente fez com o de baixo. Então, dis igual a objectRequiresNoneNull. Show de bola. Aí aqui no nosso método a gente vai chamar esse cara. Então, dis.getCategoryByUsingCase. Execute. E ele recebe um ID.

**[04:53]** Ele recebe a string ID. Ele retorna o CategoryOutput. Então, a gente vai converter o CategoryOutput para um CategoryApiOutput. Então, como é que a gente pode fazer isso? Existem várias maneiras. A primeira é basicamente a gente criar aqui no nosso CategoryApiOutput um construtor. Recebendo esse cara. Mas a gente já fez isso várias vezes. Então, eu vou fazer de outra maneira. Vou vir aqui dentro do PackageCategory. Vou criar um Package novo chamado Presenters. E vou criar aqui o CategoryApiPresenter.

**[05:44]** Esse cara vai ser um cara útil. Então, eu vou colocar ele como uma interface. Eu já ensinei vocês a criar classes úteis. Então, como classe mesmo. Então, é basicamente, só pra você não relembrar. Você tem que pôr um final aqui. Pra que ninguém estenda dessa classe. E você tem que colocar um construtor privado. Pra que se alguém forçadamente estender não consiga instanciar a classe. Essa é uma maneira. Uma outra maneira de criar úteis também é definindo a interface. E aí você cria ou métodos estáticos aqui, que é o nosso caso. Então, CategoryApiOutput.

**[06:31]** Present. Final. CategoryOutput. Output. E aí aqui a gente vai retornar o CategoryApiOutput passando todos os parâmetros. Então, Output.Name. Output.Description. Output.Exec. Output.CreatedAt. Output.Deleted. E o Output.Value.

**[07:21]** Essa é uma maneira. Existem outras maneiras também. A gente poderia definir aqui, em vez de ser um método estático, a gente poderia definir uma propriedade. Então, vamos definir uma propriedade que seria uma function que recebe CategoryOutput e retorna CategoryApiOutput. Então, Present. E aí a gente tem a implementação que é basicamente Output fazendo a mesma coisa aqui. Vou quebrar uma linha aqui. Igual. Fazendo a mesma coisa. Ambos funcionam corretamente. Como é que a gente chama esses caras? A gente vai chamar aqui CategoryApiPresenter.Present.

**[08:09]** Ou .Present com a nossa função que a gente tem que chamar .Apply aqui. Então, vai funcionar do mesmo jeito. Dá até para fazer diferente. Dá até para fazer o seguinte. O .Apply ser o id. E .Compose ser o nosso método execute. Está vendo? Aí começa a ficar mais funcional. Então, o que ele basicamente está fazendo? Como isso aqui é uma função, eu estou falando. Primeiro você chama a função do .Compose. E depois, com o resultado dessa função, você chama essa daqui. E aí aplica o id, que é o parâmetro inicial. E também dá para colocar mais coisa aqui. And then.

**[08:54]** Então, se eu quisesse fazer uma outra função map. Se eu quisesse converter o nosso caso de uso aqui. Para esse use case. Para estender ele de uma função, eu também consigo. Implementar a function. Também dá para fazer de várias maneiras diferentes. Para esse cenário aqui mais simples, eu vou fazer o básico. Então, Category.API.Presenter.Present. E a informação aqui. Estou de bola? E aí eu vou apagar esse carinha. Vou deixar só o método estático. Bom, beleza. Então, o nosso getByEdge está implementado. Vamos ver os nossos testes. Se eles vão passar ou o que vai acontecer. Vamos primeiro executar esse aqui, que é o cenário feliz.

**[09:43]** E aí depois a gente implementa o cenário triste. Beleza, o cenário feliz não passou. Vamos só ver o seguinte. Porque esse cara aqui está faltando aqui embaixo. A gente acabou esquecendo de colocar. Só que aqui não é o then return. É o then throw. Then throw o que? Then throw. Opa. Essa domain exception aqui. Hoje ela está meio solitária. A gente até deve convertê-la em uma querida classe específica para ela. Ela está muito genérica aqui. Mas a gente já volta aqui.

**[10:29]** Então vamos ver o que quebrou nesse método de cima. And isOK? Não, não é OK. IsNotFound? Opa, não, pera aí. Não, pera aí. É isOK. A gente já está no método correto. Vamos ver o que que ele reclamou aqui. Is415. Status? 415? Vamos ver. Por que que ele retornou um 415? GetById? OK. Passou o id. Performa. Vamos ver se ele chegou a bater no nosso controller aqui. Tá, ele nem bateu aqui no nosso controller.

**[11:18]** Vamos ver o porquê. Como é que está aqui? GetMapping? Id? PathVariable? GetById? Tá. Vamos ver como é que está a requisição. RequestCategories? URL? Parameters? Ah, tá. MethodMediaNotSupported. O que aconteceu? Como a gente falou aqui que a gente está recebendo ConsumesApplication.json e eu não mandei o ContentType.json, ele está reclamando disso. Por isso que ele não deu o match. Então, o que que a gente pode fazer? A gente pode tirar esse cara. Ou... Tá vendo? Agora deu o match. Ou... Vamos voltar lá. Deixar ele aqui. E no nosso teste, colocar esse cara aqui no nosso request.

**[12:05]** Então, ContentType. Application.json. Ele recebe um ContentType mesmo. Beleza. Então, são as duas maneiras. Então, vamos executar de novo para garantir que está funcionando. Existem essas duas maneiras. Vamos deixar esse cara aqui, porque daí força todos os consumidores a enviar o header, né? Realmente, o que eles esperam. O que eles deveriam estar enviando e que provavelmente a gente vai retornar. E aí, inclusive, aqui na response, a gente pode também verificar. header.contenttype. E aí, application.mediatype.

**[12:52]** Application.json. E aqui, a gente também pode colocar um outro header, que é o accept. Que é também falando, ó. Aceito application.json. Tá vendo? Porque assim, dessa maneira, o Spring sabe. Ah, beleza. É tudo o que a gente forçou que só vai retornar application.json, né? Mas é uma outra maneira de haver um content negotiation. O cliente está falando, ó. Eu aceito o json. O Spring vai interpretar e vai devolver application.json, então. Beleza? Vamos rodar o nosso teste novamente, para garantir que está tudo passando. E os asserts continuam bonitos. Show de bola. Então, já temos todos os asserts aqui. O que foi retornado. É isso. Agora, vamos executar o nosso teste aqui, ó. O erro. O cenário de erro. E o cenário de erro, ele não passou.

**[13:41]** Vamos ver o que ele não... Ah, tá. Is not found. Mas foi um precondition fail. Por que foi um precondition fail? Porque a gente não tem um error handler correto. O nosso error handler de domain exception, lembra que a gente criou? O nosso domain exception aqui, ele está sempre retornando no processo aboente. Então, a gente tem que corrigir esse cara. E nós vamos corrigir esse teste na próxima aula. Obrigado até aqui. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de get de categoria por id](../m08-api-de-categoria/f330-m08-a08-testes-integrados-do-endpoint-de-get-de-categoria.md) · [Implementando o error handler para not found exception](../m08-api-de-categoria/f330-m08-a10-implementando-o-error-handler-para-not-found.md) →
