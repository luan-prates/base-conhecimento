---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Projeto: Arquitetando um app multi-tenant"
aula: 13
titulo: "Criação do consumer CreateTaskHistory"
duracao: "07:19"
status: transcrita
conteudo_id: 17621
video_id: "64bb41ba-9e17-42a0-b7f8-ab913c273704"
temas: []
---

# Criação do consumer CreateTaskHistory

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Projeto: Arquitetando um app multi-tenant](f416-m09-projeto-arquitetando-um-app-multi-tenant.md)

← [Criação do endpoint GetAllPaginatedTaskHistory](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a12-criacao-do-endpoint-getallpaginatedtaskhistory.md) · [Testes de Producers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a14-testes-de-producers.md) →

## Transcrição

**[00:00]** Olá, pessoal. Vamos à nossa aula, onde vamos criar o nosso consumidor do histórico. Então, vamos nessa. Vamos dar uma olhadinha no projeto dele aqui, o que é que diz, né? No fluxo de cadastro histórico de tarefa, nós vamos ter um módulo ali que vai receber o task.edu, description, tenant.edu. Acho que nós já fizemos isso no endpoint de create task, né? Vamos dar uma conferida aqui, rápida. Isso aí, está criado já. E nós vamos consumir ali a fila. Já estamos consumindo ali no consumer e o message board de acordo com o model. Vamos validar os dados enviados na mensagem, porque task ID e prescription são requeridos. Vamos inserir o histórico da tarefa e, se ocorrer um erro, vamos retornar ao erro personalizado. Muito simples, pessoal, o caso de uso. Vamos lá. Colocando ele aqui em outra tela. Vamos dar uma olhadinha no nosso consumer.

**[00:57]** e nosso consumidor. Colocamos aquele log só para nos ajudar a ver ali funcionando e vamos remover ele e começar a trabalhar. A primeira coisa que a gente vai fazer é var model ou message. Temos um message aqui, mas fica legal mesmo. Então vamos botar model, ser models.taskQueryHistoryCreated, que é o que nós esperamos ali na mesa. E agora vamos chamar o Colibri para fazer o decode dessa mensagem. Vai ser mensage.decode invalidateMethod. Tem só o decode e tem o decode por validação. Nós queremos que ele valide e o model é um conteúdo de model. É isso? Se retornar um erro, vamos retornar um erro, o erro que retornar o decode para a gente Descubra o que está acontecendo. Depois vamos chamar o caso de uso. Mas antes disso, nós vamos inserir no model o tenant ID. Está vindo lá na mensagem. Então, vai ser message.outcontext.getTenantID. Deixa eu ver, eu acho que não. Message.outcontext.getTenantID.

**[02:15]** Ah, está certinho. Só que temos um detalhe aqui, que é o uuid.mustpass. Vou botar aqui para passear, que ele vem como... Ele vem como o string, e nós queremos o id. É a mesma coisa lá do controle. Vamos chamar o caso de uso, e createTaskRistExecute. Se retornar o erro, nós vamos retornar o erro para lá. Se não, vamos dizer que funcionou tudo bem. Então, o nosso consumo é basicamente isso, pessoal. Tem aqui o queueName, E nós temos ali o decode da mensagem que chega. Ela chega ali como N, né? Ela chega como N. Vamos fazer a injeção do tenant AD pelo authentication context que está aqui. E vamos chamar o caso de uso para trabalhar. Vamos lá para o caso de uso. Puxando aqui o projeto, nós vamos ter basicamente o quê lá? É chamar o insert e retornar o erro tratado e finalizou. Então, vamos lá. Vamos chamar ali de ifError.

**[03:16]** .paskhistory.insert, ele espera o contexto, vírgula, o model. Se retorna um erro, retorna o erro, se não, finaliza aqui. Ok. Só que tem um detalhe, a gente vai fazer erro pra página, erro.new, vai ser um exceptions.error1.insertTestHistory e login.error.ctx.error.addParam addparams.step.model.message.boot.

**[04:36]** O nosso caso de uso ocorreu um erro no page show. Está aqui, prontinho. Retorna Neo se tiver tudo certo. E vamos ver ali como é que está o insert. Olha, a query está pronta. Vamos chamar agora o sqrtb.newstatement, não retorna nada, ctx, vírgula, a query é tasks, history, tasks, history, Insert query, vírgula, o parâmetro que a gente envia é model.tenantId, model.taskId e model.description.execute. Execute state. Pronto. Finalizamos, pessoal. Deverá estar tudo funcionando corretamente. Tenant, task e description. A query está certinha e vamos testar.

**[05:37]** Ok, funcionou. Eu vou limpar esse console aqui. Se eu exibir alguma coisa, nós vamos pegar e vamos testar. Vou dar uma subida aqui no Insomnia para a gente ver. Se aparecer algum logo, nós vamos pegar aqui na visão. Nós temos uma tarefa, vamos apagar essa tarefa, tá? E vamos criar uma outra. Então, vamos criar logo outra, mais fácil. Vamos criar uma nova tarefa aqui, send, que é essa que a gente vai trabalhar. Então, testenv, tasked, close. Vamos lá, vamos fazer um update dessa task também.

**[06:35]** Fizemos um update. Vamos atualizar o status dela também. Deveria ter três históricos dessa task. Vamos lá agora fazer um getAllTasks. A tarefa está aqui. E vamos pegar o histórico dessa tarefa. Olha lá, que legal. Funcionou perfeitamente. Primeiro nós criamos, depois nós atualizamos, depois atualizamos o status. Ou seja, a nossa ordenação ali funcionou. Está retornando o paginado, bonitinho. em três itens. Então, pessoal, como é fácil e legal, concluímos ali o consumidor, não tem nenhum erro no log aqui, tá tudo funcionando lindamente. Beleza, pessoal? Obrigado, te vejo na próxima aula.

---

← [Criação do endpoint GetAllPaginatedTaskHistory](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a12-criacao-do-endpoint-getallpaginatedtaskhistory.md) · [Testes de Producers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a14-testes-de-producers.md) →
