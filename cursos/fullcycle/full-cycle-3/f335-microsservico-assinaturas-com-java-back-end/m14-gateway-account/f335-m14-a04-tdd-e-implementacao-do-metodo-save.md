---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway account"
aula: 4
titulo: "TDD e implementação do método save"
duracao: "24:48"
status: transcrita
conteudo_id: 13245
video_id: "5c8bdf34-aa33-4469-b843-1936f3b564b8"
temas: []
---

# TDD e implementação do método save

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway account](f335-m14-gateway-account.md)

← [TDD e implementação do método accountOfId](../m14-gateway-account/f335-m14-a03-tdd-e-implementacao-do-metodo-accountofid.md) · [Persistindo os eventos de account](../m14-gateway-account/f335-m14-a05-persistindo-os-eventos-de-account.md) →

## Transcrição

**[00:00]** Bom, dando continuidade aqui ao nosso repositório de account, agora chegou a hora da gente fazer a persistência. Então, bora lá. O que a gente vai fazer aqui? Vamos criar um teste. Given empty table, when persist successfully, should have user at the end. Agora viajei meu nome, me senti especial.

**[00:48]** Então, vamos lá. Given when then. Given assert equals zero count accounts. Não tem que ter nada no banco de dados. Agora, a gente vai usar isso aqui. Na verdade, eu vou usar isso aqui tudo. Pra facilitar o nosso teste aqui. Então, coloquei aqui. E vou chamar o save. O save, ele retornou alguma coisa? Não lembro. Ah, retorna um account. Então, vou instanciar aqui. Account.with todas as informações.

**[01:35]** Expected ID. Expected Version. Expected. Então, var account. E aí, eu faço a verificação aqui que o account não mudou. E também vou buscar actual account. E também vou buscar a informação lá no nosso banco de dados. Então, a partir do momento que eu chamei o persisted, eu preciso verificar aqui que agora a gente tem um cara.

**[02:29]** Eu vou deixar esses asserts aqui em cima, na verdade, pra garantir que nada mudou. Agora, eu persisti esse cara. Eu vou chamar o nosso querido findByID. Aqui, né, accountOfID. ExpectedID.get. E vou fazer as mesmas verificações aqui, ó. E esse cara aqui, var actualAccount. E, é, accountActualResponse.

**[03:24]** E o actualAccount aqui é o que foi pro banco de dados. E voltou, né. Então, esse é o nosso teste de persistência. Agora, como que vai ser a implementação da nossa persistência, né. A gente vai ter basicamente aqui dois métodos, tá. A gente vai verificar. if unaccount.version igual a zero, return, melhor return não. A gente vai dar um createUnaccount. Se não, a gente vai chamar o updateElse.updateUnaccount.

**[04:20]** Então, vamos lá. E aí, a gente vai retornar aqui, ó, returnUnaccount. private void createFinalAccount. Vou chamar de account mesmo aqui. E, por fim, o update. Então, o create, ele vai ser finalVarSql. Vai ter aqui a sua SQL. E a gente vai chamar o dis.jdbc.update. Mentira, vai passar a SQL primeiro, né. Depois, alguns parâmetros.

**[05:07]** E depois o update. E aqui, a gente vai ter algo muito parecido, né. Então, parâmetros e update. O que vai mudar é que a SQL de cada um vai ser diferente. A SQL aqui do create vai basicamente ser... Deixa eu copiar esses aqui em cima. Deixa eu utilizar. Insert into accounts. Com isso aqui. Values. Dois pontos id.

**[05:54]** Dois pontos version. Version mais um. Não precisa necessariamente ser mais um. Ele pode ser só o version, porque ele vai ser a primeira insertion. Dois pontos userId. Dois pontos email. Dois pontos firstName. Dois pontos lastName. Mentira, aqui... Aí está tudo bem, não tem problema. FirstName, lastName. Agora document.

**[06:46]** Document number. Document type. Dois pontos address zip code. Dois pontos address number. Address complement. Address country. E agora a gente tem todas as informações sendo persistidas aqui. E para a query de update, ela é um pouquinho diferente. Então a query de update é... Update.

**[07:31]** Accounts. Patch. E aí é um mix desses dois aqui. Set. O id não seta, claro. Version igual a version. Mais um. IdpUser igual a userId. Com dois pontos. Email igual a email. FirstName igual a firstName.

