---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Rest API subscription"
aula: 1
titulo: "TDD e implementação do endpoint de criar subscription"
duracao: "14:23"
status: transcrita
conteudo_id: 13233
video_id: "5325bbe2-e4e5-4894-8213-41dc4f542136"
temas: []
---

# TDD e implementação do endpoint de criar subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Rest API subscription](f335-m13-rest-api-subscription.md)

← [TDD e implementação do endpoint de modificar plan](../m12-rest-api-plan/f335-m12-a02-tdd-e-implementacao-do-endpoint-de-modificar-plan.md) · [Resolvendo accountid com base no usuário logado](../m13-rest-api-subscription/f335-m13-a02-resolvendo-accountid-com-base-no-usuario-logado.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula e bom, na aula de hoje a gente vai começar o REST API de Subscription, que são APIs bem finas que fazem bastante coisa. Então, bora lá! Eu vou começar pelos testes, igual a gente fez para as outras, então eu vou copiar aqui o do plan e vou chamar de Subscription REST API. Eu vou limpar os testes aqui, vou deixar só o primeiro aqui, vou tirar por enquanto isso aqui, na verdade não precisamos tirar porque a gente sabe que a gente vai usar.

**[00:50]** Então, CREATE SUBSCRIPTION INPUT, eu vou até mudar aqui o nome, CREATE SUBSCRIPTION INPUT CAPTOR, CREATE SUBSCRIPTION e por enquanto é isso. Então, CREATE SUBSCRIPTION aqui, GIVEN VALID INPUT WHEN CREATED SUCCESSFULLY SHOULD RETURN SUBSCRIPTION ID, deixa eu ver aqui, ele retorna um ID, ele recebeu um account ID e um plan ID aqui. Beleza, então, o que a gente vai fazer basicamente? A gente precisa mocar, na verdade, o plan ID, a gente vai passar um plan ID basicamente, o account ID a gente vai pegar do usuário logado.

**[02:00]** Então, bora lá, a gente vai passar aqui, EXPECTED PLAN ID, que vai ser, sei lá, 1,2,3 e por fim a gente vai ter o EXPECTED SUBSCRIPTION ID. Então, SUBSCRIPTION ID, que vai ser qualquer coisa, 1,2,3. Aqui a gente vai ter o CREATE SUBSCRIPTION, que recebe o INPUT e um PRESENTER, a gente sabe que o PRESENTER vai ser CREATE SUBSCRIPTION OUTPUT para CREATE, vou chamar só de SUBSCRIPTION RESPONSE, se bem que cada um retorna alguma coisa, CREATE SUBSCRIPTION RESPONSE.

**[02:53]** E vamos aplicar o CREATE SUBSCRIPTION TEST OUTPUT aqui, e esse cara a gente vai colocar ali embaixo. Então, RECORD CLASS, CREATE SUBSCRIPTION, ELEMENTS, CREATE SUBSCRIPTION.OUTPUT, ele tem basicamente o SUBSCRIPTION ID aqui, então, SUBSCRIPTION ID, isso aqui, vala. Cadê? Aqui, EXPECTED SUBSCRIPTION ID, aqui a gente vai passar o PLAN ID apenas, e SHOW DE BOLA.

**[03:50]** Então, basicamente, a gente tem aqui o CREATE SUBSCRIPTION RESPONSE, a gente está passando o PLAN ID, a gente vai fazer um POST para SUBSCRIPTIONS, logado com o ADMIN, que tem o JBLT AUTHORITY que a gente quer, beleza. E tem um detalhe que talvez será que dá pra customizar aqui, deixa eu ver, PONTO, POST PROCESS, AUTHORITY, não sei se tem um CONSTRUCTOR aqui, ou então, deixa eu ver se dá pra customizar.

**[04:37]** JWT, NEW, ACCEPT, BUILDER PONTO, aqui é interessante, porque daí a gente pode customizar SK, então, por exemplo, BUILDER PONTO CLAIM, isso, isso. Vou fazer um teste aqui, como ACCOUNT ID, e 1, 2, 3, beleza, vamos deixar assim. Aí a gente vai chamar aqui o CREATE SUBSCRIPTION TIMES 1, CREATE SUBSCRIPTION INPUT CAPTOR, vamos buscar esse cara, EXPECTED PLAN ID é igual ao PLAN ID aqui.

**[05:30]** E, basicamente, o que a gente tem aqui é, SUBSCRIPTION, EXPECTED SUBSCRIPTION, aqui também SUBSCRIPTION, e aqui também SUBSCRIPTION ID, e aqui na verdade é mais 30, então vamos usar isso aqui. Show de bola, CREATE SUBSCRIPTION RESPONSE, beleza, muito bom, então vamos lá, vamos fazer a implementação do nosso método. Então, REST, vou copiar o plano, vou colar. Então, SUBSCRIPTION REST API, aqui é a SUBSCRIPTIONS, SUBSCRIPTION RESEARCH POST CREATE A NEW SUBSCRIPTION 201 CREATE SUBSCRIPTION, beleza, CREATE SUBSCRIPTION.

**[06:31]** Ele retorna o CREATE SUBSCRIPTION RESPONSE e ele recebe o CREATE SUBSCRIPTION REQUEST. Bacana, então agora a gente vai criar essas models, então vou colocar aqui, REQUEST RESPONSE CREATE SUBSCRIPTION REQUEST, ela recebe um LONG PLAN ID que é arroba note NULL, só isso. E implementa CREATE SUBSCRIPTION INPUT, na verdade ela não pode ser assim porque a gente ainda precisa passar o USER ID do usuário logado e não vai vir da REQUEST IS, a gente tem que pegar de fato do usuário logado.

**[07:36]** Então, por enquanto, a gente pode fazer aquela mutreta da REQUEST, mas eu vou deixar por hora assim, não vou deixar ela implementando aquele input não. CREATE SUBSCRIPTION RESPONSE, e vai ter aqui basicamente uma STRING SUBSCRIPTION ID, mas ele tem um construtor CREATE SUBSCRIPTION RESPONSE que recebe CREATE SUBSCRIPTION OUTPUT e chama disso OUTPUT SUBSCRIPTION VALUE. E aqui a mesma coisa, então a gente tem a nossa validação, diz ponto e aqui implementa ASSESSION CONCERN HAS LENGTH SUBSCRIPTION BLANK ASSESSION NOT EMPTY.

**[08:49]** SUBSCRIPTION ID SHOULD NOT BE EMPTY. Beleza, então já temos o nosso RESPONSE aqui, vamos importar esses dois carinhas, já temos o básico da nossa API, então a gente pode agora vir aqui e criar um novo SUBSCRIPTION REST CONTROLLER que implementa o SUBSCRIPTION REST APP. E tem como dependência o CREATE SUBSCRIPTION aqui, e a gente coloca ele como FINAL e colocamos aqui.

**[09:38]** Esse cara aqui é a REQUEST, inclusive a gente pode injetar aqui o usuário logado através de duas formas diferentes. Um, com o método aqui e o framework injetar para a gente, então aqui a gente vai ter além do REQUEST a gente vai ter o PRINCIPAL JAVA SECURITY aqui. Então aqui a gente vai ter o PRINCIPAL que é o usuário logado. Beleza, e aí a gente vai chamar basicamente disso, .CREATE SUBSCRIPTION .EXECUTE, esse cara a gente não tem, então a gente até poderia criar aqui, CREATE SUBSCRIPTION INPUT implement CREATE SUBSCRIPTION .INPUT E é basicamente ter aqui o LONG PLAN ID e o STRING ACCOUNT ID, basicamente é isso que a gente precisa.

**[10:57]** Então a gente vai passar aqui NEW CREATE SUBSCRIPTION INPUT passando REC.PLANID e por enquanto vamos deixar uma string vazia e a gente vai devolver um CREATE SUBSCRIPTION RESPONSE .NEW E na verdade isso aqui é o OUTPUT, ou melhor RESP, que é um FINAL VAR, porque o retorno do controller mesmo é RESPONSE .CREATE URI .CREATE .SUBSCRIPTIONS .RESP.SUBSCRIPTIONID E o VALUE, opa, não é o VALUE é o BODY, é o RESP. Beleza.

**[11:49]** Vamos fazer o teste para ver o que está acontecendo aqui, vamos importar esse cara, vamos rodar com o modo DEBUG para ver a injeção correta aqui do principal que é o usuário logado e não vai terminar assim o nosso controller, porque agora tem uma perninha antes. Opa, alguma coisa falhou aqui, deixa eu ver. Ah, eu esqueci de modificar aqui, CREATE SUBSCRIPTION RESP.CONTROLLER, senão não vai. Então, opa, deixa eu ver aqui o que está faltando, ah, eu esqueci de mudar aqui, RESP.CONTROLLER, deixa eu até tirar o IMPORT, boa, boa.

**[12:54]** PLAN ID, SUBSCRIPTIONS, fazemos a verificação, bacana, a gente tem aqui o principal basicamente, que é o JWT Authentication Token, que é o que veio do token que a gente mocou com AUTHORITY aqui e no token a gente tem aquele ACCOUNT ID que a gente colocou como CUSTOM CLAIMS. Bacana, ele é um JWT Authentication Token, desse cara a gente tem o PRINCIPAL, as COORDINATIONS, que é a referência para o mesmo objeto basicamente, DETAILS, AUTHENTICATE, e aí agora a gente precisa pegar desse cara o USER ID para fazer a mágica inteira que a gente vai fazer agora na próxima aula.

**[13:46]** Bacana, então vou deixar rodar aqui, o nosso teste passou, porque de fato ele passou, a gente não fez a verificação aqui do ACCOUNT ID, mas a gente vai ter que ter na verdade. Então, EXPECTED ACCOUNT ID igual a alguma coisa, só que esse ACCOUNT ID alguma coisa não vai ter ainda, então vou deixar o teste quebrando mesmo para a gente fazer a implementação agora na próxima aula. Bacana? Até breve!

---

← [TDD e implementação do endpoint de modificar plan](../m12-rest-api-plan/f335-m12-a02-tdd-e-implementacao-do-endpoint-de-modificar-plan.md) · [Resolvendo accountid com base no usuário logado](../m13-rest-api-subscription/f335-m13-a02-resolvendo-accountid-com-base-no-usuario-logado.md) →
