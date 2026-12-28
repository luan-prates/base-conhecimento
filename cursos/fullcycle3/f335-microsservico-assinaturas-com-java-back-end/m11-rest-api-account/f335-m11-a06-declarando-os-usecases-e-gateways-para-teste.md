---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Rest API account"
aula: 6
titulo: "Declarando os usecases e gateways para teste manual"
duracao: "22:35"
status: transcrita
conteudo_id: 13230
video_id: "7631f53e-0b6e-48a8-b047-3d5c40c813c5"
temas: []
---

# Declarando os usecases e gateways para teste manual

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Rest API account](f335-m11-rest-api-account.md)

← [Testes do signup mediator](../m11-rest-api-account/f335-m11-a05-testes-do-signup-mediator.md) · [TDD e implementação do endpoint de criar plan](../m12-rest-api-plan/f335-m12-a01-tdd-e-implementacao-do-endpoint-de-criar-plan.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, vamos fechar aqui esse módulo, que a gente já terminou os casos de uso e fizemos o primeiro controller. Configuramos os casos de uso, mesmo pra gente poder testar, subir a aplicação. Então, eu vou criar os casos de uso de account, primeiro. Nossa, eu criei um pacote aqui, na verdade nem precisava. Package Use Case Account Use Case Configuration Proxy Enabled Paused Private Final Account Repository Account Account Gateway, na verdade.

**[01:05]** Esse cara a gente vai usar em vários lugares. Na verdade, nem vou declarar um Account Gateway aqui, vai fazer diferente se eu não fiz assim ainda. Vou direto declarar aqui. Create Account Return New Default Create Account Ele recebe Account Gateway Então aqui, Account Gateway Beleza Aí a gente tem o Create IDP User Default Create IDP User Ele recebe um Identity Provider Gateway Identity Provider Gateway Aí a gente tem o Add to Group E o Remove from Group Remove from Group Bean O Add to Group, basicamente, New Default Add to Group, ele tem bastante dependência, né?

**[02:27]** Aqui eu vou pegar isso aqui Trazer pra cá E passar pra cá Aqui eu vou colocar o finalzinho, só pra manter o padrão Aqui, a mesma coisa Return New Default Remove from Group Account Identity Subscription Bacana, declaramos todos os Beans aqui do nosso Account A gente pode seguir, vamos seguir Plan Use Case Config Vamos precisar basicamente de Configuration Proxy False A gente tem o Create Plan Return New Default Create Plan Plan Gateway Bean E o Change Plan Change Plan Recebe o Plan Gateway Plan Gateway Return New Default Change Plan Beleza, então, planos configurados também Por fim, Subscription Use Case Config Configuration Proxy False A gente tem o Create Subscription Return New Default Create Subscription

**[04:09]** Vou copiar esses caras Vou trazer pra cá Account Gateway Plan Subscription Ele é um Bean A gente tem também o Cancel Subscription Return New Default Cancel Subscription E ele tem essas dependências aqui Que eu vou trazer pra cá E vou passar aqui Beleza Bean Account Plan Subscription Default Cancel Ah, o Cancel só tem o Subscription Coloquei errado Beleza E por fim O Qual que é? Charge né?

**[05:11]** Charge Subscription Default Charge Subscription Beleza, tem bastante coisa Então, vou colocar aqui Opa Colocar aqui Arroba Bean Return Account Coloque Payment Plan Subscriber Bastante coisinha E claro né Esse Clock a gente precisa criar Ele ainda não existe aqui Então já vou aproveitar aqui Clock, Clock, Return Clock.SystemUTC Agora sim Todo mundo que precisar consegue injetar E é isso né Use Cases configurados com sucesso Só que se a gente tentar subir nessa aplicação A gente ainda não vai conseguir, claro Primeiro, porque eu não estou com Não sei se tem alguma dependência Acho que isso precisa Mas ainda não vou ter a grande maioria Dos Gateways implementados Na verdade a gente não implementou nenhum Gateway Account Gateway Deu 6 minutos de aula A gente pode fazer rapidinho aqui Um Account implementação dos Gateways também Então, eu vou fazer o seguinte Eu vou criar um pacote aqui Novo chamado Gateway Dentro dele Eu vou criar um novo pacote chamado Repository Ou seja, o Repository Implementa um Gateway E aí eu vou trazer aqui O Account

**[06:51]** Repository Então Account In Memory Repository Implement Account Gateway Então Vai ter basicamente um Private Map String Account DB Igual a New Concurrent Rash Map New Account É de útils.unique É Account Of id Basicamente Optional of nullable Dis.db.get AnId.value E Retorna o AnAccount Mais Dis.db.put AnAccount.id.value Para o AnAccount E aí a gente já tem o Primeiro Componente aqui A gente pode Já precisar do Nossa, são tantos na verdade Account Eu vou criar os outros bem dummy mesmo Quer dizer, com a exceção do Plan Não precisa ser bem dummy Plan Gateway Vou até tirar esses caras daqui E o dele é long Na verdade né

**[08:31]** Então, o Plan tem Bastante E até pode ter Que é a Private Final Atomic Integer Id Igual a Atomic Private Static Final Ou seja New PlanId É basicamente Id. Get AnIncrement Opa, o que ele está reclamando aqui PlanId não é PlanId é um long Atomic long Beleza PlanId Off Inulable Dis.db.get PlanId.value All plans Dis.db.value StringToList Dis.db.contents PlanId.value Retorno O Plan aqui Dis.db.put

**[10:11]** Plan.id.value Plan Beleza E por fim o de Subscription Subscription InMemoryRepository A diferença Aqui é Subscription Pra tudo Subscription aqui Subscription Aqui Latest Subscription Basicamente Inulable Dis.db.get Subscription.value Aqui a gente precisaria De um mapeamento Reverso pra DB Ou seja CountIndex OffInulable.get ACC.value Aqui o ideal seria Ser Um list Na verdade é um set Aqui a gente pode

**[11:53]** Na verdade Get Or Default Set.off .first Beleza Aqui vai pegar Esse cara O Save Dis.db.put id.subscription .value E aqui a mesma coisa Account AccountIndex Next E isso aqui vale Conseguimos O que o AccountIndex Ah, tá Na verdade é GetOrDefault NewHashSet Var Bag É mochila Bag.put .add Subscription Dis.account Index.put Subscription.value Account.value Bag Update AccountIndex Criando um banco de dados

**[13:35]** Legal Beleza, vou até mover esse cara pra baixo Show de bola E que mais A gente precisa do IdentityProviderGateway Só que o IdentityProvider Eu vou inserir um pacote aqui Ele não fica dentro de repositório Ele fica dentro de client Então é KeyCloak Identity KeyCloak IdpClient Idp Identity Vamos chamar de IdpClient Ou então KeyCloak IdentityProviderGateway Identity ProviderClient É, vai ficar meio grande, mas tá bom IdentityProviderGateway Vou deixar ele Sem implementar ainda, tá Só vou fazer aqui, ó Id Utils.unique Só pra não quebrar E que mais que a gente precisa Tem mais algum? Agora não tô me lembrando Talvez seja só isso Vou tentar rodar pra ver se vai subir a aplicação Fizemos bastante coisa, hein Ah, tem o PaymentGate ainda Então é mais um aqui, na verdade PaymentClient PaymentProvider Pode ser PaymentProvider Pode ser algum Provider mesmo, como por exemplo

**[15:17]** Sei lá Quem que a gente tem ali É Yugo Pagarme PagarmeClient Implementa PaymentGateway E aí processPayment Aqui Componente Beleza Mas agora foi tudo Novamente, nem vamos implementar esses caras Agora foi tudo Agora eu só não consigo se conectar Ao QCoke, eu acho É, perfeito Porque o QCoke realmente não tá de pé Mas Se a gente subir o QCoke aqui Rapidinho, só pra gente ver funcionando A gente vai ter os Clients em memória A gente vai até conseguir chamar o CreateUser Manualmente Então via API Na verdade, vou parar esse caso e vou só subir o QCoke Vou subir o QCoke E o Postman, já deixa eu preparar o Postman Enquanto o QCoke sobe Pra gente ver funcionando bonitinho Então No caso de Flix Vou até criar uma pastinha aqui CREATE ADD FOLDER Que vai se chamar Assinatura E aí vou ADD FOLDER Dentro dela ACCOUNT E aí, agora sim ADD REQUEST CREATE

**[16:57]** Ou melhor SIGN OUT E é um POST Para localhost 8000 API ACCOUNT Barra signup E aí eu vou entregar aqui Basicamente First name John Estranho com Jason Pra facilitar aqui né Last name E-mail Password Document type Document Number Document type CPS Document number Number Password E-mail John Arroba E é John Doe Vamos lá, o QCoke está de pé Vamos subir a nossa aplicação E cacetada, o que está faltando Unauthorized Invalid client All client credentials Tá bom É porque eu acho que de fato Eu não sei se Eu estou com as credenciais

**[18:37]** Certas aqui no sandbox Deixa eu ver Client secret, client id Edit Configurations Environment, ah não tenho Edit Configurations Environment variable Client secret E o client id Edit Configurations Client id Apply, ok Na verdade eu precisaria no QCoke QCoke internal Administration console Admin FC3 Clients A gente nem tem um client aqui ainda Mas tudo bem, vou pegar o do client admin No catálogo, credentials Client secret Vou colocar aqui Dentro do Environment Client secret E o client id É isso aqui Vamos ver agora se vai Ai gente Como é difícil subir a aplicação Invalid client id

**[20:17]** Invalid client Invalid client credentials Client credentials Deixa eu ver aqui Opa Client credentials Authentication Client secret A gente colocou Aqui o map Client secret Client id Opa o client id ta errado Edit configuration Tinha que ser isso aqui Ué gente Não ta copiando Vamos ver Map Vamos ver se vai Agora subiu Opa Account REST API Se a gente for Lá pro nosso signup Mediator Vamos ver o que acontece Tum Enviamos e About blank

**[21:57]** Bad request Failed to read request Ah ta Um carinha ali né Um presentinho É Enfim Ele vai pro idp Vai retornar alguma coisa Depois vai pro create account E retorna uma resposta aqui Com o identificador Ou seja É Tudo funcionou com sucesso Ó Tamo saindo do outro lado Espero que tenham gostado Vejo vocês na próxima aula

---

← [Testes do signup mediator](../m11-rest-api-account/f335-m11-a05-testes-do-signup-mediator.md) · [TDD e implementação do endpoint de criar plan](../m12-rest-api-plan/f335-m12-a01-tdd-e-implementacao-do-endpoint-de-criar-plan.md) →
