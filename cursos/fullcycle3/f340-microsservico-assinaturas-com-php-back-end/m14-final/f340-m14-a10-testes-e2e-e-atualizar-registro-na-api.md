---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 10
titulo: "Testes e2e e atualizar registro na API"
duracao: "06:21"
status: transcrita
conteudo_id: 13650
video_id: "5a2b5ad7-f2ab-4bd6-9e4a-3f34104fd5d6"
temas: []
---

# Testes e2e e atualizar registro na API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Testes e2e e interceptar exceptions no laravel](../m14-final/f340-m14-a09-testes-e2e-e-interceptar-exceptions-no-laravel.md) · [Testes e2e e deletar registro na API](../m14-final/f340-m14-a11-testes-e2e-e-deletar-registro-na-api.md) →

## Transcrição

**[00:00]** Continuando a nossa API então, o que nós vamos fazer agora? Nosso próximo método tem que ir, que é justamente o nosso update. Vamos injetar aqui o nosso use case, o edit, se não me engano, edit useClaim, useCase, certo? A gente tem que validar também, vou criar uma nova class de validação para isso. http, artisan, make, request, a gente deixou dentro de plans, se não me engano, aqui ó, qual que é o, dentro de http, requests, plans, beleza, então dentro de plans, eu vou update, plan, request.

**[00:54]** Esse update, eu poderia reescrever as regras aqui de novo, mas, o que eu vou fazer? Como está bem semelhante aqui, eu vou vir aqui, simplesmente extendo o nosso store, store, plan, request, só isso e nada mais. Já vai pegar todas as regras que tem lá, eventualmente para reescrever alguma, eu reescrevo, eu faço o override, do método override, do método rules, vou fazer uma brincadeira aqui, o ID, o nome, a description, beleza, e uma vez que autorizou, ele me devolve o plan e eu faço um plan resource, extremamente simples, ficou tão fácil que não tem nem graça.

**[01:48]** Vamos lá, aqui é o nosso teste, teste, update, plan, depois a gente faz as validações ali em cima também, então eu crio um plano, a gente pega um put.json, importou ele para mim, faz update, passa o ID, o nome, a description, passa new, update name, update description, não vou passar nenhum header aqui, só para exemplificar, acerte ok, ele me devolve isso aqui, aí eu posso verificar aqui, a nível de banco, que é interessante, verificaçãomente atualizou, então eu faço um assert, a gente já fez lá no nosso teste de integração, assert database, test, plans, e aqui a gente verifica se os nomes foram atualizados, veja, aqui inclusive eu poderia validar se retornou o nome que realmente foi atualizado, enfim, porque tem um assert.json, exact.json, assert structure.json, exact, se eu validar a estrutura exata, vou rodar aqui, vamos ver se passa, passou, atualizou perfeitamente, se você quiser pegar um response, para mostrar várias técnicas aqui diferentes de validação, de validar se realmente retornamos o valor que foi atualizado, vou fazer aqui, a gente faz, faz o expect, isso, pego dentro de teira,

**[03:40]** completando, pronto, como valido aqui, inclusive faço o nosso expect dessa forma, vou verificar se dentro de teira, name, retornou o nome, updated, description a mesma coisa, perfeito, está funcionando certinho, só para fechar aqui, vou fazer aqui dentro do nosso describe, describe, tá aqui o describe, duplique esse cara aqui, well-showed, well-dated, well-planned, eu chamo, put, json, no beira não vou passar nada, 4, 2, 2, e aqui eu valido isso, todos aqui, retorno 1, 4, 0, 5, porque acho que o nome foi errado, que é update, aí que eu tenho que criar um plano também, eu passo o ID, teve alguma coisa quebrando ali, teve um erro 500, justamente o nosso update plan, update, é bom validar porque já pegou um possível bug, vamos ver aqui o nosso larvel log, 0 aqui, falta aqui os testes novo, retornou 1, 4, 2, 2, retornando 500,

**[05:26]** falando com o argumento, o nome precisa ser do tipo string, aí recebeu um NULL, aí aqui é porque o larvel, ele tem um middleware, ele converte, o que que acontece, ele converte o valor vazio para NULL, porque só daqui é o nosso, cadê o plano, controla, quando ele não encontra esse cara, ele passa esse valor como NULL, nem chega a ser um middleware, é o próprio request que ele faz isso, então o request quando não tem esse valor, ele passa para NULL, por que, porque aqui eu não coloquei o nosso update plan request, simples assim, por isso que é bom validar, está vendo, pronto, coisa simples, sem tinha bug, nossa camada de domínio está perfeita, camada de domínio, user case e etc, é isso aí e bora continuar.

---

← [Testes e2e e interceptar exceptions no laravel](../m14-final/f340-m14-a09-testes-e2e-e-interceptar-exceptions-no-laravel.md) · [Testes e2e e deletar registro na API](../m14-final/f340-m14-a11-testes-e2e-e-deletar-registro-na-api.md) →
