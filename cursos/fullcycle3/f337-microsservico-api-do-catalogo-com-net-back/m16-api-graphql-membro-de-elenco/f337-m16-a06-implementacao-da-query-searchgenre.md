---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Membro de Elenco"
aula: 6
titulo: "Implementação da query SearchGenre"
duracao: "05:17"
status: transcrita
conteudo_id: 12710
video_id: "d24e8626-a05d-4f56-b7ca-3ff015153835"
temas: []
---

# Implementação da query SearchGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Membro de Elenco](f337-m16-api-graphql-membro-de-elenco.md)

← [Testes e2e da query SearchGenre](../m16-api-graphql-membro-de-elenco/f337-m16-a05-testes-e2e-da-query-searchgenre.md) · [Testes manuais](../m16-api-graphql-membro-de-elenco/f337-m16-a07-testes-manuais.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós iremos criar a implementação da nossa API GraphQL para o Search Cast Member. Então, vamos lá. Nós teremos aqui na nossa pasta source, dentro de API, Cast Members, a implementação em Cast Member Warehouse, tá? Então, a primeira coisa que nós precisamos fazer é criar um input para enviar ao nosso use case. Então, nós teremos aqui um var input, que é igual a searchCastMemberInput, então deixa eu procurar aqui, searchCastMemberInput, beleza? Nós teremos primeiramente, vamos verificar aqui, o page, então vamos passar page, logo em seguida o per-page, o search, o sort, e em seguida o direction, tá? Nós já temos o nosso input, agora nós podemos simplesmente receber um output, que vai vir do mediator, então mediator.send, nós vamos passar aqui o input e o cancelation token. Vamos aqui colocar um await, porque esse método ele é assíncrono, e agora por fim nós precisamos transformar esse output em um searchCastMemberPayload. E para facilitar a nossa vida, nós teremos um método estático aqui nessa classe, que vai fazer esse trabalho por nós. Então, nós teremos aqui o from searchListOutput, recebendo o nosso searchListOutput de CastMemberModelOutput. Então, vamos lá, basta nós termos aqui, podemos utilizar uma error function, né? Nós teremos somente uma instanciação, deixa eu importar essas referências, e vamos agora dar um new

**[01:44]** searchCastMemberPayload, na verdade nós nem precisamos, né? Uma vez que nós já temos aqui definido o tipo de retorno, então nem tem essa necessidade, e nós teremos primeiramente o currentPage, que vai vir do output.currentPage, temos aqui o perPage, que vem do output.perPage, o total, output.total, e agora nós precisamos transformar todos os nossos itens do output, que são do tipo, vamos verificar aqui, são do tipo CastMemberModelOutput, nós precisamos transformar nesse tipo CastMemberPayload. Então, nós teremos uma implementação aqui dentro também, um método estático para fazer essa transformação, bem simples, eu vou copiar a definição desse método, já vou colar aqui, então é o mapeamento normal, com o método chamado fromCastMemberModelOutput, certo? Vamos voltar aqui ao nosso searchCastMemberPayload, e aqui dentro nós faremos uma projeção, então nós faremos um select aqui, nós podemos fazer o seguinte, a cada x nós iremos retornar um CastMemberPayload, fromCastMemberModelOutput, e em seguida nós podemos dar um toList, beleza, só que aqui é muito simples, nós não precisamos de fazer esse x e depois passar o x como argumento, como esse método fromCastMemberModelOutput, ele recebe simplesmente um parâmetro do tipo CastMemberModelOutput, nós podemos simplificar dessa forma, tá? Então, nós temos aqui uma simplificação, um sugar syntax, né, como é conhecido aí na comunidade, beleza? Então, já temos aqui o nosso mapeamento, agora

**[03:30]** basta nós retornarmos um searchCastMemberPayload.fromCastMemberListOutput, passando aqui o nosso output, beleza? Então, nós já temos aqui tudo preparado agora para nós executarmos os nossos testes, deixa eu fazer o build aqui dessa solution, beleza, compilado, e agora eu vou navegar até o nosso, a nossa classe de testes, né, CastMemberSearch, CastMemberTest, e vou colocar aqui para executar, e quando finalizar a execução, eu mostro para você o resultado, beleza? A execução dos testes foi finalizada, e aqui nós podemos observar que nós temos vários erros, tá? Nós temos somente dois casos em que nós tivemos sucesso, mas nos outros erros nós temos um erro na compilação da data de criação, tá? Nós podemos verificar aqui que é uma questão de precisão, então, o que nós podemos fazer é o seguinte, nós podemos converter isso daqui só para a data, tá?

**[04:30]** Não precisamos verificar o horário de fato. Então, deixa eu colocar aqui, data, beleza, nós não tivemos esse problema com categorias, porque no momento em que nós geramos essa lista aqui, no momento em que nós geramos a lista de categorias para os testes de categoria, é claro, nós já fixamos a data de criação como sendo simplesmente a data, e desconsideramos a hora, tá? Então, por isso que não temos erro lá em categorias. Vou colocar novamente para rodar, e agora nós verificaremos se todos os testes serão executados com sucesso. E aqui está, todos os testes foram executados e todos os testes passaram, tá? Então, dessa forma nós finalizamos a parte do Search Cast Member. Eu espero que você tenha gostado, e nós nos vemos na nossa próxima aula.

---

← [Testes e2e da query SearchGenre](../m16-api-graphql-membro-de-elenco/f337-m16-a05-testes-e2e-da-query-searchgenre.md) · [Testes manuais](../m16-api-graphql-membro-de-elenco/f337-m16-a07-testes-manuais.md) →
