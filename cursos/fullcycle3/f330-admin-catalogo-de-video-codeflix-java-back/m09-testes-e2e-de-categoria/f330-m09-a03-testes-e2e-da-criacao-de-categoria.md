---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de categoria"
aula: 3
titulo: "Testes e2e da criação de categoria"
duracao: "15:01"
status: transcrita
conteudo_id: 8591
video_id: "b277a83e-4137-4fca-9e16-7865ab0dabef"
temas: []
---

# Testes e2e da criação de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de categoria](f330-m09-testes-e2e-de-categoria.md)

← [Criando a estrategia para testes e2e com testcontainers](../m09-testes-e2e-de-categoria/f330-m09-a02-criando-a-estrategia-para-testes-e2e-com.md) · [Testes e2e da listagem de categoria](../m09-testes-e2e-de-categoria/f330-m09-a04-testes-e2e-da-listagem-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai começar o nosso primeiro testezinho, o teste end-to-end, que é o teste de criar uma categoria. Se a gente pensar no fluxo do usuário, ele vai basicamente entrar na tela de listar categorias. Provavelmente vai estar vazio. Ele vai criar uma categoria nova, aí depois vai voltar pra listagem, vai listar de novo todas as categorias. Depois ele pode editar a categoria, depois ele pode fazer filtros na categoria. A gente vai fazer todos esses testes. E por último, deletar a categoria. Então, a gente vai fazer todos esses testes end-to-end, mas vamos começar primeiro criando o de criar uma categoria. Então, vamos lá.

**[00:53]** A gente já tinha deixado um testezinho pronto aqui na última aula, o testworks. Eu vou só renomear esse teste e começar daqui mesmo. Então, vamos começar. Em vez de ser given no end-end, vamos mudar um pouco agora pra ser pensado no caso de uso mesmo. Então, vamos lá. As a catalog admin, I should be able to create a new category. Show de bola. Então, é um caso de uso. Como um administrador de catálogo, eu deveria ser possível criar uma categoria. With valid values. Então, com os valores válidos.

**[01:43]** Esse cara a gente pode deixar pra garantir que sempre tá rodando o container antes do nosso teste, não tem problema. E aí a gente vai pro nosso queridinho createCategoryUserCaseIT, apenas pra copiar esses caras aqui. Vamos vir aqui. Beleza. Esse cara pode ser importante também pra gente verificar. Além de que, vamos injetar aqui dois caras importantes. DerivateMockMvc. Acabou não injetando no anterior. Deixa eu só ver como é que a gente tá usando aqui.

**[02:30]** CreateCategoryCategoryCpyTest. A gente tá chamando de MVC mesmo. Então, MVC com auto-aliased. E o último cara é o CategoryRepository. Que é a instância final pra interagir com o repositório pra gente eventualmente verificar se tem informação do banco persistido ou não. Por exemplo, aqui a gente garante que não tem nada persistido no banco. Beleza. Então, agora o que a gente vai fazer aqui? A gente já tem os parâmetros corretos. Então, vamos criar um métodozinho helper chamado GivenACategory.

**[03:24]** E aí a gente vai passar aqui os parâmetros. DescriptionExpectedIsActive. E esse cara, ele vai retornar um ID. O ID da categoria recriada. Esse métodozinho é um métodozinho helper. Apenas pra que a gente possa reutilizar em mais métodos. Vai ser um pouquinho mais fácil. String aName, final, string aDescription, final, boolean, is. Ok. E aí o que a gente vai colocar nesse nosso GivenACategory?

**[04:17]** É basicamente o que a gente já fez com o teste de API lá. Não tem muita novidade. A gente vai fazer da mesma maneira que a gente está fazendo lá. Então, como é que é? Vamos lá. new CreateCategoryRequest. Passando esses caras. aName, aDescription, isActive, finalVarRequest. Beleza. Vamos criar aqui a nossa request. mockMvcRequestBuilders.Posts.Categories. A gente vai colocar aqui ContentType, MediaType, ApplicationJSON.

**[05:04]** Content. A gente vai utilizar o nosso JSON.WriteValueAsString. Passando a request. Então, finalVarARequest. É adicionado como um método estático. Esse cara aqui, eu vou adicionar um RequestBody. Só pra não confundir. ARequestBody, gerando um ARequest. Beleza. Agora, vamos fazer a chamada de fato. condis.mvc.performARequest.

**[05:49]** E aí, a gente vai fazer até um expect aqui. Na verdade, a gente vai deixar esse cara com os expects pra fazer aqui em baixo. ExpectStatusMockMvcResultMatchers.Status.IsCreated. Vamos colocar aqui. E aí, depois que a gente verificar o create, a gente vai utilizar o endReturn.getResponse.getHeader.

**[06:44]** A gente vai utilizar o header aqui. Chamado location. E a gente vai fazer um replace de //categories. // pra string vazia. Por quê? Porque esse cara é o id. Lembra que a gente retorna... Também tem o retorno do body, né? Também dá pra ler do body. Mas lembra que o nosso created retorna uma location, qual tem que ser chamado? Então esse cara a gente vai usar pra descobrir o id. Então, return category.fromActualId aqui. Dentro do nosso... Se a gente for lá no CategoryController, a gente vê aqui que a gente tá retornando nesse output.

**[07:34]** Ele tem uma string id. A gente também poderia usar esse cara. Mas qual que é o problema de usar esse cara? Ele é um record e ele tá dentro de application. E a gente não consegue colocar o disunproperty aqui. Então a gente poderia ou criar um outro, ou converter o retorno pra um mapa e pegar o id, ou ler daqui. Então todas as maneiras funcionam. Vou até mostrar pra vocês uma outra maneira de fazer. Qual que é uma outra maneira de fazer e pegar o id? A gente pega o response aqui. .getBody ou .getContent as string. Então aqui a gente tem a string inteira. E aí a gente poderia... ActualJson.

**[08:20]** A gente poderia chamar json.readValue para um mapa, por exemplo. NewType... Ele não vai receber ali. Então a gente passaria um mapa.class. E aí aqui a gente tem finalVarResponse. A gente poderia usar response.getId e fazer um cache pra string. Também funciona da mesma maneira. Mas como a gente tem no location, a gente precisa ter esse header. A gente pode usar de lá e tá de bom tamanho também. Beleza.

**[09:05]** Então, given a category... Nossa category lança exceção, então a gente pode passar pra cima. A gente tem o id. Agora a gente precisa basicamente verificar. E como é que a gente vai verificar? A gente vai ter que fazer um get desse cara pra verificar se ele foi persistido corretamente. Então vamos lá. Retrieve a category. Vamos criar um outro métodozinho. Helper. Category. Expected. ActualId.getValue. FinalVar. ActualCategory.

**[09:55]** Vamos criar ele aqui embaixo. Private. Vai retornar um Category. Porque ele não vai retornar a categoria em si, ele vai retornar a CategoryResponse. Ele recebe um string. Um id. E aqui a gente vai começar a criar a nossa requisição. Vamos lá. Get. Vamos usar o métodozinho do MockMvcRequestBuilders. Get. Categories. Barra Categories. Barra mais id. Opa, unid.

**[10:43]** Beleza, então FinalVarARequest. Aí a gente vai chamar disso.mvc.performARequest. Legal. And. A gente pode colocar aqui nExpected, então esperar que seja ok. And return getResponse.getContentAsString. FinalVarJson. Vamos lançar o trolls aqui logo. Beleza. E aí a gente vai dar um return json.readValue.json para CategoryResponse.class.

**[11:33]** Beleza. Então agora ele tem a nossa categoria aqui. Category. Beleza. Agora vamos lá no aqui, para eu pegar esses caras aqui e utilizar. Então. ExpectedName. ActualCategory.name.description.active.createdJet.updatedJet.udeletedJet. Beleza, então a gente está acertando esses caras. Vamos rodar o nosso teste, para ver se está tudo ok. E a gente tem o nosso primeiro teste end-to-end aqui. Já com dois métodos helpers criados. Que é como se fosse uma pequena, a ideia era criar uma pequena DSL, mas.

**[12:23]** Claro que não é tão elegante assim. Mas a gente já tem os dois caras aqui, então. O givenAcategory ele cria uma categoria. E o retrieveAcategory ele devolve essa categoria. Então, vamos lá. Opa, o teste falhou. Vamos ver o que está quebrado aqui. UnsatisfiedDependency. ExpressedThroughFieldMVC. NoSearchInMockMVC. Tá, ele não conseguiu injetar o MockMVC, vamos ver aqui. Ah tá, faltou o AutoconfigureMockMVC aqui. Beleza, agora vai.

**[13:09]** Então, esse é um outro fator por ter criado uma notation a parte. Mas como a gente acabou copiando o conteúdo do integration test. Eu acabei me esquecendo. Mas a gente precisa do AutoconfigureMockMVC. Porque é através do MockMVC que a gente vai executar nossos testes, então. Vamos lá. Fieldando, beleza. A gente pode fazer aqui. Opa, quebrou. Vamos ver o que quebrou aqui. Ele quebrou no post.

**[13:57]** Categoria mais assistida, isActive. Ah tá, ele quebrou no get. Vamos só ver o porquê que ele... Ah, é porque ele espera que tenha um ContentType ApplicationJson. Vamos ver se vai passar agora. Tem esse ContentType ApplicationJson, dizendo que o ContentType precisa ser ApplicationJson. Inclusive até o Accept, importante também por ApplicationJson. O Spring estava se perdendo no tipo do retorno esperado. E ele estava dando 415 no método notSupport. Então, agora vai. E show de bola.

**[14:44]** Então passou, demorou bastante, mas passou. E a gente tem o nosso primeiro teste aqui. Open Running. E só uma coisa que a gente pode fazer é o seguinte. Vamos deixar assim mesmo. Então é isso. Espero vocês na próxima aula.

---

← [Criando a estrategia para testes e2e com testcontainers](../m09-testes-e2e-de-categoria/f330-m09-a02-criando-a-estrategia-para-testes-e2e-com.md) · [Testes e2e da listagem de categoria](../m09-testes-e2e-de-categoria/f330-m09-a04-testes-e2e-da-listagem-de-categoria.md) →
