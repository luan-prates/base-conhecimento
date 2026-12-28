---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Plan"
aula: 2
titulo: "Criando a entidade plan e seus value objects"
duracao: "18:56"
status: transcrita
conteudo_id: 12880
video_id: "7d38068c-7eba-4c8e-9a2c-4101ef16bd26"
temas: []
---

# Criando a entidade plan e seus value objects

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Plan](f335-m04-agregado-plan.md)

← [Testes da entidade plan](../m04-agregado-plan/f335-m04-a01-testes-da-entidade-plan.md) · [Modificando a entidade plan através de comandos](../m04-agregado-plan/f335-m04-a03-modificando-a-entidade-plan-atraves-de-comandos.md) →

## Transcrição

**[00:00]** Bom, então fizemos aqui os nossos testes, agora a gente vai de fato implementar o plan. Pra começar, eu vou copiar o account.id, vou colocar aqui no plan e vou criar já o plan.id. Então, plan.id should not be empty, beleza. Agora eu vou dar um alt insert aqui e criar uma javaclass chamada plan. Ela extende de agregate root, passando o plan.id e consequentemente tem um construtor aqui que ele é privado, recebe o nosso plan.id aqui. Beleza, quem que a gente vai ter de propriedade aqui então?

**[00:47]** private string name, private string description, boolean, actives e por fim o monetary amount chamado price. E esse monetary amount é um cara que a gente vai criar aqui também como uma javaclass record class, porque ele é um value object, então eu vou implementar o value object aqui e o value object, quem que ele tem? Ele tem na verdade um currency e um double amount, é isso aí, beleza.

**[01:49]** Então aqui a gente tem esse cara. Vamos aqui colocar nosso construtor, end vírgula, identar, final, final, final, final, final e aqui vai ser boolean, porque depois a gente vai ter o condicional lá no lado do set. Beleza, então vamos colocar aqui já os getters e setters, para todos eles, getter version, private set version, vou até colocar ele lá para baixo, name set name, então private final, e aí diz.assert not empty, name should not be empty, então já encalculamos aqui a validação, vou trazer aqui para baixo.

**[03:15]** Próximo, description, private, description final, diz.assert not empty, description, description should not be empty, colocamos aqui embaixo também, e se a gente quiser colocar a validação, por exemplo, assert length, a gente pode até criar né, assert length between, deixa eu lembrar qual que foi o nome aqui, é max length na verdade que a gente está se preocupando, max length, vamos supor que não pode passar de um plano, o nome de plano não faz sentido ser um nome muito grande, então vamos colocar que ele não pode passar de sem, should not have more than 10 characters, vamos criar esse cara aqui então, dentro de assert, assert no concerns, ele na verdade não é um, ele na verdade é um void, quer dizer, ele nem precisa ser necessariamente um void, ele poderia ser uma string, assert max length, string, val, length e a message, então if val, diferente de nulo, e val ponto

**[05:13]** length, maior que length, throw domain exception ponto with a message, se não, retorna a message, beleza, aí criamos a nossa validação extra aqui, que na verdade a gente nem tem teste pra isso, mas depois a gente vai ter que melhorar a robustez do seu cenário, e aqui pra description também, a gente pode colocar que a descrição não pode passar de 500, boa, beleza, description, name description, set active, vamos fazer, e deixa eu até colar junto do set, não, só tem o set active né, que sobrou, ah, o set price tá ali embaixo, beleza, então set active private, ele recebe um boolean, que daí a gente vai verificar, active diferente de nulo, active, dois pontos falsos, e aqui também o price, a gente verifica aqui, not nulo, price, e a mensagem de que price should not be nulo, beleza, encapsulamos aqui as nossas validações, agora a gente precisa chamar elas, então 10.7 version, 10.7 name,

**[07:02]** 10.7 description, 10.7 active, 10.7 price, a gente até pode deixar isso aqui mais numa linguagem mais falada né, a name, a description, an active, a price, beleza, e aí por fim, ah, esqueci né, esqueci do private, instant, created edge, updated edge, e o deleted edge, então, created edge, vamos colocar todos esses aqui, instant, created edge, updated, e o deleted, updated, deleted, só que a gente ainda não tem, então vamos colocar aqui, alt insert, getters and setters, deleted, encapsular junto aqui com o updated, que eu encapsulo junto aqui com o created, private, set, deleted, tá, o deleted, na verdade é

