---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Gênero"
aula: 9
titulo: "Implementação do Delete Genre Message Handler"
duracao: "04:40"
status: transcrita
conteudo_id: 12264
video_id: "6fa3092a-8730-4bc3-9b66-f1698c8b9c7c"
temas: []
---

# Implementação do Delete Genre Message Handler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Gênero](f337-m13-cdc-agregado-de-genero.md)

← [Correção dos testes e2e do GenreConsumer](../m13-cdc-agregado-de-genero/f337-m13-a08-correcao-dos-testes-e2e-do-genreconsumer.md) · [Injeções de dependências do Delete Genre Message Handler](../m13-cdc-agregado-de-genero/f337-m13-a10-injecoes-de-dependencias-do-delete-genre-message.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E agora que nós já finalizamos a implementação do Message Handler para o Save Genry, nós já criamos os testes, já verificamos que tudo está funcionando. Claro, ainda precisamos adicionar uma camada de autenticação às nossas chamadas HTTP, porém até o momento tudo está ok. Nós iremos agora então criar um Message Handler para o Delete Genry. Primeiro, vamos dar uma olhada nos testes que nós temos. Nós temos aqui o teste do Delete Genry comentado, eu havia deixado comentado aqui, mas agora nós já podemos descomentar esse teste. Beleza, vamos só revisar como nós estamos testando esse Delete Genry e nós fazemos da seguinte forma, nós criamos uma lista de gêneros, nós salvamos esses gêneros lá no Elasticsearch, então todos esses gêneros são indexados lá no Elasticsearch. Em seguida, nós escolhemos um gênero dessa lista, que no nosso caso nós estamos utilizando o gênero no índice 2 da nossa lista, nós criamos uma mensagem válida com a operação de delete, utilizando o nosso gênero de exemplo, ou seja, nós vamos utilizar o id desse gênero na posição 2 do examples list, nós criamos aqui uma variável setando o message.payload.before, lembrando que nós estamos trabalhando com uma mensagem de delete, portanto somente o before possui valor. Em seguida, nós publicamos essa mensagem, aguardamos dois segundos para que a mensagem tenha tempo de ser processada, nós fazemos uma consulta no Elasticsearch logo em seguida, obtendo um documento com o gênero, ou melhor dizendo, com o id sendo genry.id, e nesse caso a resposta deve ser que não

**[01:41]** foi encontrado nenhum documento com esse id, e nesse caso significa que o gênero de fato foi excluído do banco de dados. Então esse aqui é o teste, bem simples, não tem muito segredo. Bom, vamos fechar essa classe e nós vamos agora criar o nosso message handler. Aqui no projeto infra.message, dentro de consumers, ou melhor dizendo, dentro de consumers, dentro de message handlers, dentro de genry, nós teremos uma nova classe, que será a classe delete.genry.messageHandler para seguir o mesmo padrão, nós iremos aqui implementar imessageHandler para genry.payloadModel, vamos criar a implementação, nós teremos aqui duas dependências, que será o mediator e o logger. Então deixa eu colocar aqui, deixa eu importar as referências, deixa eu inicializar todos esses campos no construtor, tanto mediator quanto logger, perfeito, e aqui no nosso random message nós teremos primeiro um bloco try-catch, tá?

**[02:46]** Opa, por que nós teremos try-catch? Porque para o caso de nós termos um gênero que por algum motivo não foi encontrado, tá? Essa é uma exceção que não deveria acontecer, mas se acontecer, nós queremos simplesmente logar essa mensagem e queremos ignorar este evento, tá? Então deu erro de not found exception, a nossa intenção era excluir aquele documento, mas se o documento já não existe, beleza, nós simplesmente logamos uma mensagem de erro. E a mensagem de erro será a seguinte, generally not found. Então nós faremos aqui um log error, passando a exceção, passando essa mensagem e logando todo o message model que nós estamos recebendo como parâmetro, tá? Quando nós colocamos aqui esse arroba, relembrando, e utilizamos o serilog, o que acontece aqui é que esse message model, ele é serializado para JSON e nós vamos ter aqui todas as informações da mensagem aqui beleza? E aqui dentro do trackette nós teremos primeiro o nosso ID obtido a partir do message model payload before, opa, before.id e agora nós teremos o input do nosso use case que será um new delete general input passando o ID. Basta agora nós chamarmos o mediator, então await, mas nós precisamos de um async aqui, então deixa eu colocar o async, await, mediator, né, eu estava colocando use case, mas é mediator, send input, passando o nosso cancellation token e é isso. Esse aqui é o nosso message render. Aparentemente tudo certo, mas nós

**[04:30]** precisamos testar. Para que a gente consiga testar, nós precisamos fazer a configuração das injeções de dependências, porém isso nós faremos na nossa próxima aula. Eu espero que você tenha gostado, nós nos vemos lá.

---

← [Correção dos testes e2e do GenreConsumer](../m13-cdc-agregado-de-genero/f337-m13-a08-correcao-dos-testes-e2e-do-genreconsumer.md) · [Injeções de dependências do Delete Genre Message Handler](../m13-cdc-agregado-de-genero/f337-m13-a10-injecoes-de-dependencias-do-delete-genre-message.md) →
