---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Usecases account"
aula: 5
titulo: "Implementação e testes do caso de uso de remover account do grupo de subscribers"
duracao: "15:43"
status: transcrita
conteudo_id: 13218
video_id: "31653863-2adf-4e3e-ac12-d43933040a4b"
temas: []
---

# Implementação e testes do caso de uso de remover account do grupo de subscribers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Usecases account](f335-m08-usecases-account.md)

← [Implementação e testes do caso de uso de adicionar account ao grupo de subscribers](../m08-usecases-account/f335-m08-a04-implementacao-e-testes-do-caso-de-uso-de.md) · [Implementação e testes do caso de uso de criar plan](../m09-usecases-plan/f335-m09-a01-implementacao-e-testes-do-caso-de-uso-de-criar.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula passada nós fizemos os casos de uso, a gente andou trabalhando no Add to Subscribers Group, e agora a gente vai trabalhar no reverso, no Remove from Subscribers Group. Então, eu vou copiar esse cara aqui e já vou colocar aqui, e só vou mudar o nome aqui ó, Remove from Subscribers Group. E aí, basicamente, a gente vai receber aqui os mesmos parâmetros. Então, Account ID, Subscription ID, Group ID, e devolve um Subscription ID aqui. Esse Group ID ainda tá me causando um ruído quanto a ter ele aqui e ter também o nome, tá?

**[00:46]** Porque se o nome aqui já é Subscribers Group, a gente não deveria estar passando um ID, porque a tese deveria ser só sobre Subscribers Group. Senão a gente poderia estar usando esse use case pra tipo como um Remove from Group em geral, ou Add to Group em geral. O que eu acho que pode ser até mais interessante, tá bom? Então vamos fazer essa pequena mudança? Remove from Group, e esse aqui eu vou mudar também pra Add to Group. Inclusive, vou mudar aquele cara ali também, vou mudar ali também. Beleza, Add to Group, Add to Group test, default, beleza, é isso.

**[01:35]** Que agora, como isso é passando o Group ID, pode ser reutilizado pra vários cenários daqui. Beleza, então vamos criar o nosso default aqui, e eu vou na verdade copiar esse aqui e vou utilizar dele também. Então, Default Remove from Group, que vai ser a mesma base aqui. Então, o que a gente vai fazer? Default Remove from Group, vou até já mudar ali, porque eu acho que não renomeou. Então, Default, beleza. Beleza, fizemos isso aqui, vamos buscar o Subscription ID. O Subscription ID é o mesmo da métrica com Account ID, isso não muda. A diferença vai estar aqui.

**[02:20]** Então, primeiro, Remove User from Group. Então, passando o User ID e o Group ID, isso aqui também não vai mudar, isso aqui também não vai mudar. O que vai mudar, na verdade, é essas condições aqui. Na verdade, agora a gente vai remover, dependendo de outros status, e eu acho que fica até mais fácil. Na verdade, vamos criar aqui e depois a gente refatora. Então, quais são os status que a gente precisa ver agora? IsCancelled ou aSubscription.IsIncomplete. Qualquer um desses dois status.

**[03:15]** E, um E por fora, aSubscription.DueDate. Ou seja, o prazo de validade dessa Subscription is before localDateTime.Now. Ou seja, antes da data de hoje. E o before, beleza, porque no dia é igual mesmo, ainda é um dia que o cara tem inválido, beleza. E pra não ficar assim, não muito elegível, a gente pode refatorar esse cara aqui pra um método. IsRemovableStatus e esse cara aqui, IsExpired. Ou seja, já passou.

**[04:18]** Beleza, agora a gente tem que criar esses caras aqui na Subscription, que é basicamente, Dis.Status.InstanceOfCancelledSubscriptionStatus. E o Incomplete, que é basicamente, Dis.Status.InstanceOfIncompleteSubscriptionStatus. Beleza, fácil assim. Aí eu vou pegar lá o nosso teste, vou copiar aqui da mesma maneira. Default.RemoveFromGroup. E aí a gente vai só ajustar as lógicas.

**[05:05]** Então, Given.CancelledSubscription.And.DueDate.Past. When calls execute, should call IdentityProvider. Então, John.Accounts, vamos criar uma conta do John. O grupo qual a gente quer remover. Esse é o AccountID do John. Subscription, a própria Subscription aqui. Ah, na verdade, o SubscriptionID seria .ID, né? Acho que assim fica mais organizado. Beleza, assim fica mais organizado. A Subscription tem um detalhe, né?

**[05:54]** A Subscription precisa estar com o DueDate passado e cancelada. Então, deixa eu pensar em uma parada aqui. Porque a gente pode aplicar aqui um Execute. New. A gente não vai conseguir mudar o DueDate dela aqui. Então, acho que é melhor a gente, ao invés de usar essa Subscription aqui, a gente fazer uma nova com o If aqui. Então, New.SubscriptionID.Sub123.Versão1.AccountID. Expected. Ah tá, vamos passar isso pra cima.

**[06:40]** Vamos passar isso pra cima, não tem problema. E esse aqui vamos passar aqui pro topo, beleza. Expected.AccountID. Deixa eu ir quebrando a linha, só pra não ficar muito ruim de ver. PlenID.DueDate.Status. Tá, então vamos lá. PlenID. A gente não tem o Plen aqui, a gente vai precisar. Então, é Plus. Plen Plus. Plus.ID. DueDate.LocalDate.Now.-10.

**[07:27]** Vamos colocar "-1". Status. Canceled. Instant.LastRenewDate. Ou seja, LastRenewDate é Instant. A gente pode até usar o LocalDateTime. .Now.-10.-1.ToInstant. Com o TC. Lá, se eu não me engano, é o LastTransactionID, já o próximo. Então, isso aqui.

**[08:13]** E por fim, temos CreatedDate e UpdatedDate. Então, Instant.Now. E Now também. Beleza. Agora a gente tem a nossa Subscription em um estado OK pra gente utilizar. E esse cara aqui, a gente pode depois extrair pra um método, pra facilitar a usar em outros testes. Então, NewSubscriptionWith. Beleza. E aí, o status em si, vem pro parâmetro.

**[08:59]** Então, StreamStatus. E aqui a gente vai passar o Canceled. Beleza. E inclusive, esse cara aqui, pode vir pro parâmetro também. LocalDateTime. Date. Porque daí a gente consegue usar aqui. .ToLocalDate. Aqui, basicamente, .ToInstant. Porque na verdade é isso aqui. E isso aqui tudo a gente pega.

**[09:48]** E isso aqui a gente coloca pra uma variável e usa em todos os outros lugares. Date. Ou melhor, Instant. E aí usa aqui. E aqui, duas vezes. Show de bola. Assim fica fácil, porque daí a gente coloca só essa data como referência. E vai ser a data da última atualização. Vai ser a data de referência de tudo, que normalmente tende a bater. Beleza. Given Canceled Subscription and Due Date Past. Ou seja, a data no passado. Ele vai remover ali do cara. Inclusive aqui, é RemoveFromGroups.

**[10:35]** RemoveFromGroups. TestInput. Fica até melhor. Deixa eu só ver onde está quebrando. Ah, IsTrial, claro. IsCanceled. Para este teste, a subscrição precisa estar com CanceledStatus. Beleza. Opa. Wanted but Not Invoked. Account ID. Com o John. Espera aí. Deixa eu só ver. Account ID. Com o ID do John. Expected.

**[11:26]** Deixa eu ver o porquê que ele não passou ali. Ah, a gente não mudou o Target. Default RemoveFromGroups. Boa. Vamos lá. Wanted but Not Invoked. Account of ID. Vamos fazer o seguinte. Vamos entrar aqui. Deixa eu só. Achei estranho, porque o Input. Ah, olha só que maroto. Ele está pegando o Input do lugar errado. RemoveFromGroups.

**[12:11]** Input. Ah, claro gente. Faltou apenas isso. Apenas essa pequena importância. Remove. RemoveFromGroups. Input. Beleza. Agora vamos lá de novo. Claro. Isso que eu fiz não influenciaria nisso. Então, Subscription of ID. Recuperou a Subscription. Vamos ver se ela é Removable. Subscription Status. Status. Canceled.

**[12:57]** Expired. Subscription Date. Due Date. Cadê? Due Date. 22. Hoje é que dia? 21. Ou seja, não é Before. Acho que eu invoquei o método errado lá. Subscription Now. Minus 10. Está falando que a gente está no dia 22? What? Vai, vamos lá. Vamos mudar de novo. Deixa eu ver se... Ou então ele está pegando o modo errado.

**[13:42]** Pode ser. Deixa eu ver. A Subscription. Ah! Claro, gente. Poxa, eu estou moscando. Perdão. É Minus 10. Não com negativo. Menos com menos é mais. Eu viajei em vez de Add 10 com menos. Eu estava colocando menos direto. Claro, agora sim. Agora vai. Deixa eu ver aqui. Cadê? Due Date. Dia 20. Um dia atrás. Beleza. Claro, não queremos o Add. A gente quer o Remove. Mas já viu que já passou, né? Então, beleza. Agora sim, passou.

**[14:28]** Perdão pelo... Opa, passou não. Eu hein. Credo, gente. Unnecessary Studding Detected. Remove. Claro que é Unnecessary. Beleza. Show de bola. Passou. Está vendo como às vezes copiar e colar é bastante tricky, né? Mas agora passou. Então, ó. Remove from Group. Input, beleza? Estamos recebendo o Input correto. Eu acho que é até importante deixar a classe aqui .input, tá? Deixar a interface, no caso. Deixar bem explícito não acontece esse tipo de problema. E vamos só lá no teste do Add, porque aqui Add to Group, né?

**[15:14]** Mudou. Só isso. Bacana. Add to Group. E aqui, por exemplo, poderia ser Add to Group Input, né? Sim. Beleza. Show de bola. Então, fizemos a nossa última Use Case de Account. Espero que vocês tenham gostado. Novamente recomendo que vocês façam todos os outros testes para cobrir todos os cenários, todos os status bonitinhos. Depois compartilhar para eu ver, tá bom? Um abraço. Até a próxima aula.

---

← [Implementação e testes do caso de uso de adicionar account ao grupo de subscribers](../m08-usecases-account/f335-m08-a04-implementacao-e-testes-do-caso-de-uso-de.md) · [Implementação e testes do caso de uso de criar plan](../m09-usecases-plan/f335-m09-a01-implementacao-e-testes-do-caso-de-uso-de-criar.md) →
