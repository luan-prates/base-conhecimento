---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 37
titulo: "Alterando os demais endpoints com a response com data"
duracao: "04:50"
status: transcrita
conteudo_id: 8196
video_id: "c78c02fd-8e97-4711-a369-725c7be6c384"
temas: []
---

# Alterando os demais endpoints com a response com data

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Alterando o primeiro endpoint com a response com a propriedade data](../m06-api-interface-adapters/f336-m06-a36-alterando-o-primeiro-endpoint-com-a-response-com.md) · [Alterando o teste do endpoint list](../m06-api-interface-adapters/f336-m06-a38-alterando-o-teste-do-endpoint-list.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Bom, nessa aula aqui, somente para demonstrar, na verdade eu fiz o refactoring após da última aula. Eu só vou trazer aqui, então, no controller, todos os endpoints agora, a gente está retornando o API Response. Na verdade, todos não, né? Por enquanto, exceto a listagem, o delete que não precisa, a listagem a gente vai trabalhar na próxima aula. Mas os demais, olha que eu crio um API Response, Category Model, né? Category Model Output, e eu sempre retorno dessa maneira. Aqui também, né? O nosso Update, também a mesma coisa. Enfim, tudo da mesma coisa. Também os nossos testes, deixa eu voltar aqui nos testes só para demonstrar. Os nossos testes também, a gente segue exatamente igual. Vou vir aqui para o GetCategory, por exemplo.

**[00:47]** Aqui é o que a gente até fez na última vez, mas aí a gente recebe o nosso API Response Category Output Model. Também, se a gente for aqui no Update, por exemplo, mesma coisa também. O Update também está recebendo um API Response, aí ele testa com o que vem dentro do Beira, belezinha? E agora no Get, a gente havia feito aqui uma classe temporária, só para fazer esse cara. Mas aí a gente já pode escolher aquela classe e usar direto o nosso API Response que a gente fez lá na nossa API, no projeto API. Inclusive, um carinha que ficou aqui, se a gente vier, é o String, né? O Snake Case Extension. Esse cara a gente não precisa mais dele, porque a gente já tem no nosso código de implementação, né?

**[01:33]** Inclusive, se eu tentar rodar aqui, muito provavelmente alguma coisa vai dar erro. Vamos lá. Aí a gente já corrige aonde der erro, passando certinho para utilizar o nosso código de implementação, né? Para não precisar ter essa classe aqui no teste, porque a gente já fez a substituição para a implementação. Então aqui, esse tio Snake Case aqui, ele tem que vir lá do nosso API Extensions, belezinha? É de lá mesmo que ele vai vir. Opa, perquei algo errado aqui. Deixa eu só apagar esse cara. Beleza, ele vai vir de lá e vai criar uma JSON Name Imports. Porém, a gente também não precisa mais desse cara, né? A gente já criou lá uma JSON Name Imports. Então eu vou escolher esse cara aqui também. E aqui, esse cara que na verdade tem que vir lá da nossa API. Só pegar como é que a gente chamou na API, acho que foi JSON, né? Mas vamos pegar lá.

**[02:19]** Lá na API, Configuration, Imports, JSON Snake Case Imports. Vamos voltar aqui, colocar esse cara aqui e vamos importar ele. Beleza, então agora é para tudo dar certinho. Vamos buildar para ver se está tudo buildando. Só fazendo esse repack, tirando aquelas classes temporais que a gente fez, que estavam ficando aí. Beleza, tudo buildando ok. Vamos rodar aí os nossos testes, para garantir que continua tudo certo. Belezinha, passou, passou, passou. Tudo passando, beleza.

**[03:09]** Ele vai rodar o restante aí, mas agora está tudo passando os testes, né? Bom, beleza, tudo passou. Vamos só rodar para a gente ver como ficou a API aqui. E aí, eu já comecei esse código, né? Eu apenas não fiz em aula, porque senão vai ficar repetitivo. A gente colocando API Response em todos os Controllers, em todos os testes. Então, eu já fiz aqui e já vou comentar ali no código, beleza? Vamos só rodar aqui para ver como ficou também a nossa API. A API aqui, sempre o retorno. Aqui, na verdade, é o envio, né? O envio com indicate e o retorno com data. Beleza. Aí o get, aqui o get da destaque, ainda não fizemos. A gente vai fazer na próxima aula, ok?

**[03:56]** Então, ainda está igual. O put, por exemplo, ele vai retornar aqui dentro de Deira, né? O nosso get de um item específico, também vai retornar dentro de um Deira. E o delete, ele não retorna nada. Ele retorna só um 204, né? Sem retorno. Beleza? Então, fizemos aí, deu certinho. A gente já fez esse refactor também excluindo esses objetos temporais que ficaram aqui. Tanto no get ali, que a gente tinha criado, né? Um carinha que tinha um Deira, que a gente não precisa mais. A gente pode usar direto da API. E também aquela string extension, que tinha ficado duplicado aqui, tanto no código de implementação, quanto no código de teste. Então, a gente pode usar o código de implementação. Beleza? Bom, dito isso aí, acho que é isso nessa aula. Na próxima aula, a gente parte para fazer aquela questão das listagens, que vai envolver o Deira e o Mera. E aí, a gente fecha aí a parte da modelagem da API e vai estar belezinha. Beleza?

**[04:45]** Bom, muito obrigado por estar comigo mais uma aula e até a próxima, hein? Abração. Valeu!

---

← [Alterando o primeiro endpoint com a response com a propriedade data](../m06-api-interface-adapters/f336-m06-a36-alterando-o-primeiro-endpoint-com-a-response-com.md) · [Alterando o teste do endpoint list](../m06-api-interface-adapters/f336-m06-a38-alterando-o-teste-do-endpoint-list.md) →
