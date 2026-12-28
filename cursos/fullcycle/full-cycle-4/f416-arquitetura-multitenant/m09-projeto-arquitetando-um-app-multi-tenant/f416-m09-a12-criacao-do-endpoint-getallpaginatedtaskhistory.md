---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Projeto: Arquitetando um app multi-tenant"
aula: 12
titulo: "Criação do endpoint GetAllPaginatedTaskHistory"
duracao: "10:29"
status: transcrita
conteudo_id: 17620
video_id: "04c1db1e-304f-4ca3-9cdc-2aa9cd13ee9c"
temas: []
---

# Criação do endpoint GetAllPaginatedTaskHistory

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Projeto: Arquitetando um app multi-tenant](f416-m09-projeto-arquitetando-um-app-multi-tenant.md)

← [Criação do endpoint DeleteTask](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a11-criacao-do-endpoint-deletetask.md) · [Criação do consumer CreateTaskHistory](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a13-criacao-do-consumer-createtaskhistory.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem com vocês? Jimmy, nessa aula nós vamos fazer o último endpoint aqui do nosso controller, tá? Seria o de busca de lista paginada de histórico da tarefa. Nosso CRUD de tarefa está todo pronto. Bacana, né? E agora nós vamos buscar os dados da outra tabela. Beleza? Vamos nessa. Vamos dar uma olhadinha aqui no projeto pra gente entender o que nós vamos fazer. Nós vamos ter ali um model de page params, então a gente vai ter um query params ali no nosso controlador, que a gente vai enviar um page, ele é requerido, e vamos mandar um page size, que ele também é requerido, e vamos ter os dois campos injetados. Vamos ter ali um tipo personalizado do Colibri, que é o tipo paginado, dentro dele vai estar o task history, que é esse Items aqui, e o Endpoint é o que? A API vem um TasksIdHistory, vamos ter ali o PatchParams do ID, o QueryParamsPagePageSize como encontra ali no módulo, e aí o tipo personalizado do Colibri vai retornar um Items e TotalItems pra você. E aí os status codes são Então, 200, 400 para a validação do patch para an ID, 400 se der um erro ali no query params, e 500 para um erro genérico, não tem nenhum erro tratado de regra de negócio. Vai validar os parâmetros ali no controlador. No use case vai buscar simplesmente a lista paginadas, bem simples. Se retornar um erro lá do repositório, nós vamos retornar este erro aqui tratado e retornar a lista. Bem tranquilo esse caso de uso, né, pessoal?

**[01:36]** Vamos fechar aqui, abrir no outro, carinha aqui ao lado, para nos ajudar, e vamos nessa. Primeira coisa que eu tenho que fazer, de acordo com o projeto, é pegar o ID. Então, vamos pescar esse cara aqui. E está pronto. Ou seja, se eu pegar o parâmetro, que está aqui no history, deu um erro 400 e tudo bem. Agora, nós vamos pegar um query parâmetro. Pegar ali o page, page size. Então, eu vou pegar aqui, vou pescar desse getall aqui. da tarefa, e... Não, peguei errado. Ctrl-C, Ctrl-V certinho aí, ficar de cima. Vamos lá. Então, aqui a gente vai ter um tipo diferente, esse task é History Page Parts. Pronto. Você vai fazer o decode ali, o Colibri vai fazer o decode, se não, funcionar de algum erro no decode vai retornar 400. Vamos popular logo esse carinha. Vamos puxar ali no projeto como é que tá. Beleza. Então aqui vai ter um page, que é o int 16. Esse minimum aqui é interessante, mas não vamos colocar, tá bom? Não complica. Page size, certinho também. Aqui vai ter o tenant id, que é do tipo uuid.uid, só que ele vai ser um campo injetado por nós, e o task.id está ali também. Então, é isso, fechamos ali o nosso modo. Bom, após o decoder do Caripanas, é chamar o nosso caso de uso. Então, a gente vai injetar ali os parâmetros que nós pegamos, vamos chamar o caso de uso e

**[03:27]** Foi isso, acabou. TestQueryHistoryPage. Ele vai chamar o caso de uso, executar, passar o contexto, enviar os parâmetros, tudo certinho. Não tem nenhum erro tratado de regra de negócio. E o JSONResponse ali com o status 200 e o body. Então, fechamos aqui, né, pessoal? Muito top. E aqui agora a gente vai tratar o... nosso caso de uso. O que é que tem ali na regra do caso de uso? Vai ser o quê? Simplesmente chamar o banco de dados e retornar o erro. Aproveitando, vamos logo fazer aqui o task history. Fala para vocês aqui o tipo paginado, do Colibri ali que trata para você os itens que vai retornar ali da paginação. Então, o que é que tem no task history aqui? Vamos dar um zoom.

**[04:14]** para enxergarmos aqui, vamos lá, é simples, é bem tranquilo, é id, vai ter o id id vai ter o description, que é do tipo string description e o created, created at, do tipo time.time com created, nosso padrão é, sabe o que é isso, certo? Então, fechamos ali o nosso outro modo, os dois modos que tem no nosso projeto de agora. Voltando para o caso de uso, nós vamos chamar ali o outro repositório, observe que nós temos dois, né? Vamos ter ali um result, erro. Só que não é getAllPaginated, né? É findAll. Enviamos os parâmetros, se retornar a erro, senão retorna o resultado. O erro é tratado, então, errors.new exceptions.error1 find all paginate task list, ou seja, de acordo com o figurinho. Vamos adicionar um log aqui, né? Login.error.ctx.error, vamos dizer qual é o erro.

**[05:43]** A ddparam.step, foi o step que deu erro, foi esse step aqui. Esse step aqui. Aqui a gente vai ter o params, params, e aqui embaixo vai ter a message. Isso. Então, a gente tem o login no erro, passa o contexto para o erro, o error, e temos ali o nosso login funcionando, o nosso use case e pronto. Vamos agora para só implementar o... Nossa query, né? Lá no repositório. A query já está pronta aqui, só esperando o comandinho. Então, vamos lá. O que a gente vai ter aqui? Vamos... Opa! Return. Vai ter um sqldb.

**[06:43]** New Page Query. Beleza? O que o New Page Query tem? Ali ele tem um .resolveugenetics do tipo models.taskhistory e no final ele executa o comando. Pronto. Aí agora ele está prontinho. Vamos ver o que tem dentro do New Page Query. Primeira coisa é o contexto. Depois nós vamos ter o tipo Page Query. Vamos dar uma descida neste carinha para enxergar. Então a gente vai ter um types.newpagerequest. Aí, muito bem.

**[07:34]** No new page request, vamos dar uma olhadinha no que pede aqui a documentação. Ele pede o page, o size e o order. O order é uma lista, você pode ordenar por mais cantos. Então, params.page e params.pageSize, não é isso? PageSize, isso aí. Agora a gente vai fazer a ordenação. Vai ser um array de types, com sorte. E aqui a gente vai fazer um types.newSort. Vai ser desk, porque eu quero que apareça o mais novo em cima, mais antigo embaixo. E qual é o campo que vai ser ordenado? Vai ser o th.createdHatch. Show. Agora a gente vai ter ali a query e os dois parâmetros. Vamos conferir.

**[08:20]** Isso mesmo, ele vai retornar Query e Spark. Então, aqui temos o find da Query, ele pede o tenant.edit primeiro, task.edit e está funcionando. Vamos ver? Vamos dar uma olhada lá. Vamos subir o nosso projeto, make run. Funcionou. Vamos ali no Insomnia. Vamos dar uma conferida ali no endpoint de task. Tem task. Vamos de history agora. Vamos fazer uma validação primeiro, tá? Vamos botar aqui uma task inválida. Send. Ó. Invalid UID, erro 400. Como deveria funcionar a primeira validação no nosso controle. A segunda validação é, se eu não enviar o page, o page requerido, Se eu não enviar o pageSize, o pageSize é também requerido. Então, funcionou. Agora é enviar para o caso de use e seguir o fluxo. PageSize requerido. Page, pageSize. Porque isso está dando um erro. Page e pageSize. Vamos dar uma olhadinha lá para ver o que fizemos de errado.

**[09:32]** Page params, page, page size, requerido, requerido. Ah, aqui não é. Aqui é form. Então, voltando. Vamos lá. Testando, só. Testando, ok, funcionou. Tirar o page. Olha lá, page requerido não está lá. E page size requerido não está lá. E aí, Funcionou. Items e Total Items, tudo bonitinho quando manda o figurino. Não tem, pessoal, como retornar resultado agora, porque o nosso consumer não está ainda codificado, onde ele recebe o evento sincronamente para registrar o histórico e salvar no bank, e depois nós vemos aqui no endpoint. Vamos fazer o seguinte. Próxima aula, vamos criar esse consumer, voltar aqui nesse Insomnia e testar ali e visualizar o histórico do Nataleto. Tudo bem, pessoal? Obrigado, te vejo na próxima aula.

---

← [Criação do endpoint DeleteTask](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a11-criacao-do-endpoint-deletetask.md) · [Criação do consumer CreateTaskHistory](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a13-criacao-do-consumer-createtaskhistory.md) →