**[08:22]** lastName igual a lastName. Document number igual a document number. Document type igual a document type. Address zip code. Address number. Address complement. E por fim o address country. Update set. E aí isso aqui vai de valor.

**[09:08]** O que vem aqui agora é o where id igual a dois pontos id. And version igual a dois pontos version. E show de bola. E aí a gente vai executar o update. O update precisa de muitos parâmetros, como a gente está vendo aí. Então o que eu vou fazer? Eu vou passar esse cara para o executeUpdate do replace. E nesse executeUpdate ele vai receber o account. Então vai receber o SQL e o account.

**[09:57]** E aí a gente vai precisar criar os parâmetros que a gente vai passar para o SQL. Parâmetros igual a new HashMap de string para o objeto. Então parâmetros.put e a gente vai ter que colocar tudo isso aqui. Vou selecionar isso aqui para ver se facilita para a gente. Beleza, já é alguma coisa. Parâmetros.put Então, version account.version Esse aqui deu ruim.

**[10:53]** UserId.account.userId.value E-mail.account.e-mail.value FirstName.account.name.firstName Account.name.lastName DocumentNumber.account.value Account.document.type Estamos indo, está saindo.

**[11:41]** Account.address.zipcode Só que esse cara pode ser nulo, então a gente precisa de uma validação aqui. If, diferente de nulo. Mentira, na verdade é o seguinte. FinalVar.address é igual a isso aqui. Aí a gente vai ver. Address, diferente de nulo. Address.zipcode. Address diferente de nulo. Address.zipcode.

**[12:28]** Vazio.zipcode. E aí para os outros é a mesma coisa. Aqui. Aí temos o AIG. E o version já foi. O version já acertou. Number. Complement. E por fim o country. Aí os parâmetros, a gente vai passar aqui para parâmetros. E executar o update.

**[13:15]** Com uma verificação inclusive. A gente pode pegar aqui. DataIntegrityViolationException. No caso não vou adicionar nenhuma verificação em cima. Mas é mais para vocês saberem que qualquer problema de constraint cai aqui. E eu vou dar um return nisso aqui na verdade. Que é a quantidade de rows que foram alteradas. Então eu vou colocar aqui no final. E para o nosso update, para o nosso create na verdade. A gente passa o account. E é isso. Mas para o nosso update. A gente vai pegar esse retorno.

**[14:03]** E if account == 0. A gente deve lançar uma exception aqui. Throw new IllegalArgumentException. Use account if id and version was not found. %formattedAccount.id.valueAccount.version Ou seja, porque se retornou que nenhuma linha foi alterada.

**[14:48]** Alguma coisa aconteceu de errada. E beleza, esse é o nosso persist. Vamos rodar com o debug aqui. A persistência da parada. Vou até colocar uma linha aqui. E aí vamos ver aqui o nosso método. Caiu aqui, detectou que é um create. Já passou pelo create, já passou pelo account aqui. Já temos todas as informações. E passou com sucesso. Gostaria de falar um detalhe para vocês. Lembra que no nosso migration. A gente usou char 32 aqui. Pois bem, esse char 32.

**[15:34]** Ele pode ter um problema. Se você não persistir corretamente o identificador. Porque o char 32. Ele sempre vai colocar 32 de espaço. Independente de quantos caracteres você coloque. Então se você colocar um identificador. Com menos de 32 caracteres. Se você colocar 1, 2, 3 por preguiça. Você vai achar esse tramp que vai ter um monte de espaço. E é por conta disso. Então, vou dar um exemplo aqui. Se a gente não coloca isso aqui. Deixa assim. Na hora que for. Depois que voltar da persistência. Aqui, se ele não quebrar em algum lugar.

**[16:26]** Ele vai estar cheio de espaço. Ah não, perdão. Não é nesse, é nesse. Aqui. Ele até quebrou. É, ele quebrou porque. De fato ele. Ele não vai encontrar, mas vamos ver se assim vai. Assim foi. É, enfim, estranho, sei lá. Não adicionou. Mas ok, vou deixar do jeito que estava lá. E aqui vou deixar do jeito que estava também. E é isso.

**[17:12]** Vamos rodar os dois testes aqui. Para ver passando bonito. Inclusive como a gente fez o save agora. Na verdade está faltando um teste. Que é o teste do update. A gente precisa ter também. Beleza. Então o teste do update. A gente pode utilizar esse cara também. O seed. Então o que eu vou fazer. Vou copiar aqui. Given. John Doe. Persisted. When update. Successfully should have. Should. Change user at the end of the operation.

