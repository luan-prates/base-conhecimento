---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 8
titulo: "Testes integrados do endpoint de get de categoria por id"
duracao: "09:52"
status: transcrita
conteudo_id: 8521
video_id: "8e34edcf-1e34-4429-8b05-f9963bbc7362"
temas: []
---

# Testes integrados do endpoint de get de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Implementando handler de erro global](../m08-api-de-categoria/f330-m08-a07-implementando-handler-de-erro-global.md) · [Implementando o endpoint de get de categoria por id](../m08-api-de-categoria/f330-m08-a09-implementando-o-endpoint-de-get-de-categoria-por.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai começar o TDD do GetById. Bacana? Então vamos lá, vamos pôr a mão na massa, né? A nossa categoria API test já está aberta aqui. A gente tem, né, vamos expandir aqui ó, vou colapsar a infrastructure e vou abrir o structure aqui embaixo. Esse cara, vou trazer um pouco pra cima aqui, deixa eu clicar aqui na minha classe, ó, a gente já tem três métodos de teste e três atributos, né, então os métodos são todos o cause-create category, né, então o cenário feliz e dois cenários tristes, foi de bola. Vamos criar então agora o cenário do GetById, né, tanto o GetById real quanto o GetById falso, né, o GetById sem um id lançando uma not found, uma domain exception, a gente vai converter ela numa not found exception, junto do error render que a gente já aprendeu a fazer. Então vamos lá, cadê o nosso Get Category aqui, o testezinho, ah, esse é o do create, né, vamos lá, GetCategoryById Vamos pegar o cenário feliz aqui, vamos copiar, né, vamos copiar o cenário feliz aqui e o cenário triste aqui, vamos trazer pra cá e vamos dar uma limpada, então Given a valid id when calls GetCategory should return Category, tá bom, aqui tem a categoria, NewCategory, ExpectedId, ok, então deixa eu apagar o save aqui porque nesse save e esse use case não vai fazer mais sentido pra gente, então a gente vai

**[01:43]** ter aqui, ó, o mock, né, primeiro de tudo, vamos injetá-lo aqui, então, o nosso mockbin, private GetCategoryById use case, show de bola, arroba mockbin, tá, arroba mockbin, bacana, agora vamos botar ela pro nosso test, então when GetCategoryById.execute, n, depois a gente faz o Verify lá embaixo, then, opa, return, qual que é o return mesmo, CategoryOutput, então CategoryOutputFromACategory, ok, então a resposta já está sendo molcada aqui, agora a gente tem que fazer o nosso queridinho mockMVC, eu vou contar um segredo agora, que eu gosto muito de fazer, na verdade em todos os testes, a gente acabou não fazendo nos testes anteriores, mas eu gosto de separar o meu teste igual a gente separa aqui o nome do método, pra ficar um pouquinho mais claro, então por exemplo, eu faço o comentário isso aqui, o given, o when, e aí them, os assertions, então todos os assertions recebe o nosso querido them, inclusive o verify, que fica aqui dentro também, então vamos mockar, ele executa expectedId.getValue, deixar

**[03:27]** na mesma linha mesmo, que ele também não ultrapassou o limite, então o que a gente não fez, mas a gente vai começar a fazer daqui pra frente, inclusive eu vou colocar nos outros métodos aqui do nosso controller, então a controller vai ser o primeiro lugar que a gente vai fazer, o when, e aqui basicamente começa o them, tá, beleza, dá até pra fazer o seguinte, finalVarResponse, e aí agora sim, response and expected, beleza, vamos fazer a mesma coisa aqui, pro de baixo, então given, o given acaba onde a gente, o nosso, a parte do mock acaba, né, tudo que é setup do teste, aí começa o when, e aí o when acaba quando a gente chamou o método de execução do teste, e aí depois disso começa o them, que são todos os verifies, tá, beleza, given and then, aqui é a mesma coisa, então, given, when, aí a gente quebra uma linha aqui, finalVarResponse, then, e

**[05:09]** identa o código, sempre também pega o vício de identar o código, tá, pega os atalhozinhos e sempre que você terminar de digitar, identa o código, é um vício bom que você pega aí, então, beleza, a gente já tem o given, já tem o when, já tem o them, agora, vamos continuar com o nosso teste, eu vou copiar o when de cima aqui, vou trazer pra cá, vamos mudar, né, agora não é post, agora é um get, então vamos importar estaticamente, mock, mvc, request, builders, trazer estaticamente aqui, categories, mais, se eu não me engano ele até aceita parâmetros, né, vamos ver, né, aceita parâmetros, então deixa eu ver esse, aqui ó, id, e a gente vai passar expectedCategoryId.getValue, beleza, esse cara aqui a gente até pode pegar o value final pra gente não ter que ficar pegando o value em todo lugar, beleza, aqui embaixo também a gente não vai precisar pegar o value mais, então, ele já tá fazendo um get por aí de aqui, content type, application, json, e content não precisa, né, a gente não precisa enviar json, nem receber, é só receber no caso, mas enviar não precisa, prose exception, né, por conta do mock, mvc, and print, beleza, e agora sim a gente começa a colocar os nossos asserts aqui, né, então, vamos lá, response.andExpectedJsonPath, então

**[06:54]** primeiro vamos começar com o status, né, status diz ok, beleza, andExpectedJsonPathId equal to, e actual category, ou melhor, expectedId, né, a gente tem um id aqui, beleza, vamos fazer agora, deixa eu quebrar essa ponta de vídeo, vamos fazer pra todos esses outros caras igual a gente tem aqui embaixo, então, id, name, description, createdAt, isActive, updatedAt, e o deletedAt, então, vamos testar todas as propriedades pra garantir que tá voltando do jeito que a gente, assim como a gente espera, né, beleza, então, esse aqui, expectedName, expectedDescription, expectedIsActive, o createdAt é a category.createdAt, toString, a category.updatedAt, toString, e a category.getDeletedAt, toString, beleza, e agora vamos só ajeitar esse teste de baixo, que é o cenário infeliz, né, então, even a invalid id when calls getCategory should return not found, ok, então, vamos colocar aqui, ó, vamos copiar o when, esse aqui é o even, agora é o nosso querido do when,

**[08:46]** roseException, e isso aqui morre, e isso aqui morre também, então, agora começa o then, que é o seguinte, o then é basicamente isso aqui, aResponse.isNotFound if message equals to expectedErrorMessage, aí, show de bola, a gente espera que venha 404, porque afinal esse id não existe, e a gente espera .getValue, beleza, e a gente espera essa mensagem de erro, né, vamos executar o nosso teste pra garantir que tá falhando, processinho do TDD padrão, e aí, na próxima aula, a gente vai implementar o nosso querido, nossos queridos métodos, né, então, tá vendo, dois falharam aqui, e vejo vocês na próxima aula.

---

← [Implementando handler de erro global](../m08-api-de-categoria/f330-m08-a07-implementando-handler-de-erro-global.md) · [Implementando o endpoint de get de categoria por id](../m08-api-de-categoria/f330-m08-a09-implementando-o-endpoint-de-get-de-categoria-por.md) →
