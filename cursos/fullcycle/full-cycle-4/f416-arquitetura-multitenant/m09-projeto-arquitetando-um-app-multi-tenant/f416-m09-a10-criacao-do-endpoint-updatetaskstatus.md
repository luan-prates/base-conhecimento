---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Projeto: Arquitetando um app multi-tenant"
aula: 10
titulo: "Criação do endpoint UpdateTaskStatus"
duracao: "07:01"
status: transcrita
conteudo_id: 17618
video_id: "478bea7d-4907-49c3-922b-d5d1028a203e"
temas: []
---

# Criação do endpoint UpdateTaskStatus

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Projeto: Arquitetando um app multi-tenant](f416-m09-projeto-arquitetando-um-app-multi-tenant.md)

← [Criação do endpoint UpdateTask](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a09-criacao-do-endpoint-updatetask.md) · [Criação do endpoint DeleteTask](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a11-criacao-do-endpoint-deletetask.md) →

## Transcrição

**[00:00]** Olá, pessoal, seja bem-vindo a mais uma aula. Nesta aula, vamos fazer um endpoint de atualização do status, aquele pet, tá? Vamos dar uma olhadinha aqui rápido. Vamos parar o projeto, tá rodando. Vamos dar uma fechada aqui e vamos olhar aqui a atualização do status. Então, a gente vai ter ali um model status update. um task status, um menu que já existe, vai ser um path. ID status, request params, vai ter um bole ali com status, a gente vai ter uma validação ali, validação do nosso custom validator. E aí, 204 sucesso, 400 erro com decode ID. 400 também decode body. Olha, vamos também ter um erro de negócio tratado, igual fizemos com o update, e um 500 ali, um genérico. Vamos ver aqui a regra de negócio. Validade dos parâmetros, se ocorreu um erro ali a validar, se existe, existe no ID, atualiza os status da tarefa, se ocorreu um erro, bem parecido ali com o update normal. Vamos lá, pessoal, vamos criar. Vou abrir aqui do lado de cá.

**[01:13]** E vamos começar. Vou fechar esse Documentation aqui por enquanto. Vamos abrir aqui o Controller, o Update Desk, tá? Como ele tem uma lógica bem parecida, eu vou copiar todo este código aqui, colocar para cá, e vamos mudar onde é preciso. Então, ele diz ali que eu tenho que colocar o ID, ele é um Status Update, tá? Então, aqui também vai mudar. E aqui, vamos lá. Eu vou receber um ID, eu vou tratar ali esse path pattern, vou ter um bodyzinho, olha, vamos colocar também aqui o body, deixa eu dar uma olhadinha como é que ele está aqui no projeto. Ele vai ter ali o status, ele é do tipo enans.taskStatus, ele vai ser um JSON status validate.

**[02:13]** Required on-off task status. É isso aqui, acho que está lá no main, registrado. Vamos dar uma olhadinha no main aqui. On-off task status. On-off task status. Então, é isso. Deixa eu conferir aqui. Tudo certo. Eu botei aqui o task ID. um uid.uid, e aqui vai ser um enchido pelo petparan, e aqui vai ter um igualzinho, igualmente ele, um tenant ID. Então, é isso, aqui no nosso projetinho, tá bom? Aqui, voltando ao controller, a gente fez o decode do body, deu errado, dá um bad request, deu sucesso, a gente vai lá, injeta o petparan, injeta o getid, o gettenantid, né?

**[03:11]** Chama o caso de uso. Se retornar um erro que a gente copiou de cima, vai retornar um bad request, um erro tratado de negócio. Se não, um erro genérico 500 e um no-contact. Perfeito. O nosso controller recebeu mais um endpoint ali feito. Agora vamos lá para o caso de uso. Caso de uso bem parecido também com o do update. Então vamos lá acelerar o nosso passo. Vou pegar o do Update aqui e o Exists é o mesmo, não vai mudar nada. Vou copiar e colar aqui, só muda aqui. Aqui embaixo é E1, só que muda. TaskExists, Model e UpdateTaskStatus, deve ser TaskStatus, mas também serve.

**[04:07]** Aqui eu vou copiar também esse cara de cá. Só que aqui não vai ser update, só vai ser um update status. A gente vai passar o modern, o update status, e aqui status. Um update task status. Deixa eu confirmar aqui no projeto. É isso mesmo. Então, aqui. Se eu validar, se existe a task by ID, ok. Vou dar um erro. Vou validar isso se ela não existe. No UpdateTaskStatus eu vou dar um update no banco, vou logar ali que eu tentei realizar no repository, e um erro com UpdateTaskStatus, como diz no projeto. Perfeito. E aqui o SendHistory não muda nada, seria igual a esse aqui. Vamos verificar.

**[05:02]** Isso aqui. Então, a description é que eu atualizei o status com esse cara aqui em cima. Task status updated. Show. Então, seguimos aqui para o use case. Então, repositor use case, terminamos. Repositor, exige by.d, já está a query lá preenchida. E agora a gente vai fazer a query do update status. Então, vamos lá. sqldb.new statement. Vai ser um context, vírgula... A query vai se chamar... Ela se chama taskUpdateStatusQuery, vírgula... Quais são os parâmetros que tem lá em cima? Vai ser o status, statusTenantId. Olha, ele agora pegou. statusTenantId.execute, beleza? Bem rápido, não é? Vamos fechar aqui.

**[05:58]** Vamos subir o projeto, make run. Se você lembra das validações lá, vamos testar agora. A primeira dela é o ID. Subiu. Vamos aqui no Insomnia. Vou fechar aqui. Vou fechar esse rapaz também e vou deixar o get. O get vai pegar o nosso carinha aqui de cima. Ele está com um to do. Então vai ser o test status. Eu vou botar done e com dois e. Ele tem que retornar aqui, olha. Não faz parte ali do nosso N1. Donnie, ele tá com um todo. E vai pra Donnie agora. Send. Olha, 204 no content. Vou experimentar pra pesquisar novamente. Agora tá Donnie e o updated edge também foi atualizado. Legal, né, pessoal? Então fizemos mais um endpoint agora de atualizar somente um campo dentro ali do meu banco, ou seja, um atributo somente. Bem legal, né? A gente usa o patch.

**[06:56]** E te vejo na próxima aula.

---

← [Criação do endpoint UpdateTask](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a09-criacao-do-endpoint-updatetask.md) · [Criação do endpoint DeleteTask](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a11-criacao-do-endpoint-deletetask.md) →
