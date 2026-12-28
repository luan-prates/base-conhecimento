---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 5
titulo: "Testes integrados do endpoint de criação de categoria"
duracao: "11:14"
status: transcrita
conteudo_id: 8518
video_id: "af612912-f023-46f0-859c-7082ec333a7d"
temas: []
---

# Testes integrados do endpoint de criação de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Criando a estrategia para testes integrados de controller](../m08-api-de-categoria/f330-m08-a04-criando-a-estrategia-para-testes-integrados-de.md) · [Implementando o endpoint de criação de categoria](../m08-api-de-categoria/f330-m08-a06-implementando-o-endpoint-de-criacao-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai criar o primeiro TDD do teste do Endpoint de criação de categoria. Então, apertem os cintos e bora lá. Primeiro, a gente já deixou um testezinho dummy aqui, que é o teste, então vamos renomeá-lo para um nome mais decente. E eu vou pegar aqui do nosso CreateCategoryUseCaseIntegrationTest Eu vou copiar esse nomezinho aqui, e na verdade eu vou copiar até mais coisas. Eu vou copiar isso aqui tudo, vou substituir, e aí a gente vê o que a gente vai usar. Então, GiveAValidCommand, when calls CreateCategory, should return CategoryId.

**[00:48]** Ok, então a gente tem aqui Films, Description, ok, não temos integração, então a gente não precisa verificar que não tem nada no banco. Aqui ele tem um comando, beleza. Aqui UseCase, a gente não tem UseCase, também não temos isso, também não temos isso, nem isso, e beleza, isso aqui tudo também a gente remove. Então, o que a gente vai fazer aqui, primeiro de tudo? Eu vou mostrar pra vocês como é que a gente usa o MockMVC pra simular um post, que é o nosso recurso, lá pro nosso controller. Então vamos lá, dis.mvc.perform, então ele vai performar uma ação. Que ação? Vamos criar aqui em cima essa ação.

**[01:33]** Você vai utilizar a classe chamada MockMVCRequestBuilders, tá vendo? Aprenda esse nome, MockMVCRequestBuilders, com S no final, que é normalmente as classes úteis que ajudam no sector de métodos. Aprenda esse nome porque você vai usar muito, principalmente fazendo esses testes de controller, é muito, muito, muito, muito. Então MockMVCRequestBuilders. O que a gente vai usar? Post. Então vamos fazer um post para a barra Categories. E o que a gente vai passar de ContentType? ContentType, vamos passar um application JSON. E que JSON que a gente vai enviar? Bom, a gente vai enviar um content, um content que é o conteúdo, content type não, um content, que é justamente o nosso conteúdo. E quem que a gente vai enviar?

**[02:30]** Bom, a gente poderia colocar o command, o command poderíamos colocar, mas não vamos usar o command. Por quê? Porque este command está dentro de application. E aqui a gente não tem anotações como JSONProperty, que é o bind da API. Então a gente vai criar um cara novo, vamos abrir aqui o nosso project, vamos até a parte do source main, Java, Category, vamos criar aqui um cara chamado PackageModels, e vamos criar um cara novo, que vai ser um record, createCategoryAPIInput.

**[03:21]** Então esse cara, ele vai ser quem a gente espera no nosso contrato com a nossa API. E quem que a gente espera então? A gente espera string name, a gente espera uma string description, e a gente espera um boolean, então vamos colocar aqui como maiúsculo, active. E aí, aqui tem um grande truque. Então o front-end, ele não vai mandar como active, ele vai mandar como isActive. Então vamos usar aqui uma anotação chamada JSONProperty, para definir como vai ser essa anotação, fazendo esse atributo com o bind do JSON.

**[04:10]** Então esse cara aqui é name, como esse cara ele está como, ele é camel case, mas ele não tem uma segunda palavra, não faria diferença a gente colocar. A gente pode simplesmente não colocar, mas vamos colocar porque esse aqui precisa, o isActive precisa. E aí você pode estar se perguntando, eu não poderia configurar o ObjectMapper da aplicação para fazer isso? Sim, e a gente vai fazer na próxima aula a configuração do ObjectMapper especificamente. Mas tem um pequeno detalhe, gafanhoto, que as classes records, elas ainda não estão funcionando muito bem com o bind de snake case com o nosso querido ObjectMapper.

**[04:56]** Então é interessante a gente declarar aqui o próprio JSONProperty, especificando qual é o nome da propriedade. Combinado? Então é apenas por isso que a gente está declarando aqui. E beleza, então declaramos esse cara aqui, agora a gente vai passar, a gente não vai passar um command, a gente vai passar este carinha aqui, A gente vai passar direto assim? Não, a gente precisa de quem? Do ObjectMapper. Então, por hora, vamos fazer o seguinte, vou injetar aqui o ObjectMapper, o mapper da aplicação, e a gente vai usar ele. Então, dis.mapper.writeValueAsString ou AsBytes, aqui é indiferente, ele aceita os dois, mas vamos colocar AsString.