**[08:58]** fazer o seguinte ó, o deleted, ele também não, na verdade o deleted com certeza tem que poder ser nulo né, então tá, mas esses aqui não, beleza, despontuar as fortenotes, no, updated edge, updated edge, should not be no, vou até copiar e vou colocar aqui pro created, created, created edge, should not be no, e aqui o active, na verdade é o seguinte, eu vou colocar aqui, que o active, ele não pode ser nulo também, e a gente vai fazer essa verificação em outro lugar, assert not null, active, active, should not be null, por que? Porque se por algum motivo vier o active nulo aqui, o nosso querido deleted edge teria que estar preenchido, então é melhor a gente validar e garantir que isso tá manipulando os valores de maneira corretamente, consistente, então através de outras manipulações, através de hooks e manipulações, set created edge, despontu set updated edge, despontu set deleted edge, beleza, então já temos o nosso construtor, agora é basicamente criar

**[10:46]** o public static plan, new plan, e o seu irmão if, ou seja, a criação e a restauração desses caras, o if ele recebe todos os parâmetros e ele simplesmente retorna o plan, em name, em description, on active, boa, e aí aqui o plan ele vai retornar esse cara, e a gente vai colocar aqui o que a gente recebe, então não recebe version, name, description, active recebe, e isso aqui também não recebe, então o version vai ser 0, nome, descrição, on price, aqui a gente pode colocar, final var is active, igual, active diferente de nulo, aí é, active, dois pontos, falsos, então, cadê, is active, o now basicamente, então a gente vai precisar do final var now, igual, instant use, despontu now, pra passar aqui pro created at, e pro updated at, e aí o delete é, is active, nulo, dois pontos, now,

**[12:39]** ou seja, ele já pode criar inativo se passar uma on active nulo ou on active falso, bacana, show de bola, então, a tá, aqui a gente pode criar um construtor pra facilitar, que recebe uma string, currency, e devolve um double amount, e aí chama basicamente currency.get instance e amount aqui, e também, né, criar as validações dele, aonde diz, .assert not be null, currency, should not be null, e a mesma coisa pro amount, né, amount should not be null, e aqui deixa eu só ver se ele tem alguma tratativa, null pointer se é nulo e diga o argument exception se não é suportado, então, aqui, na verdade, a gente não pode colocar a validação antes, então, a gente pode, na verdade, colocar a validação aqui, .assert not empty, currency should not be empty, ah, aqui a gente ainda nem tem acesso

**[14:39]** a instance, nesse caso, a gente deve, então, a gente pode adicionar um método estático ou simplesmente let it burn, nesse caso, vamos deixar aqui o let it burn, tá bom, beleza, vamos voltar lá pro nosso teste, agora a gente vai rodar todos os nossos testes aqui, e fazer o cenário adicional, que é o do cadastrando como nulo o boolean e volta no deleted yet false, deleted yet e active false, que que é isso aqui, give a new price, ah, tá, o description, description, null, deleted yet, active should not be null, expected, active should not, ah, tá, esse teste passou a ser inválido, ou seja, ele passou a receber aqui uma validação, active should not be null, tá certo, active should not be null, active should not be null, opa, expected, active, given null active when calls with, ué, ah, no null do deleted yet,

**[16:30]** tá bom, no null deleted yet, então esse cara tem que ser true, né, pra ser mais sermântico, given null active when calls with should return false, peraí, esse é aqui, e esse tava ok, tá, tá certo, vou mover isso lá pra cima, beleza, vou mudar todos os testes, só um, active should not be null, cadê, expected active, e esse aqui, expected to be true, null active, given null active, beleza, agora sim, show de bola, e vamos fazer só o outro teste que faltou aqui, given null active when calls new plan should instantiate, então isso aqui vai ser nulo, e esse cara aqui vai ser boolean, vai ter nulo aqui, e aí a gente vai esperar que seja not null o deleted yet,

**[18:20]** e esse aqui vai ser de falso, é, na verdade foi o seguinte, expected, falso, só que aí aqui, nulo, beleza, agora sim pessoal, então todos os nossos testes passaram, a gente tem certeza que a nossa cobertura aqui em cima do plan tá super válida, super arrojada, então, estamos felizes.

---

← [Testes da entidade plan](../m04-agregado-plan/f335-m04-a01-testes-da-entidade-plan.md) · [Modificando a entidade plan através de comandos](../m04-agregado-plan/f335-m04-a03-modificando-a-entidade-plan-atraves-de-comandos.md) →
