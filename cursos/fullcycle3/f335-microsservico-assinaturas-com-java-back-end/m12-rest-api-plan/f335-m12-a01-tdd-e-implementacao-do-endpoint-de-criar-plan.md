---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Rest API plan"
aula: 1
titulo: "TDD e implementação do endpoint de criar plan"
duracao: "17:51"
status: transcrita
conteudo_id: 13231
video_id: "b5c857b9-78ac-435f-83c8-a0ce919e5a30"
temas: []
---

# TDD e implementação do endpoint de criar plan

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Rest API plan](f335-m12-rest-api-plan.md)

← [Declarando os usecases e gateways para teste manual](../m11-rest-api-account/f335-m11-a06-declarando-os-usecases-e-gateways-para-teste.md) · [TDD e implementação do endpoint de modificar plan](../m12-rest-api-plan/f335-m12-a02-tdd-e-implementacao-do-endpoint-de-modificar-plan.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, fizemos a REST API de ACCOUNT, que é bastante simples, na verdade a gente só fez o SIGN UP. Agora vamos fazer a REST API de PLAN, que também é bastante simples, diga-se de passagem. E vamos começar então, assim como a gente fez para o ACCOUNT REST API, a gente vai fazer para o PLAN. Vamos começar aqui com os testes, com o TDD. Então, vou criar aqui o PLAN REST API, eu copiei e colei mesmo. Vou deletar isso aqui, não vamos ter isso. Deixa eu ver o que mais posso deletar aqui. Por enquanto é só.

**[00:45]** Então, a gente vai ter o PLAN REST CONTROLLER, MOC MVC. A gente vai precisar MOCar o CREATE PLAN e também o CHANGE PLAN. Arroba MOC BIN aqui. Depois disso, ARGUMENT CAPTOR por enquanto. Por enquanto vamos deixar assim. Então, GIVEN VALID INPUT WHEN CREATE SUCCESSFULLY SHOULD RETURN PLAN ID.

**[01:33]** Então, PLAN ID. EXPECTED, deixa eu ver o CREATE PLAN.INPUT aqui, só para a gente lembrar tudo o que a gente precisa. Então, vou deixar de cantinho aqui. Beleza. Então, a gente precisa de EXPECTED NAME. Então, vai ser o PLUS. DESCRIPTION. O melhor plano. PRICE. Então, PRICE 20D. CURRENCY. Então, aqui vai ser BRL.

**[02:19]** E o ACTIVE. ACTIVE. TRUE. E isso aqui não tem. EXPECTED PLAN ID. PLAN ID que é basicamente NEW PLAN ID 123 aqui. Beleza. Então, CREATE PLAN. EXECUTE. Com o N aqui. E muito provavelmente a gente vai ter o PRESENTER aqui também. Então, eu vou fazer a mesma tática que eu fiz da última vez.

**[03:04]** Que é DONE ANSWER. E aí, aqui vamos chamar de CALL. E basicamente esse CALL é CALL.GET 01. E ele é do tipo PRESENTER que recebe um PLAN OUTPUT. CREATE PLAN.OUTPUT. E retorna um PLAN RESPONSE. Beleza. E na verdade não precisa ser necessariamente um PLAN RESPONSE. Pode ser um CREATE PLAN RESPONSE.

**[03:50]** E aí, a gente vai dar um RETURN P.APPLY. Do P.APPLY. Como que a gente colocou no outro? Na verdade o P vai receber o OUTPUT do COISA. Que na verdade a gente está MOCANDO. Então, não vai fazer muita diferença aqui. Então, a gente vai criar basicamente um OUTPUT aqui. Vamos criar aqui em baixo. Aqui, por exemplo.

**[04:37]** RECORD CREATE PLAN TEST OUTPUT. Que retém o PLAN ID. E implementa CREATE PLAN.OUTPUT. Ou seja, a gente vai dar um RETURN nesse carinha aqui. NEW CREATE PLAN OUTPUT. EXPECTED PLAN ID. Beleza. Então, é isso. Vamos passar aqui basicamente NAME, DESCRIPTION, PRICE, CURRENCY.

**[05:22]** E se está ACTIVE ou não. E aí isso aqui vai devalar. Então, EXPECTED NAME, EXPECTED DESCRIPTION, EXPECTED PRICE, EXPECTED CURRENCY, EXPECTED ACTIVE. Beleza. E aqui é basicamente PLANS. A gente vai criar um PLAN. Aceita isso. E a gente tem um cara a mais aqui. Que é a AUTENTIFICAÇÃO. Então. IF USER SECURITY MOCK Esse cara até funciona.

**[06:09]** Ele recebe um USERNAME. Mas na verdade não é esse que a gente quer. A gente quer o... Acho que está como API. TEST. Algum desses. Só que a gente vai... A gente nem precisa ter dessa maneira. A gente pode ter igual o que a gente estava fazendo antes. Então. Isso aqui basicamente. ADMIN. RETURN. Isso aqui. STATIC. Então. A gente vai ter aqui o... ADMIN. AD STATIC. Beleza. E aí ele vai ter aqui o ROLI.

**[06:59]** SUBSCRIPTION. ADMIN. Beleza. Está ótimo. É... Inclusive depois tem que ver a parte de SECURITY. Como é que ele está lá. Porque eu não lembro o que a gente colocou. EXPECTED. PLAN ID. VERIFY. CREATE PLAN. EXECUTE. Agora sim. PLAN. CREATE PLAN. INPUT. CAPTURER. CAPTURER não. É CAPTOR. E aqui N. Agora sim.

**[07:45]** Já precisa desse cara. PRIVATE ARGUMENT CAPTOR. DE CREATE PLAN. INPUT. E ele é do tipo CAPTOR. Beleza. Capturou. Aqui ACTUAL REQUEST. Ou INPUT. Aqui é melhor. No contexto pode ser REQUEST. NAME. DESCRIPTION. PRICE. CURRENCY. E o ACTIVE. EXPECTED. NAME. EXPECTED. DESCRIPTION. EXPECTED. PRICE.

**[08:31]** EXPECTED. ACTIVE. Show de bola. Já custou bastante fazer o teste aqui. Vamos fazer um testezinho de um testezinho aqui de validação. Deixa eu trazer isso aqui. Beleza. Trazer isso aqui. Isso aqui tudo. Isso aqui a gente nem precisa do MOC porque não vai nem chegar. Então isso aqui tudo não precisamos. A diferença é que a gente vai colocar aqui o nome vazio. Opa, na verdade é aqui que a gente vai mudar. EXPECTED NAME. Aqui vai ser PLANS.

**[09:19]** Aqui é WITH ADMIN. POST. E aqui é o CREATE PLAN. NNEXECUTED. PROPERTY. E a gente vai esperar aqui. NAME. Beleza. Então temos os nossos testes aqui. Agora a gente vai lá implementar esse cara. Vamos lá. REST. Vou copiar o account aqui. Vou só renomear pra PLAN. Nas models. A mesma coisa que a gente tem aqui. E o CREATE PLAN. CREATE PLAN REQUEST que implementa na verdade o CREATE PLAN INPUT.

**[10:05]** E aí o nosso CREATE PLAN nesse caso ele pode ser uma RECORD CLASS aqui. Então ele vai ter basicamente STRING NAME. STRING DESCRIPTION. DOUBLE AMOUNT. STRING CURRENCY. E BOOLEAN ACTIVE. É isso, não é? NAME. DESCRIPTION. PRICE. E aí NAME. NOT BLANK. NOT BLANK. E com o SIZE DE MAX 255. DESCRIPTION. NOT BLANK. E eu não lembro o que a gente colocou, vou deixar mil aqui.

**[10:53]** EMAIL não tem. Deixa eu ver os outros aqui. CURRENCY. E MAX 3. MIN 3. Na verdade, porque tem que ser esse aqui. NOT NULL. E o ACTIVE. Até pode ser NULL, depois a gente muda a trata ativa. E o resto aqui, VALA. Show de bola. O que ele está reclamando? CREATE PLAN REQUEST. NAME. Ah tá. Faltou mudar para RECORD aqui. Beleza. Então temos o nosso INPUT. E aí eu vou aqui, CREATE PLAN RESPONSE.

**[11:43]** Que na verdade implementa o OUTPUT. Ele não precisa necessariamente implementar o OUTPUT. Ele só vai ter aqui o chama PLAN. Vai ter uma STRING. PLAN ID. E aí eu vou identar aqui. E aí o que ele precisa ter mesmo é um CONSTRUTOR. CREATE PLAN RESPONSE. Que recebe esse OUTPUT. E chama o CONSTRUTOR dele com esse CAR aqui. Então é só isso. Show de bola. O que ele está reclamando aqui? CANNOT RESOLVE SLONG. Ah tá. É LONG. Beleza.

**[12:29]** Show de bola. E aquilo né. Ele pode implementar o ASSERTIONS CONSERVE para garantir que a gente não está devolvendo algum dado inválido. SNOT NULL. PLAN ID. Deixa eu colocar esse cara aqui. No CONSTRUTOR dele. CREATE PLAN RESPONSE. Vou colocar aqui. E aí aqui a gente só vai passar esse cara.

**[13:21]** Aí show de bola. Então ó. CREATE PLAN RESPONSE. PLAN ID. SHOULD NOT BE NULL. Beleza. Então temos esse cara. Temos esse cara. Agora vamos lá no nosso PLAN REST. Esse cara aqui é PLANS. PLAN. Aqui ele é... Ele não tem na verdade. É um POST para barra. CREATE A NEW PLAN. A gente recebe o CREATE PLAN REQUEST e devolve o CREATE PLAN RESPONSE. Simples assim. Vou até copiar o do do ACCOUNT CONTROLLER também.

**[14:09]** PLAN REST CONTROLLER que implementa o PLAN REST APP. Deixa eu colocar. Opa! Esqueci de mudar só o nome aqui. CREATE PLAN. Agora vamos fazer implementar corretamente esse cara. Ele vai ter o CREATE PLAN USECASE. E também tem o CHANGE PLAN. Na verdade o CHANGE PLAN a gente vai fazer na próxima aula. Então não vou nem esquentar por enquanto aqui. Beleza. Vou tirar esse MEDIATOR. Não vai usar de nada. Isso aqui a gente pode até reutilizar aqui. Beleza. Isso aqui ó. VALA. Não vamos precisar. E aí a gente vai chamar basicamente de .CREATEPLAN .EXECUTE REQUEST e passar CREATE PLAN RESPONSE .NEW FINAL E esse aqui na verdade é o BODY. Então FINAL VAR RESPONSE CREATED .CREATE .PLANS % Na verdade nem precisa. A gente pode colocar aqui o RESPONSE .PLAN E BODY RESPONSE Show de bola. Temos o nosso PLAN funcionando. Vamos trazer aqui o PLAN CONTROLLER Vamos trazer aqui o PLAN RESPONSE E é isso.

**[15:47]** Vamos rodar o nosso teste. Ah, talvez o SECURITY não funcione porque eu acho que eu não sei qual é a catálogo ADMIN Opa, faltou aqui um cara. Deixa eu ver no API TEST que a gente colocou ROLE SUBSCRIPTION ADMIN Então ROLE SUBSCRIPTION ADMIN E agora sim, vamos rodar todos os testes novamente E ver se dá bom Opa, ó. O EMPTY funcionou. Validou corretamente. Esse aqui deu algum pau. Vamos ver. 201 PLAN Opa, aqui deu pau.

**[16:33]** EQUAL TO VALUE LONG PLAN ID BODY WAS Ele está falando que, deixa eu ver. CREATE PLAN RESPONSE. Ele é um LONG JSON PATH WITH VALUE EQUAL TO Ele está reclamando que estava esperando um 12 L mas foi 12 Vou mudar na verdade deixa eu ver se faz alguma diferença ao invés de comparar assim, vou comparar assim Vamos ver Não Ele continuou reclamando Tá, então deixa eu voltar para a abordagem anterior e aí acho que dá para fazer o seguinte Então LONG.CLASS Vamos ver Aqui é meio dummy, né Show de bola Então, agora passou com sucesso A gente não precisava falar que ele era um tipo LONG aqui Bacana, então. É isso. Fizemos o nosso CREATE PLAN. Agora vamos fazer o nosso CHANGE PLAN

---

← [Declarando os usecases e gateways para teste manual](../m11-rest-api-account/f335-m11-a06-declarando-os-usecases-e-gateways-para-teste.md) · [TDD e implementação do endpoint de modificar plan](../m12-rest-api-plan/f335-m12-a02-tdd-e-implementacao-do-endpoint-de-modificar-plan.md) →
