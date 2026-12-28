---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Projeto: Arquitetando um app multi-tenant"
aula: 11
titulo: "Criação do endpoint DeleteTask"
duracao: "04:14"
status: transcrita
conteudo_id: 17619
video_id: "80c54a49-e005-4763-ba1f-9e30c25be54c"
temas: []
---

# Criação do endpoint DeleteTask

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Projeto: Arquitetando um app multi-tenant](f416-m09-projeto-arquitetando-um-app-multi-tenant.md)

← [Criação do endpoint UpdateTaskStatus](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a10-criacao-do-endpoint-updatetaskstatus.md) · [Criação do endpoint GetAllPaginatedTaskHistory](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a12-criacao-do-endpoint-getallpaginatedtaskhistory.md) →

## Transcrição

**[00:00]** Olá, pessoal. Seja bem-vindo a mais uma aula. Nesta aula, pessoal, vamos criar o endpoint de exclusão de tarefa. Tudo bem? Vamos lá. Então, deixa eu parar aqui o terminal. E vamos começar. Então, aqui em controller, vamos ver aqui o deletar tarefa. Ah, antes, vamos dar uma passadinha na documentação, né? Não vamos antecipar as etapas. Aqui vamos ver. Ele vai ser um cara bem simples, não vai ter nenhum model, vai ter um endpoint delete e vai receber um patch param, vai ter um 204 se tiver tudo certo, dois tratamentos ali, um para o decode do ID, do patch param, um erro caso esse ID não exista e um erro genérico.

**[00:47]** Validar se existe a tarefa. Ocorreu um erro, validar. Erro existe. Existe a tarefa com endformato não, task não. Excluir tarefa. Não vai ter mensagem também para enviar. Vai ser um endpoint mais simples. Bom, então vamos lá. Vou puxar ele para cá. E vamos nessa. Eu vou copiar uma parte aqui desse update, que segue a mesma linha. E vamos lá. Ele não vai ter aqui nenhum bore, então eu vou apagar essa parte. Não vai ter também aqui esse preenchimento. E vamos ver aqui. Ele vai fazer o... Vai fazer o pet para, vai pegar o pet para, com o nome id, que é o nome que está aqui. O caso de uso vai ser o deleteTaskUseCase. E esse deleteTaskUseCase, o que ele espera lá? Vamos dar uma olhada aqui. Ele espera o taskId e o tenantId. Então, vai ser param e o...

**[01:45]** Authentication Context. Se não existe, tem a validação ali, não é isso? Ali, Bad Request, não existe o ID. E se for um erro genérico, o erro 500 e o Empty Response no Context. Tudo certo aqui. Fechamos aqui o nosso endpoint. Agora vamos para o caso de uso, ele tem menos etapas. Vamos validar ali, vamos copiar o que já existe, né? Seria esse carinha aqui igualzinho. Validar se o id já existe. Não tem aqui esse model. É task.id e tenant.id. Se ele existir, task.id e tenant.id, ele vai retornar ali task.reposita.exit.by.id, vai logar ali, vai dar um erro de delete, esse carinha aqui em cima, e erro em task, senão não existe. Agora vamos fazer o delete.

**[02:44]** Vou copiar aqui o update para ser mais rápido. E vamos colocar aqui. Ele vai fazer um delete. Tem um delete lá do banco. Tem o task, o tenant, a mesma coisa. E eu vou trocar aqui para delete, aqui task, aqui tenant, o caso de uso e erro um delete task, como diz o figurino. Deixa eu confirmar aqui. É isso aí. Fechamos e agora vamos lá no repositório. Usamos o XHTBID que já tem e agora a gente vai implementar o endpoint, a consulta do delete, o repositório. Então, new statement, não retorna nada, pode ser um statement, delete task query, o delete task query tem o tenant e o task edit, tenant e o task edit. Fechou, bem rapidão. Vamos testar. Vamos subir o projeto.

**[03:44]** Subiu o projeto, vamos no Insomnia. Nós temos ali na base esse carinha ainda e vou mandar excluir ele aqui. Ele pede o parâmetro ali, normal, não tem body e 204. Fechou, está funcionando o nosso endpoint. Vamos ver se ele excluiu, só tem que retornar o daqui de baixo, tarefa 9.3. Deixa eu ver. É isso mesmo, só ficou a tarefa 9.3. A outra foi excluída. Beleza, pessoal? Até mais.

---

← [Criação do endpoint UpdateTaskStatus](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a10-criacao-do-endpoint-updatetaskstatus.md) · [Criação do endpoint GetAllPaginatedTaskHistory](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a12-criacao-do-endpoint-getallpaginatedtaskhistory.md) →
