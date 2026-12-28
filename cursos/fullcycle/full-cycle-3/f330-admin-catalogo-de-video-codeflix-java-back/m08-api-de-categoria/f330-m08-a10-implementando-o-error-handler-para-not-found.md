---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 10
titulo: "Implementando o error handler para not found exception"
duracao: "08:46"
status: transcrita
conteudo_id: 8523
video_id: "198a7f1e-fae5-48c3-b459-8f90213bdc81"
temas: []
---

# Implementando o error handler para not found exception

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Implementando o endpoint de get de categoria por id](../m08-api-de-categoria/f330-m08-a09-implementando-o-endpoint-de-get-de-categoria-por.md) · [Testes integrados do endpoint de atualização de categoria](../m08-api-de-categoria/f330-m08-a11-testes-integrados-do-endpoint-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E nas aulas passadas a gente começou a criar o teste, né, do nosso GET por IG, e a gente esbarrou no NotFound, que ele tá lançando um DomainException, e a gente tem um erro handler específico pro DomainException que retorna um 422, né, que não é o caso, não é semântico, né, a gente não quer retornar 422, a gente quer retornar um NotFound, que é um 404. Então, vamos fazer o seguinte, aqui no nosso caso de uso, né, DefaultGetCategoryByUseCase, no método NotFound que a gente criou aqui embaixo, a gente vai mudar ele pra uma exception mais mnemônica, né, que diz mais o que ela faz. Então, tá vendo aqui que a gente tem o DomainException? O que que eu vou fazer aqui? Eu vou criar, né, vamos aqui criar um novo cara que é NotFoundException.

**[00:56]** Exception. Bacanudo. E o que que a gente vai colocar aqui no NotFoundException, né, a gente vai definir justamente os atributos da nossa exceção, né, quais atributos que a gente vai definir, vamos lá. NotFoundException estende de DomainException, né, afinal ela é uma exception de domínio. Se ela estende uma exception de domínio, a gente precisa ajustar aqui pra ser protected, né, e inclusive os erros também protected. Beleza. Então, ela vai precisar sobrescrever esse construtor, né, show de bola. E aí, o que que a gente vai fazer aqui? Vamos criar um metodozinho, um helper, né, um StaticFactoryMethod que vai receber, ele vai retornar o NotFoundException, mas ele vai receber dois caras diferentes. Ele vai receber um FinalClass, uma classe que estende um AggregateRoot, tá, então, e aí aqui você pode pôr a interlocação, um Aggregate, ele recebe um agregado e ele recebe também o identifier, né, que vai ser o ID deste agregado que não encontramos.

**[02:18]** Então, beleza. E aí a gente vai retornar aqui, então, o new NotFoundException e a gente vai passar, né, vamos passar quem? Vamos passar um erro, né, então vamos dizer aqui, ó, FinalVarAnError igual a mensagem de erro, então vamos ver o que que a gente pode pôr aqui de mensagem de erro. Primeiro %s, né, que vai ser o nome do agregado, é, withId, e aí %s de novo que vai ser o id, wasNotFound, né, e aí a gente vai usar o formatted aqui pra passar, então, unaggregate.getSimpleName, né, o nome simples da classe, que é o nome que a gente declara, vírgula, e id.getValue, né, só que esse getValue ele ainda não existe.

**[03:11]** Ou melhor, ele existe, mas ele não existe aqui na classe abstrata, ele só tá aqui na nossa implementação, então a gente vai tornar, vai trazer esse cara lá pra nossa classe abstrata como um método abstrato, né, e aí quem implementa esse cara vai sobrescrever esse método, então a gente pode colocar um override aqui. Beleza, vamos voltar lá pra exception, então agora o getValue tá funcionando. E aí a gente vai devolver esse erro e collections.emptyList, né, porque a gente não quer, não tem nenhuma lista de erro específica, é só a mensagem mesmo de not found. E aí a gente vai usar esse not found aqui no nosso queridinho, né, not foundException, a gente até pode mudar aqui, ó, not foundException, beleza, e aí aqui o construtor, né, a gente vai mudar.

**[04:07]** Então o que a gente vai receber? Vai passar, né, aggregateRoot, na verdade é category.class e anId, né, e aí a gente deixa ele bem menor, colapsado aqui, né, então agora a gente já tá anunciando uma exception not found tratada. Além disso, onde que a gente precisa colocar? Bom, vamos lá no nosso exception wrangler, né, dentro do nosso infrastructure aqui, ó, globalExceptionWrangler, e a gente vai adicionar esse cenário aqui em cima. Então, domainException, not foundException, esse cara aqui handle not foundException, ele vai retornar um not found, e o not found ele não tem um payload, né, ele é só esses caras aqui.

**[04:56]** Então a gente pode colocar build, então ele vai retornar apenas um not found, ou se você quiser retornar um payload, aí você tem que usar o status, então http status not found, e aí você pode construir aqui o seu body. Então, por exemplo, new APIError, ou quer dizer, APIError.from, e a nossa exceção, então ele vai cair aqui, vai pegar o erro, vai pegar, a gente tá reutilizando, né, porque o not foundException também é um domainException, né, então ele pode ser utilizado. E agora sim, tá bonito, tá bacana, né, a gente tratou, né, vamos lá pro nosso teste então. Aqui no nosso teste agora ele não vai retornar mais um domainException, ele vai retornar um not foundException, e ele não é, não são esses parâmetros, né, a gente vai passar o category.class e o expectedId aqui.

**[05:56]** Só que agora a gente vai tirar aqui esse cara, e passar o getValue aqui direto, passar o getValue aqui direto. Opa, esse aqui não é o getValue, né, esse aqui é o completo, o getValue é só lá pra baixo. Beleza, agora sim, a gente espera que envie, volte, volte o not found e com a mensagem expectedMessage, só que a mensagem não é essa, né, a mensagem vai ser, vamos lá ver a mensagem de novo. Vamos até o nosso getByIdUseCase e vamos copiar essa mensagem aqui, ó. Vamos copiar isso aqui tudo, beleza, vamos voltar pro nosso teste pra corrigir a mensagem.

**[06:43]** ExpectedErrorMessage, não é isso, ou é isso, peraí, vamos ver. CategoryWithId123, a mensagem é a mesma, não mudou, então vamos executar o nosso teste e vamos ver se ele vai passar agora corretamente. E passou, né, opa, peraí que eu fiz uma cagadinha aqui, vamos voltar ele pra lá, ó, vamos ver o que o printout de mensagem faz aqui, então a request, category123, ele foi com content type json, accept, aplication json, vamos ver a resposta aqui, ó, response, 404, message, category with id not found, errors, uma lista vazia. Então, pronto, agora a gente corrigiu, só que com certeza a gente quebrou algum outro teste, né, então por quê? Porque a gente mudou o, quer dizer, com certeza não, né, pode não ter quebrado, mas a gente mudou o comportamento, agora ele não lança mais o domain exception raiz, ele lança um not found exception, então vamos executar todos os testes da nossa aplicação pra ver se não tem algum quebrando e não quebrou, né, vamos ver o nosso getCategoryByIdUseCase.

**[07:55]** Ele tá esperando aqui que seja um domain exception, a gente pode até mudar esse cara pra que seja um not found exception, né, então vamos executar somente ele, aí a gente deixa uma exception mais específica, né, quando não vier o id a gente tá esperando esse not found exception. E show de bola, e aí o getCategoryByIdUseCaseTeste é a mesma coisa, né, ele tá esperando aqui um domain exception, mas vamos falar que ele espera um simples exception. Beleza, também passou. E é isso aí, né, então recapitulando, a gente finalizou o getById, né, tratamos melhor o cenário onde não é encontrado, né, tratamos melhor com o exception específico, que agora tá retornando 404.

**[08:42]** Espero que vocês tenham gostado e vejo vocês na próxima aula.

---

← [Implementando o endpoint de get de categoria por id](../m08-api-de-categoria/f330-m08-a09-implementando-o-endpoint-de-get-de-categoria-por.md) · [Testes integrados do endpoint de atualização de categoria](../m08-api-de-categoria/f330-m08-a11-testes-integrados-do-endpoint-de-atualizacao-de.md) →
