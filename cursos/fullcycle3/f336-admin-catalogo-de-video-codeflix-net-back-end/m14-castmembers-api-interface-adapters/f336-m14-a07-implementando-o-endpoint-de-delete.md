---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 7
titulo: "Implementando o endpoint de Delete"
duracao: "05:40"
status: transcrita
conteudo_id: 9162
video_id: "158fdc37-b311-43ca-9c9b-7129918a50b5"
temas: []
---

# Implementando o endpoint de Delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Escrevendo o teste do endpoint de Delete](../m14-castmembers-api-interface-adapters/f336-m14-a06-escrevendo-o-teste-do-endpoint-de-delete.md) · [Testando o NotFound do Delete](../m14-castmembers-api-interface-adapters/f336-m14-a08-testando-o-notfound-do-delete.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo ou muito bem-vindo a mais uma aula. Na última aula a gente fez o teste do nosso endpoint delete e agora a gente vai partir para a implementação. Ok? A gente vem aqui no service, API, cadê o nosso delete? Na verdade o Controllers, né? O nosso Cache Member e é aqui que a gente vai colocar o nosso delete. Beleza, ele só tem um cara até agora que é o de detalhes e, inclusive, a gente adicionou aqui um novo cara, né? A gente fez também o erro, né? Então, aqui eu coloquei Produce, Response Type e aí Typeoff. Problem Details e nosso Status Code. Status Code 404, porque a gente inseriu um novo cara aí.

**[00:54]** Opa! 404. Ah, o que ele tá dando aqui? Status Code. O Wait, Typeoff. Acho que ele tá bem louco aqui. Produce, Response Type, beleza. Aí o Typeoff, ok. É um Problem Details que ele retorna. Status Code, pronto. Status 404, Not Found, ok. É o que ele pode retornar aqui, beleza. E o nosso GetById, né? Vamos aqui criar agora o nosso HTTP Delete, né?

**[01:41]** E o que eu recebo aqui nesse cara? É também, né, um Guide. Então, eu penho aqui. Vai receber um ID do tipo Guide, igual a gente fez ali em cima, beleza. Ok, até aqui. Então, a gente também pode colocar Produce, Response. Produce, Response Type, né? Qual que vai ser o tipo? Na verdade, aqui ele não vai retornar nada quando eu deletar. Então, eu penho aqui, Status Code, ponto. Status 204, status, opa. 204, No Content, que é o que ele retorna quando ele deleta. Beleza? Certinho, então. Agora o método, né? O Pub, que vai ser esse, também. Vou retornar uma Task, né, que é o eActionResult.

**[02:28]** eActionResult, belezinha, até aqui. E vai ser o Delete. Vamos supor que o Delete vai ID, só Delete. Delete mesmo, aqui já está tranquilo para a gente entender, né? Beleza, opa. Na verdade, aqui eu já abro e fecho, já tenho um corpo para ele. Ele está dando aqui um erro, o Delete, que é esse. Que nem todo código retorna algo, né? Mas bom, primeiro eu vou passar o parâmetro aqui, que é o fromRoute. fromRoute, ok. Vai ser um Guide, vai ser um ID. Belezinha. Então, aqui, depois desse ID, o que eu vou fazer? Eu já tenho aí o Mediator, né? Então, o Var, o Output.

**[03:14]** Output vai ser igual a Await. Na verdade, nem tem, né? O Output aqui eu posso fazer assim, direto. Await, Underline. Mediator, ponto. Send, e o que eu vou enviar? Vou enviar um novo New DeleteCastMemberInput. E esse DeleteCastMemberInput, o construtor vai receber o ID que vai montar ele. Vamos lá, importar o DeleteCastMemberInput. E aqui eu também passo, né? Outra coisinha que eu vou receber aqui é o nosso ConsolationToken também, né? ConsolationToken, ok. ConsolationToken. E eu passo esse cara pra dentro desse cara aqui.

**[04:02]** Belezinha. Agora, se eu fiz isso, eu dou Return NoContent. Beleza. Por que eu passo isso aqui direto? Porque, bom, se ele chegou até aqui, né? Ele pode retornar. Se ele não deu nenhum erro aqui, é porque ele letou. Se ele der algum erro, vai cair um exception, porque ele vai retornar um... Provavelmente um ProblemDetails com esse exception, ok? Então, beleza. Por isso que eu já vou... Nem preciso fazer um if, nem nada. Ver se ele letou. Mandei o delete passando aqui pra Return NoContent. Beleza. Bom, então, em tese é isso aí que a gente vai precisar. Vamos ver aqui se o nosso teste vai rodar. Vou voltar aqui no teste e vou rodar esse cara. E aí, lembrando, o que ele faz? Ele verifica se retornou NoContent. E, retornando NoContent, ele verifica no banco também, né? Se no banco, de fato, deletou aquele cara.

**[04:48]** Então, é aí que a gente vai ver se ele deletou, de fato. Beleza. Então, vamos lá. Espera esse carinha começar a rodar. Bom, os testes de Agents of Angels são bem legais de fazer. São praticamente rápidos de fazer ali. E, em muitos casos, a gente acaba tendo ali aplicações... Claro, essa aplicação a gente está fazendo do zero, porque não teve dentro. Então, está tudo testado. Mas, quando você tem uma aplicação muito grande, que já está difícil de testar. Que vem de um legado, que não está dando pra testar muito bem. O teste de Agents of Angels, você já consegue testar de fora a fora de uma maneira excepcional. Beleza. E, bom, rodou aí o nosso delete também. Então, beleza. Nosso delete está rodando. Na próxima aula, a gente faz só ali também aquele teste. Poxa, e se eu estiver tentando deletar algo que não existe? Tem que me retornar o meu também, né? Uma resposta de Knock Found.

**[05:34]** E, aí, a gente faz esse teste na próxima aula. Beleza. Muito obrigado por participar comigo e até a próxima aula. Valeu, hein!

---

← [Escrevendo o teste do endpoint de Delete](../m14-castmembers-api-interface-adapters/f336-m14-a06-escrevendo-o-teste-do-endpoint-de-delete.md) · [Testando o NotFound do Delete](../m14-castmembers-api-interface-adapters/f336-m14-a08-testando-o-notfound-do-delete.md) →
