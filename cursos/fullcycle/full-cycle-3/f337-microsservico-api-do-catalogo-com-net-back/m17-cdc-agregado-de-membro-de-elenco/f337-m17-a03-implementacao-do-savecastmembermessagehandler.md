---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Membro de Elenco"
aula: 3
titulo: "Implementação do SaveCastMemberMessageHandler"
duracao: "03:55"
status: transcrita
conteudo_id: 12714
video_id: "1d263c54-468c-4e50-beb5-1f61f4e13648"
temas: []
---

# Implementação do SaveCastMemberMessageHandler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Membro de Elenco](f337-m17-cdc-agregado-de-membro-de-elenco.md)

← [Testes e2e do consumidor](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a02-testes-e2e-do-consumidor.md) · [Implementação do DeleteCastMemberMessageHandler](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a04-implementacao-do-deletecastmembermessagehandler.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. Nesta aula, nós iremos criar um Message Handler, Save Cast Member Message Handler, que é responsável pela manipulação dos eventos de criação, atualização e leitura de membro de elenco. Então, nós iremos aqui na pasta Consumers, dentro do projeto infra.message, dentro de Message Handlers, criar um novo diretório, que será o diretório Cast Member. E aqui dentro, nós iremos criar os nossos Message Handlers. Então, nós teremos aqui, primeiramente, o Save Cast Member Message Handler. Beleza? E aqui, nessa classe, nós precisamos que ela estenda a interface iMessageHandler para Cast Member Payload Model. Então, nós vamos aqui importar todos esses usings, beleza? E aqui, nós vamos colocar a implementação do nosso Handle Message Async. É claro que, para nós conseguirmos manipular este evento, nós precisamos do Mediator. Nós precisamos transformar esse Message Model de Cast Member Payload Model em um Input, e esse Input vai ser enviado para o Mediator, e o Mediator vai entregar esse Input lá para o nosso Use Case. Então, nós teremos aqui, primeiramente, um private read-only iMediator, que nós chamaremos de Mediator mesmo. Beleza?

**[01:18]** Nós vamos inicializar este campo aqui no Constructor. Aqui dentro, o que nós precisamos fazer é o seguinte, nós precisamos de um Input. Então, nós teremos aqui o nosso Save Input, e ele vem de MessageModel.Payload.After. Então, nós queremos sempre o registro atualizado, por isso que nós acessamos o After. Então, nós temos aqui as propriedades, e nós podemos criar um método no nosso Cast Member Payload Model, que vai ser um método para transformar essa instância, ou, na verdade, criar uma instância de Save Cast Member Input. Então, nós teremos aqui um public SaveCastMemberInput. Nós vamos colocar o nome aqui de SaveCastMemberInput. Beleza? Nós já temos até uma própria sugestão aqui que o Copilot nos envia, tá? Mas é uma sugestão que, como nós podemos ver aqui, não é a implementação correta, tá?

**[02:11]** Então, nós vamos utilizar o construtor. Beleza? Nossas propriedades são privadas, por isso nós não conseguimos instanciar daquela forma. Aqui nós precisamos passar primeiramente o ID, depois o nome, depois o type e, por fim, o createdAt. Perfeito? Agora nós podemos voltar aqui ao nosso SaveCastMemberMessageRender, e agora nós teremos o nosso True SaveCastMemberInput. Beleza? E, por fim, nós vamos colocar aqui um Async. Acabei apertando a tecla Insert, mas agora ficou certo. E nós teremos aqui um AwaitMediator.send. E nós vamos aqui enviar, na verdade, um Save. Aqui nós vamos enviar diretamente o Save Input, né? Beleza? E o Cancellation Token. Nós podemos ver aqui algumas sugestões do Copilot, mas nem sempre ele acerta, né?

**[03:09]** Então, muitas vezes acaba atrapalhando, mas é até ele pegar o jeito, né? Eu acabei de instalar aqui, mas é uma ferramenta muito interessante, tá? Então, nós estamos aqui enviando o Save Input para o nosso Mediator, e o Mediator entrega para o respectivo Use Case. E, dessa forma, nós temos aqui o nosso MessageHandler implementado, tá? Eu não vou testar agora, não vou executar os testes neste momento, porque nós ainda não criamos a... não configuramos a gestão de dependência, tá? Então, eu vou criar, primeiramente, o nosso outro MessageHandler, na nossa próxima aula. Depois, nós faremos a configuração de gestão de dependências. Então, nós iremos executar os testes, tá? Espero que você esteja gostando. Nós nos vemos na nossa próxima aula.

---

← [Testes e2e do consumidor](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a02-testes-e2e-do-consumidor.md) · [Implementação do DeleteCastMemberMessageHandler](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a04-implementacao-do-deletecastmembermessagehandler.md) →
