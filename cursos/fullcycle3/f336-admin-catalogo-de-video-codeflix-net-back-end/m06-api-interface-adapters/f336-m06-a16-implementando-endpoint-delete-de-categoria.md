---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 16
titulo: "Implementando endpoint delete de categoria"
duracao: "08:44"
status: transcrita
conteudo_id: 8080
video_id: "5b5583db-c6b1-423c-95b4-ba644738305a"
temas: []
---

# Implementando endpoint delete de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Teste endpoint delete category](../m06-api-interface-adapters/f336-m06-a15-teste-endpoint-delete-category.md) · [Teste do endpoint de update da category](../m06-api-interface-adapters/f336-m06-a17-teste-do-endpoint-de-update-da-category.md) →

## Transcrição

**[00:00]** Opa! Pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E, bom, na última aula ali a gente fez aqui o nosso teste do Delete Category, né? E, bom, não tá passando realmente, tá retornando ali um 4.5, 5.5, um MetaDataValid, belezinha, perfeita, é o que precisava mesmo. Agora a gente vai lá na solução, na nossa API, né? Nos Controllers, nosso Controller da Category, e vamos implementar aqui o nosso Delete, né? Então vamos lá, trazer o nosso Delete aqui. Bom, e aqui também, né, apesar de que aqui a gente colocou o StatusCode 200 do Get, e também vamos falar aqui que ele pode retornar um 400, né, 404. StatusCode, 404, NotFound, e aqui ele retorna um ProblemDetails.

**[00:49]** ProblemDetails, belezinha. Vamos até trazer o próximo carinha mais ou menos igual aqui. Só que esse carinha vai ser um Delete aqui, né, na verdade. Delete, aqui também vai ser um Delete. Realmente continua recebendo aqui um ID que é um Guide, beleza. O ProductResponse, ele vai ter só o nosso HTTP 204, né? HTTP 204 NotFound, ou caso de erro, né, ele pode retornar um 404 também. Na verdade não vamos colocar ainda não, mas, bom, se ele não encontrar ele pode retornar também, né? Então aqui, bom, Delete, vai receber um ID, um CancellationToken, bonitão até aqui.

**[01:36]** Aí o Output aqui é MediatorSend, New DeleteCategoryInput, então vamos lá. New DeleteCategoryInput, belezinha. DeleteCategoryInput, e passa o CancellationToken. Bom, entende, né, já vai mandar aqui, né, em vez de OK, se der tudo certo aqui, né, ele vai chegar aqui e eu retorno um NoContent, NoContent. Eu não preciso retornar aqui um OK, né, nem verificar, porque se ele passou daqui sem dar exception é porque tá tudo certo, ele deletou. Se ele der um exception vai cair lá no nosso ErrorHandle, né, e o ErrorHandle vai cuidar ali de dar o devido detalhe do erro aí pra quem chamou, beleza?

**[02:29]** Bom, vamos ver agora se esse carinha vai rodar? Vamos rodar todo mundo aqui, só pra garantir. Nosso DeleteCategory, em tese agora, tá deletando, né, vamos confirmar aí, ver se tá tudo certinho. Ok, nosso DeleteCategory, realmente deletou, bonitão, né. Passou, né, ele nem falou nada aqui, passou, então é porque os Asserts que a gente esperava deu tudo certo. Então, bom, perfeito, a deletão tá aí, tá implementada, né, a gente pode voltar aqui no nosso teste. E aí a gente falou ali, né, a gente até viu ali o 404, poxa, pode acontecer de a gente tentar deletar uma categoria que nem existe, né. Então, aqui eu também vou ter um 404, né.

**[03:16]** Então vamos colocar aqui, outro carinha também, né, um Fact, né. Aqui na verdade eu tava colocando Trolls, né, mas não faz muito sentido o Trolls aqui, né, porque não é, ele não vai tá me retornando um, ele não vai tá me jogando um Exception, na verdade seria melhor eu pôr Error, né. Vou até fazer aqui, ErrorWhenNotFound. Ok, ErrorWhenNotFound, e aqui vai ser ErrorWhenNotFound também. E aí, a gente vai ter, né, a categoria, esse cara aqui a gente já vai colocar um exemplo Git, né, RandomGit, ok. E a gente vai gerar aqui um GridRanômico, Grid.

