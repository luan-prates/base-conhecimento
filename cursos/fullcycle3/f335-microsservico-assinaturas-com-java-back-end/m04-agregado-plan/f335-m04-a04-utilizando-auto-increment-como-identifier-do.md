---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Plan"
aula: 4
titulo: "Utilizando auto increment como identifier do agregado"
duracao: "11:00"
status: transcrita
conteudo_id: 12882
video_id: "79167b9f-32f6-4a5b-9e45-c6b9dca26a5b"
temas: []
---

# Utilizando auto increment como identifier do agregado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Plan](f335-m04-agregado-plan.md)

← [Modificando a entidade plan através de comandos](../m04-agregado-plan/f335-m04-a03-modificando-a-entidade-plan-atraves-de-comandos.md) · [Criando os gateways de account e plan](../m04-agregado-plan/f335-m04-a05-criando-os-gateways-de-account-e-plan.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, fizemos recentemente o nosso agregado de plan, os testes, os comandos. Mas, tem uma dúvida que é muito frequente no FAQ, lá na ajuda. E eu decidi fazer uma pequena adaptação aqui pra mostrar pra vocês como utilizar do auto-incremento do MySQL dentro do nosso Domain Driven Design aqui. Beleza? Então, vamos lá. O que a gente vai fazer? Eu vou converter o plan, que ele é uma entidade que não faz muita diferença ser um ID incremental ou ser um UID, no caso, não vai fazer muita diferença aqui pra gente.

**[00:52]** E não vai ser uma informação externa, que não tem problema ser um identificador com auto-incremento, etc. Vai ser um identificador que vai ser espalhado por muitas subscriptions. Enfim, faz um certo sentido a gente utilizar esse cara como um UID. E eu vou mostrar pra vocês como a gente consegue fazer isso. Já que é uma dúvida que muitos não conseguem chegar do outro lado. Vou expressar a minha opinião novamente. Tudo que é aqui de DDD, implementação, etc., não tem um certo ou errado. Quer dizer, até tem leituras erradas, mas não um mais certo do que o outro. Tem que entender bem como é a dinâmica da empresa aí. Mas, vamos lá. Deixa eu até aproveitar pra arrumar um pouquinho a câmera aqui pra vocês.

**[01:38]** Boa. Então, vamos lá. O que eu vou fazer aqui? Eu vou lá no plan e vou lá no identifier e vou mudar o identifier pra ser genérico. Então, ele agora é uma interface tipada genericamente aqui. A gente tem que falar qual é o tipo do identifier. Aqui, o plan vai ser long agora. Na verdade, pro plan, a gente não tem tantos plans assim. Poderia até ser um integer, se eu de fato quisesse ser 100% coeso. Mas, enfim. Vamos colocar ele como um long, que é o que estamos mais acostumados para o identificador. E o que eu recomendo fazer? Já que ele é um long, e já que ele vai ser nulo no momento da criação de um plano, porque a gente não tem o identificador.

**[02:32]** Então, como é que eu vou fazer? O que eu recomendo fazer? Ao invés de ter um record class, cujo construtor sempre é público, eu recomendo converter para uma classe. E aí, eu usei aqui da própria IDE para converter para uma classe pra mim. Então, aqui. O que eu vou fazer? Eu vou converter o construtor dele para privado. Só vai poder acessar quem está aqui dentro. Aqui, eu vou tirar a verificação de nulo. Vou deixar até comentado por enquanto. E aí, a gente vai criar dois métodos estáticos, que são factory methods, para justamente a gente ter como instanciar esse cara, mas encapsulado, já que o construtor é privado.

**[03:18]** Então, o primeiro vai ser public static planid int return new planid E aí, a gente vai ter basicamente um construtor vazio aqui, só pra não ficar feio. Então, ele vai inicializar como nulo. E o segundo construtor aqui, fazendo a verificação, que é if value igual a nulo, a gente vai lançar um pro domain exception.if e planid should not be nulo.

**[04:20]** Do contrário, a gente vai setar esse cara. Aqui, no empty, a gente vai chamar o construtor vazio. No de baixo, que vai receber justamente o long, ou até esse cara, a gente pode deixar público, não teria problema. Esse carinha aqui, esse construtor vazio, tem que deixar fechado. E aqui, a gente vai chamar esse construtor empty. E aqui, a gente vai chamar o construtor passando um identifier. Se, semanticamente, isso não te agradar, você pode deixar esse cara privado e expor um método. Mas, não vejo problema em deixar esse cara assim e usar o empty só na criação, beleza?

**[05:11]** O que a gente vai fazer agora? Vamos pegar todo mundo que implementa o identifier. Acount ID, a gente vai colocar aqui. O tipo dele é string. E, por fim, o User ID, o tipo dele é string. Até poderíamos criar e implementar subclasses de identifier, como string identifier, long identifier. Enfim, não vai fazer muita diferença aqui pra gente, já que a gente não tem tantas subclasses assim. E a gente vai precisar, obviamente, mudar nos testes aqui. Então, os testes agora mudaram. Vamos selecionar todos os que a gente tinha aqui. Vou até usar o Alt J. E a gente vai mudar para, sei lá, 1, 2, 3, L.

**[05:56]** E os outros aqui, a mesma coisa. Então, vou selecionar 1, 2, 3, L. E tem uma parada que é o seguinte. Na verdade, agora eu vou até criar um teste. Vou até criar um teste pro plan ID, que até então não tinha. Pra gente justamente fazer algumas verificações. Então, deixa eu ver. A gente até tem alguns. Deixa eu pegar o do email aqui. Given valid email, given empty email. Vou até copiar esse cara aqui. Então, given value when instantiated should return VO. Então, expected ID.

**[06:42]** Vamos colocar aqui 1, 2, 3, L. New plan ID. Passando esse cara. Actual ID. ActualID.value expected esse cara. Beleza. Given empty when instantiated should return. Ok. Então, a diferença é que agora a gente não vai ter. Na verdade, o expected ID vai ser nulo. Esse aqui não tem. Vou copiar isso aqui e colocar aqui. Plan ID.

**[07:28]** Na verdade, a gente não vai chamar esse cara. A gente vai chamar empty. Beleza. Should return OK. Deixa eu até pegar aquele mesmo teste. Um teste de cenário de erro. Deixa eu fazer um teste de cenário de erro. Given new ID when instantiated when calls empty. Aqui é a instanciação chamando o construtor. Então, given empty expected ID desse tipo. Quando chamar o plan ID com expected ID vai retornar plan ID.

**[08:14]** Não deveria ser nulo. Beleza. Então, se a gente rodar esses testes aqui. Os nossos testes passaram com sucesso. Então, tá certo. Só que tem um pequeno detalhe, tem um bug que é aqui. Vamos fazer essa verificação aqui. Given empty when calls equals should return true. Ou seja, var expected compare selected result.

**[09:00]** Não tem aqui. Vou deixar sem o given mesmo. Seguinte, a gente vai instanciar um e instanciar dois. Actual true, actual one. Acerte true. Actual one equals actual two. E aí esse cara, se o object for igual a igual a disso retorna true. Se o object for nulo vai retornar false. Ou então vai comparar a classe. O problema é o object não é nulo.

**[09:46]** Ele vai verificar a classe ser diferente. Aqui, equals. Valid, valid. Deixa eu ver se ele... É, vamos fazer o teste. Eu acho que pode dar certo. Ele vai comparar nulo com nulo. Beleza. Comparou nulo com nulo, então tá certo na verdade. Empty com empty vai ser igual a true. Poderia ser igual a false, mas não sei se faz muito sentido na verdade. Mas beleza, então é isso que a gente tem que fazer. E aí o que o new plan vai receber? Vai receber uma instância do empty. Então por exemplo, vamos já... Não, na verdade é isso. Na verdade fizemos a mudança, é isso que a gente tem que fazer. Não tem muito segredo.

**[10:33]** Quando for chamar o next value do gator, por exemplo, o next ij vai retornar esse empty. Você vai usar esse empty até persistir. Uma vez que persistiu, quando retornar da persistência esse cara, aí sim a gente vai ter justamente o identificador pra usar nele aqui. Bacana? Então é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Modificando a entidade plan através de comandos](../m04-agregado-plan/f335-m04-a03-modificando-a-entidade-plan-atraves-de-comandos.md) · [Criando os gateways de account e plan](../m04-agregado-plan/f335-m04-a05-criando-os-gateways-de-account-e-plan.md) →
