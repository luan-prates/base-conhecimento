---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Subscription"
aula: 3
titulo: "Implementando o padrão state para subscriptionstatus"
duracao: "21:52"
status: transcrita
conteudo_id: 12886
video_id: "5954f188-d4af-49c4-8896-f13e3d4112c8"
temas: []
---

# Implementando o padrão state para subscriptionstatus

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Subscription](f335-m05-agregado-subscription.md)

← [Criando a entidade subscription e seus value objects](../m05-agregado-subscription/f335-m05-a02-criando-a-entidade-subscription-e-seus-value.md) · [Testes de transição do subscriptionstatus](../m05-agregado-subscription/f335-m05-a04-testes-de-transicao-do-subscriptionstatus.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente vai implementar o padrão state. Ou seja, a máquina de estados para a transição de status do nosso subscription. E eu desenhei aqui no Mermaid Live o exemplo de estados da nossa subscription para que a gente tenha claro na hora de implementar. Então basicamente vem o use case, o create subscription, ele vai criar uma nova subscrição e ela vai começar no status trial. Depois disso, a gente vai ter basicamente alguns comandos, como por exemplo, charge subscription, lá na hora que estiver perto do due date, a gente vai tentar cobrar, e aí se cobrar com sucesso ele vai para active, se cobrar com falha ele vai para incomplete, onde tem o processo de retentativa de cobrança.

**[00:58]** E no trial também é possível do cara dar um comando de cancelar a subscrição, cancelar a sua assinatura. E aí ele vai para o comando de cancel, e na verdade o retry ele não vai para o trial propriamente dito, aqui foi só para ilustrar, mas ele vai ficar em incomplete até retentar e conseguir cobrar ou então cancelar. Então bora lá, o que a gente já fez e o que a gente vai fazer? A gente já criou a interface sealed, subscription status, ou seja, a gente não quer uma interface aberta, então a gente pode implementar a torta e a direita, qualquer status, não, vão ser status controlados, fixos.

**[01:44]** E fizemos a primeira implementação, fizemos em parte na primeira implementação, que é o trialing, ok? Então a gente tem que terminar e implementar os outros status. Mas para isso, o que a gente vai precisar fazer aqui? A gente vai precisar implementar dentro da subscription o execute, e passando um comando que é new change status para o nosso status, subscription status, ou melhor, ele vai receber o status mesmo, então ele vai passar para new incomplete subscription status, e passando a própria subscrição.

**[02:40]** Ou seja, no padrão, a máquina de status manipula a transição do status do objeto e também valida, então, por exemplo, se eu não pudesse ir do trialing para o incomplete, eu lançaríamos uma exception aqui que é o que a gente vai fazer em alguns cenários. Mas como pode, a gente vai trigar essa mudança de status. Então, beleza, o que a gente pode começar fazendo aqui? Vamos começar, na verdade, ao invés de sair já fazendo assim, vamos criar todas as implementações, todas as possíveis implementações de status aqui, só para ter a classe, incomplete subscription status, implement subscription status, e ele é um record class que tem aqui a subscription.

**[03:32]** Aqui vai começar a ter bastante permit, então eu vou quebrar uma linha aqui para colocar os demais. Então, incomplete subscription status, e ele precisa implementar aqui os métodos. E aqui é basicamente o incomplete. Vou copiar, vou colar, que a gente vai ter agora o cancel, é o comando de cancelar, apontando para cancel it. Tem que permitir aqui, e na verdade não é cancel, é cancel it. E por fim a gente vai ter o active, que é basicamente active aqui, e a gente tem que falar que ele permite o active aqui.

**[04:38]** Beleza, então temos aqui as nossas possíveis implementações. Beleza, então a gente vai colocar aqui case active, active subscription, a gente vai ter active com mais cancel it, então new cancel it subscription, a gente vai ter o trailing, e antes do trailing tem o incomplete, que é o new incomplete subscription aqui. Bacana, esse value aqui, ele poderia ser um método default aqui dentro com um switch.

**[05:35]** Poderia ser também, diminuir um pouco do boilerplate dos feeds, então por exemplo, como seria ele com um switch aqui. Vamos fazer juntos. Basicamente, default, return, switch this, e aí case active, retorna a string, deixa eu verificar, case active, retorna a string, e aí tem as outras. Incomplete, cancel it trailing.

**[06:26]** E aí cada um deles vai retornar esse status aqui, que até poderia ser private, ele não vai deixar, mas que poderia ser não acessado externamente, e a gente tem aqui o active, o cancel it, o incomplete, e o trailing. E aí cada um dos feeds já não precisa mais sobrescrever essa propriedade. Acho que ficou bom, acho que fica bom assim também. E aí toda vez que adicionam um novo cara, é só aqui que a gente acaba mexendo, adicionam aqui, adicionam aqui, e permitem aqui.

**[07:14]** E aí só cria a implementação nova. É, assim também tá bom, tá bacana. E aí deixa só os métodos desses novos status que forem precisar aqui implementar. Show de bola, então já fizemos aqui todas as implementações, agora vamos lá pra subscription, só pra fazer o padrão de aceitar o execute. Então aqui a gente tava no trailing, então execute é o padrão que a gente já conhece, basicamente a gente vai ter que implementar os comandos aqui, então vou adicionar uma interface nova, subscription-command, ele também é sealed, subscription-command, e aí a gente vai adicionar o primeiro aqui que é change-status, e vai receber um subscription-status aqui.

**[08:10]** E aí por fim, aqui dentro do subscription, a gente vai ter o método execute, então vamos lá fazer o método execute, public void execute final-subscription-command if commands.="null", ou commands.="0", simplesmente retorna.

**[09:04]** se não for, subscription-command, ou melhor, var cmd2.cmd, apply cmd, dentro de um switch, então switch case change-status c, apply c. E aí a gente vai ter aqui o nosso private void apply final-change-status cmd, e vamos chamar o disco.set-status cmd.status.

**[09:59]** E assim a gente consegue fazer uma alteração dentro da nossa querida subscription, sem expor seus membros direto. E novamente, aquilo que eu falei, por isso aqui ser uma linha, não precisava necessariamente ser um método apply, poderia estar aqui. E aí a gente vai encapsular também já o disco.set-private-add-instance-utils.null e set-version, que é basicamente version mais um, é, na verdade o version a gente não muda aqui, a gente só muda o private-add-add, o version muda na hora de persistir.

**[10:55]** Beleza, então, fizemos isso, bacana, deixa eu ver lá o, cadê, vamos lá no trailing, agora ele já não tá quebrando, então, show de bola. Incomplete vai pra incomplete, active vai pra active, cancel vai pra cancel. Então, active-subscription-status e canceled-subscription-status. Show de bola. E vamos para os demais, ó, active. O active, ele não pode ir pra trading, certo? Então, a gente vai basicamente, show-domain-exception.with basicamente, é, subscription, na verdade, subscription-with-status-active can't transit to trialing.

**[12:08]** Mas o active pode ir sim pro incomplete, esse cara aqui é basicamente do nothing, e o cancel, ele pode sim ir pro canceled também, a partir do active. Beleza. Ah, e esses do nothing aqui também tem uma forma de não precisar tê-los, que é basicamente criar uma implementação, sei lá, template-subscription-status, que pra todos é basicamente do nothing, e aí todos estendem de subscription-status, e só sobrescrevem o método que interessa.

**[12:57]** Então, eu vou mostrar aqui pra vocês como fazer. Basicamente, poderíamos ter aqui o, sei lá, ou empty, ou template, como que o Spring normalmente dá o nome pra esse tipo de coisa? Normalmente o Spring tem bastante dessas coisas aqui, por exemplo, na camada de segurança, security-filter-chain, default-filter-chain, vamos vasculhar aqui, essa é uma forma bem bacana de aprender também sobre como outros programadores implementam esse tipo de coisa. Vamos ver o AND, se ele tem algum... não tem N... bitter-token-request-to-measure...

**[13:49]** ele não estende de nada... filter, filter eu sei que tem, ó. Abstract? É, na verdade um nome comum é Abstract. O Abstract normalmente contém também esses caras. Então, vamos chamar de Abstract. Por exemplo, aqui eu inseri uma nova classe, Abstract-subscription-status. O único problema só disso também, na verdade, é o seguinte, ele... como a gente vai fazer ele implementar o Subscription-status, e o Subscription-status ele é basicamente...

**[14:53]** como é que chama? Sealed? A gente precisa tornar todo aquele cara também Sealed. Vou colocar aqui, Abstract-subscription-status, ele vai ser Sealed, e aí ele permite os outros. Acho que a gente até pode fazer assim, pra facilitar. Permite Abstract, que permite esses. Deixa eu ver se... E aí ele, o RecordClass não pode estender.

**[15:43]** Então precisaria mudar para Class-Extends-Abstract. Beleza. E aí a gente só implementa aquilo que realmente é interessante pra gente. Então, por exemplo, o Active não é interessante pra gente. E aí isso aqui, precisa ter um construtor, Tem que ter algumas modificações, que como a gente tá usando Sealed Classes, eu não vejo que vai fazer tanta diferença a gente ter esse Abstract aqui. Beleza. Eu vou até deixar, na verdade, vou até deixar pro Active, tá bom? Então vamos fazer o seguinte, converte o RecordClass, ele recebe aqui como parâmetro uma Subscription, a gente avalia esse cara, ele Extends de Abstract, vou tirar o Active aqui, ele tá fazendo o equals e o hashCode, blá blá blá, beleza.

**[16:49]** Eu vou tirar os outros aqui, não vou fazer pros outros, vou deixar só de exemplo esse. E aqui eu vou trazer os outros. Então, eu vou trazer o Incomplete, o Trailing e o Concealed. Beleza. E aqui o Dis, eu também preciso trazer o Sealed Abstract, ele pode ser Sealed Abstract, ele até pode ser Sealed Abstract, beleza. E aqui o Status, show de bola, então ele parou de quebrar, porque ele sabe que obrigatoriamente tem que ser uma dessas implementações, porque o Abstract em si, ele é Abstract, então ele não pode ser instanciado.

**[17:43]** E é isso, acabei enrolando um pouco aqui pra ensinar vocês a criar o Abstract, mas beleza, estamos caminhando. Então, o que falta fazer? Falta só passar os demais. Aqui no AtiveSubscriptionStatus, a gente mudou ele pra utilizar o Abstract, então ele, em prol de, não precisa ter esse getter, em prol de, basicamente, de diminuir um método desnecessário, a gente acabou incluindo mais métodos desnecessários. E isso aqui, na verdade, a gente não precisa comparar o Subscription, a gente está querendo só comparar o Status, se eles são os mesmos Status, então é basicamente comparação de classes.

**[18:39]** Return false, por padrão. A gente pode retornar isso aqui, não, return isso aqui. Beleza. Show de bola. É, na verdade, ao invés de comparar isso, a gente pode comparar só o Value. Value e Value, e não precisa ser... Bom, como a gente tem implementação por classe, não vai fazer diferença realmente, porque vão ser classes diferentes, a não ser que a gente colocasse isso aqui lá pra cima, então é só comparar isso aqui e já está bom.

**[19:34]** Beleza. E aqui a mesma coisa, HashCode, aqui não tem problema, HashCode ser Subscription não vai fazer diferença. Ok, então, é isso, implementamos esse cara. Beleza. Esses caras aqui também, na verdade, equals, papapá, também não precisava ter aqui, mas enfim. O que mais que a gente pode fazer aqui então? Vamos fazer os demais, já fizemos o Active, agora a gente vai pro Concealed. O Concealed, ele não pode ir pra Trailer, ele não pode ir pra Incomplete, nem pra Active, nem pra Cancel. Pra Cancel é basicamente um do nothing.

**[20:19]** Então vamos fazer essas validações. Deixa eu abrir o Active e pegar esse cara aqui, pra utilizar aqui. Então, throw Subscription with Status. Concealed can't transit to Trailer. Beleza. Colocar aqui, colocar aqui, e o Cancel é basicamente do nothing. Então Subscription with Status Canceled can go to Active and can't go to Incomplete. E pro Incomplete, ele não pode ir pra Trailer, ele tá ok, não faz nada no Incomplete, pra Active ele pode, e Cancelar ele também pode. Então deixa eu trazer as mudanças de Status pra cá.

**[21:04]** Então, Active aqui, Change Status, Active, Change Status, Concealed. E a gente pode ativar o Import aqui, ficou bem chuto. Aqui Bacana, Bacana, Bacana e Bacana aqui também. Show de bola. É... Bacana, bacana. Agora, a gente basicamente fizemos aqui a implementação do nosso Stage. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade subscription e seus value objects](../m05-agregado-subscription/f335-m05-a02-criando-a-entidade-subscription-e-seus-value.md) · [Testes de transição do subscriptionstatus](../m05-agregado-subscription/f335-m05-a04-testes-de-transicao-do-subscriptionstatus.md) →
