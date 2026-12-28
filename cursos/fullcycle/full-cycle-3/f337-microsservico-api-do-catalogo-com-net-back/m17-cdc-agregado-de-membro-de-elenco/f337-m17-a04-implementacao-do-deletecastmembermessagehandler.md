---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Membro de Elenco"
aula: 4
titulo: "Implementação do DeleteCastMemberMessageHandler"
duracao: "04:17"
status: transcrita
conteudo_id: 12715
video_id: "1682e7f7-8d8a-4e66-88c1-313993150c07"
temas: []
---

# Implementação do DeleteCastMemberMessageHandler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Membro de Elenco](f337-m17-cdc-agregado-de-membro-de-elenco.md)

← [Implementação do SaveCastMemberMessageHandler](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a03-implementacao-do-savecastmembermessagehandler.md) · [Injeção de dependências](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a05-injecao-de-dependencias.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. Nesta aula nós iremos criar um MessageHandler DeleteCastMemberMessageHandler, beleza? Como o próprio nome sugere, é pra nós manipularmos os eventos de exclusão de registros de membro de elenco. Nós iremos adicionar aqui uma nova classe na pasta CastMember e essa classe será a classe DeleteCastMemberMessageHandler. Da mesma forma nós precisamos de implementar um iMessageHandler e no nosso caso esse iMessageHandler é de CastMemberPayloadModel, então é o mesmo model, tá? Nós vamos importar aqui todas as referências, beleza? E vamos implementar o RandomMessageAsync. Aqui nós teremos duas dependências nessa classe. Nós teremos o Mediator, assim como nós tivemos para o Save. Então nós vamos definir aqui um iMediator, Mediator da mesma forma, porém nós teremos também aqui um Logger, tá? Esse Logger vai ser importante porque, assim como nós fizemos para os outros MessageHandler de exclusão, caso aconteça de nós recebermos o registro e nós já não termos esse registro lá no Elasticsearch, nós não precisamos fazer nada, tá? Nós vamos capturar a exceção, nós vamos logar e beleza, o registro já não existe, então está tudo certo. Nós vamos aqui declarar o nosso Logger corretamente, beleza? Nós iremos agora criar o constructor declarando aqui, ou recebendo essas duas instâncias, do Mediator e do Logger e aqui dentro, na nossa implementação, nós precisamos de um braquete, né? Como eu disse, nós precisamos aqui fazer a manipulação dessa exceção, tratar a exceção do tipo NotFoundException, beleza? É a exceção que nós iremos tratar e caso

**[01:40]** nós recebamos essa exceção, nós vamos só logar, então nós teremos aqui o LogError e nós teremos uma mensagem dizendo que não foi encontrado esse CastMember. Então nós iremos aqui criar esse Log, né? Passando a exceção com essa mensagem aqui, tendo o parâmetro Message e o nosso MessageModel. Quando nós colocamos o arroba aqui antes do nosso parâmetro, no nosso template, automaticamente, quando nós estivermos utilizando o Serilog, nós iremos ver essa mensagem sendo desserializada, tá? Nós temos esse MessageModel que é um objeto, então, por padrão toString, ele vai retornar simplesmente ali o tipo do objeto e não quais são as propriedades e seus valores. Quando nós utilizamos o Serilog e fazemos isso daqui, automaticamente esse valor é serializado. Então nós vamos ter aqui toda a informação por string em formato JSON, beleza? Aqui no nosso bloco try agora nós vamos ter a nossa lógica.

**[02:41]** Inclusive nós já temos aqui uma sugestão de implementação, não queremos essa sugestão. Aqui nós faremos o seguinte, como nós temos o toSaveCastMemberInput, nós teremos um outro método agora para, deixa eu fechar aqui, para o deleteCastMemberInput e nós teremos showDeleteCastMemberInput e aqui nós temos a sugestão correta agora, tá? Onde nós estamos instanciando esse deleteCastMemberInput que possui simplesmente uma propriedade que é a propriedade id que nós passamos através do construtor, beleza? Nós vamos voltar aqui, agora nós teremos o nosso deleteInput que vai vir do nosso messageModel, payload, agora nós precisamos acessar o before, né? before.toDeleteCastMemberInput. Nós precisamos acessar o before porque o after ele vem nu, porque o registro foi excluído. Então depois deste evento nós já não temos informação nenhuma, então nós precisamos acessar o before. E agora nós chamamos o mediator, tá? Inclusive nós temos uma sugestão aqui, mas eu vou colocar async e agora sim provavelmente nós teremos uma sugestão correta, né?

**[03:47]** Vamos verificar aqui. Beleza, agora sim nós recebemos a sugestão correta, então nós já podemos ver que o GitHub Copilot já está aprendendo, já está conhecendo o nosso projeto, né? Perfeito, temos aqui a nossa implementação, então todos os nossos message renders para CastMember já foram criados, temos somente dois. Na próxima aula nós iremos configurar as injeções de dependências, iremos então executar os nossos testes para verificar se tudo está funcionando corretamente. Vejo você na nossa próxima aula.

---

← [Implementação do SaveCastMemberMessageHandler](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a03-implementacao-do-savecastmembermessagehandler.md) · [Injeção de dependências](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a05-injecao-de-dependencias.md) →