**[05:49]** E esse cara, ele lança um exception, então vamos colocar aqui no nosso método, que ele faz um throws de exception mesmo. Como é um método de teste, não tem problema. Beleza, então é isso. Fizemos aqui o post, então final var request, então esse cara é quem a gente vai passar para o perform, e o perform vai performar, como o nome já disse, esta requisição aqui. E aí, o que a gente pode colocar aqui depois do perform? Então, ele tem alguns caras, tem o endExpect, endDo, endExpectedAll, e tem o endReturn. A gente vai utilizar por hora, primeiro o endDo, e quem que a gente vai colocar aqui?

**[06:36]** Quando ele recebe um ResultHandler? ResultHandler, mockMvcResultHandlers.log, ou log, ou print, tanto faz. Vamos colocar aqui o print, vou importar estaticamente, e agora a gente pode endExpectAll, então aqui a gente vai passar uma lista de predicados. Então, o que a gente espera, por exemplo? Vamos lá, mockMvcResultMatchers, agora a gente vai usar o matchers e não o handler, esse aqui é o matchers, a gente vai colocar aqui statusIsCreated. Então, esse é um cara que a gente espera, vamos importar estaticamente aqui para o...

**[07:23]** Opa, peraí. Vamos importar estaticamente aqui para que a gente possa, com o autocomplete, ser mais prático. Qual outro a gente espera? A gente espera também que o header, esse cara aqui, mockMvcResultMatchersHeader, ponto, ponto não, né? Qual é a propriedade, então string, a gente espera que volte um header chamado location, com o valor, barra, categories, barra, 1, 2, 3, beleza? E esse 1, 2, 3 vai vir da onde? Bom, esse cara a gente precisa mockar. Então, lembra que a gente injetou o mockbin aqui? Vamos utilizá-lo.

**[08:08]** Aqui a gente vai usar do, ou melhor, when mockito.when createExecute com N mesmo, não tem problema, né? Deixa eu fazer o importe estático aqui para ficar fácil de importar o N. Then return, a gente tem que retornar um header, lembra? Então, um header de api.write, vamos fazer o caso feliz, vou importar estaticamente o write, e aí ele espera um retorno, que é o retorno do nosso caso de uso, que é um categoryOutput. Então aqui, new, categoryOutput, e ele recebe uma categoria, tá vendo?

**[08:53]** Só que esse cara, a gente não precisa necessariamente devolver uma categoria inteira, a gente pode também criar um outro construtor que recebe apenas o id da categoria. Então, vamos lá, categoryId, id, e aí ele devolve aqui o id, e a gente vai usar esse cara aqui, .from categoryId 1, 2, 3, que é o que ele está esperando ali embaixo. Ficou de bola. Então, vamos executar o nosso teste. Ah, calma aí, antes de executar o nosso teste, a gente precisa do verify, né?

**[09:39]** Aqui a gente colocou N, então é importante a gente verificar. Vamos colocar verify, createUseCase times 1, eu espero que só tenha sido chamado uma única vez o método execute, com argdet, então a gente vai utilizar, fazer um verify do argumento que ele recebeu, e a gente vai apelidar de cmd, como se fosse um command, e aqui a gente vai colocar, vou quebrar uma linha, então todas as verificações. Quais são as verificações? Vamos lá, objects, igual a gente fez para os caras, equals expectedName, igual a comand.name, que mais?

**[10:24]** ee, expectedDescription, comandDescription, e ee aqui embaixo, expectedIsActive, com o isActive aqui. Show de bola. Vamos executar o nosso teste? Executa o nosso teste, o primeiro teste do TDD, então lembrando que no TDD o primeiro passo ele vai ficar red, vai ficar vermelho, porque ele nem tem a implementação, então o nosso teste quebrou, e agora, opa, beleza, o teste está quebrado, então agora a gente vai, na próxima aula, começar a implementação de fato, e corrigir esse nosso teste.

**[11:11]** Combinado? Vejo vocês então na próxima aula.

---

← [Criando a estrategia para testes integrados de controller](../m08-api-de-categoria/f330-m08-a04-criando-a-estrategia-para-testes-integrados-de.md) · [Implementando o endpoint de criação de categoria](../m08-api-de-categoria/f330-m08-a06-implementando-o-endpoint-de-criacao-de-categoria.md) →