**[17:57]** Então. O que eu vou fazer. Eu vou utilizar o mesmo John Doe aqui. Para ter um cara persistido no banco. E aí depois eu vou mudar as informações dele. Então aqui. Os primeiros. O ID eu vou manter. Claro. O version expected. Eu vou. Eu vou aumentar. Então eu espero que. A versão aumente um. Aqui inclusive. O expected version. Ele voltou zero. É porque foi create. Claro. O update. Eu espero que aumente. O expected user ID. Eu vou até mudar também. Vou colocar aqui. O e-mail.

**[18:43]** Eu vou mudar também. Vou mudar para. John Doe. É. Vou mudar para John Doe com W. Aqui com W. E aqui com dois H's. E o documento. Vai começar com 333. Aqui é 333. Agora o número é 3. A casa é 3. E o S. Beleza. Mudei todas as informações. E. Account WIFI. Vai dar um save. Uma row. Beleza. Então vou mostrar. O nosso teste aqui. Ele vai cair aqui. Agora é um update.

**[19:33]** No banco ele estava com a versão zero. Se não me engano. Então. O expected version. Ele está zero. Na verdade é o seguinte. Só para ficar mais coeso. O que a gente vai fazer aqui. Vamos pegar esse cara. E. Deixa eu ver. O expected version. Na verdade aqui vai ser zero. Acho que se a gente só fizer isso aqui. Já funciona. Vou rodar com o debug. Vou passar o expected version zero. Aquela versão que estava no banco. E a gente vai atualizar a informação aqui. Unexpected.

**[20:20]** Cast type. 32. Unique index or primary key. Violation. Ah. Pera aí. Ele detectou errado. É. É o seguinte. Não vai dar para usar isso aqui. Porque ele está. Ele está com a versão zero. Ele ia ter que ser o um. Não tem problema. Na verdade eu mudo aqui em cima. Expected version um. E aqui. Expected version. Está tudo bem. Show. Vamos lá. Vou rolar de novo. Quando ele persiste.

**[21:05]** No create. No create a gente faz o bump para um. Não faz? Vamos ver. Actual dois. Ah tá. Como ele está fazendo um bump. Ele espera. Que seja. Dois. E aqui o create. Ele está esperando que seja zero. Mas no create. No create. Ele cria como zero. Ele vai recuperar como zero. E vai persistir como um. E assim sucessivamente. Ah. Então. O outro que estava zero. Ele deveria passar zero.

**[21:51]** Ia persistir como um. Não vai fazer diferença. Aqui pode ser como um. E aqui vai ser como zero. Porque ele persistiu. Só criou na verdade. Aqui é zero. Vamos ver. Então aqui que quebrou. Values. Cast. Unique index or primary key validation. Accounts ID. Values. Accounts. Ah.

**[22:38]** Não. Pera aí. Não pode. Ah. Entendi. Entendi o bug agora. Na verdade fui meio lento. Mas agora entendi. O create. Ele tem que dar um bump. Porque senão ele nunca vai sair do create. Mais um. O create. Ele vai ter que dar o bump. Porque ele tem que persistir como um. Senão ele sempre vai ficar indo nesse loop aqui. O create é eterno. Isso aí. Então. Esse aqui vai estar como um. Porque o seed vai estar como um. Porque ele persiste como um. Esse aqui é o update. Esse aqui é o create. Expected version. Esse aqui é um. Um.

**[23:27]** E dois. Agora sim. Expected to. Mas foi um. Ah tá. Claro. Esse aqui é um. É o que ele espera mesmo. Agora sim. É isso. Fizemos então o getById. O create. E o querido save. AccountId in version 1 was not found. Expected.

**[24:13]** Ah tá. Aqui o expected tem que ser zero. Aqui o expected não. Aqui a versão inicial é com zero. Opa. Ah tá. Aqui também é zero. E show de bola. Então temos o nosso account sendo persistido corretamente. Mas não é tudo. Porque a gente ainda precisa persistir o quê? Os eventos de domínio. Então isso a gente vai fazer na próxima aula.

---

← [TDD e implementação do método accountOfId](../m14-gateway-account/f335-m14-a03-tdd-e-implementacao-do-metodo-accountofid.md) · [Persistindo os eventos de account](../m14-gateway-account/f335-m14-a05-persistindo-os-eventos-de-account.md) →