**[04:05]** Só importa esse cara, né, NewGrid, beleza, vai gerar um GridRanômico aqui. E aqui a gente passa esse GridRanômico, ok. E bom, perfeito, esse carinha aqui, antes ele não retornava nada, agora ele vai retornar um ProblemDetails. ProblemDetails. Ok, um ProblemDetails vai vir aqui no Output, né, ResponseNotBeNull, belezinha. O status, bom, se não existe o status tem que ser 404, 404, 404. NotFound, ok. OutputShouldBeNull, beleza, na verdade não, né, o Output agora ele tem itens ali, ShouldNotBeNull, beleza.

**[04:50]** E... vale a pena eu verificar também se a persistência, se ainda está lá o carinha, né, na verdade minto, né, eu nem sei que carinha que é que ele ia deletar, eu nem preciso verificar nada aqui, a persistência continua lá do jeito, segue igual estava mesmo, né, não precisa mais esse cara. E aqui eu só preciso checar, né, OutputShouldNotBeNull, né, e aí o Output agora que é um ProblemDetails, OutputDetails aqui, o title vai ser só NotFound, o nosso type também vai ser NotFound, type também vai ser NotFound, só que é um NotFound já mais tipo código aqui, né, um NotFound junto, nosso detail e nosso status, né, nosso status vai ser um status igualzinho o nosso carinha aqui em cima, ShouldBeInt e aí o HTTP status code NotFound, beleza, mas na verdade esse carinha aqui ele é um pouco mais expressivo até, né, eu gosto mais dele do nosso status code, né, status 404 NotFound, ele fala o código, ele fala o objetivo dele, né, que é o NotFound, ok?

**[06:09]** Ah, bom, beleza, nosso status está aí também, e aqui o nosso detail, nosso detail ele terá de ser ele vai ser Category, aí o ID, NotFound, e aqui eu passo o ID da nossa categoria, que vai ser o nosso RandomGrid, RandomGrid, perfeito, então aqui ele vai retornar um NotFound, né, a gente espera que ele retorne um NotFound, eu acredito que aqui eu não preciso nem nem mesmo implementar, né, porque ele já vai tentar dar o Get lá na categoria, e vai soltar o erro de NotFound, então em 10 daqui ele já vai até passar se eu mandar rodar, vamos ver, perfeito, ó, o nosso ErrorVanNotFound já está dando o erro quando não encontra o erro certinho, porque é o ExceptionNotFound, que a gente já tratou lá no nosso ErrorHandle, só a gente precisa vir aqui, né, e agora sim a gente adiciona aqui, na verdade no carinha de baixo, no nosso Delete, adiciona esse carinha aqui também, né, ele também vai produzir uma resposta de 404 NotFound com um Payload do ProgramDetails, beleza, então bom, aqui a gente já já fez aqui certinho, belezinha, o Delete também está aí, vamos só fazer um Refractoring rápido, naqueles outros testes aqui que a gente escreveu Exception, né, eu escrevi, né, Exception, quando na verdade eu não precisava colocar Exception, eu posso colocar Error, né, então eu vou vir aqui no teste porque não vai chegar um Exception aqui pra mim, né,

**[07:50]** na verdade é ErrorVan, na verdade eu posso fazer isso aqui, né, ErrorVan, beleza, fechou aqui, aqui é o nosso Get também a mesma coisa, né, em vez de Throw, vamos mandar um Error aqui porque na verdade ele vai se tornar um Error, um ProgramDetails, né, poderia ser Problem, né, mas só pra não dar a sensação de que, poxa, vai chegar um Exception aqui, eu sou um Client, não vai chegar um Exception no Client, ok, então dá um Error mesmo, esse aqui é só pra passar a sensação correta aí, beleza, então é isso aí, essa aula, né, a gente fez o Delete, agora a gente já parte pro próximo Endpoint aí na próxima aula, e bom, muito obrigado por estar comigo nessa aula, abração, espero que você tenha gostado, até a próxima aula.

---

← [Teste endpoint delete category](../m06-api-interface-adapters/f336-m06-a15-teste-endpoint-delete-category.md) · [Teste do endpoint de update da category](../m06-api-interface-adapters/f336-m06-a17-teste-do-endpoint-de-update-da-category.md) →
