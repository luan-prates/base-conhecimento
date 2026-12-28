---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Account"
aula: 6
titulo: "Criando eventos de domínio"
duracao: "09:10"
status: transcrita
conteudo_id: 12837
video_id: "f874e048-cf45-40b7-89ad-479aba6bac11"
temas: []
---

# Criando eventos de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Account](f335-m03-agregado-account.md)

← [Modificando a entidade account através de comandos](../m03-agregado-account/f335-m03-a05-modificando-a-entidade-account-atraves-de-comandos.md) · [Testes de eventos da entidade account](../m03-agregado-account/f335-m03-a07-testes-de-eventos-da-entidade-account.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na última aula a gente comentou um pouquinho sobre como modificar um agregado através de comandos. Nessa aula eu vou mostrar pra vocês, agora a gente vai criar a estrutura de domain events dentro dos agregados, os eventos que os agregados emitem junto aqui da nossa formulação de DDD, junto com esse novo conceito que a gente está trazendo aqui. Legal? Então vamos lá. Vou expandir o account aqui. O meu account inclusive ainda está quebrando, mas na verdade é um problema da IDE. É porque a IDE não está atualizada. Eu estou usando uma build mais antiguinha da minha IDE.

**[00:46]** E ele não tem suporte no Java 21. Então eu vou atualizar e vai parar de quebrar. Mas quando ele roda com o Java 21 mesmo, ele compila e funciona tudo bonito, como eu mostrei pra vocês aqui na execução dos últimos testes. Então, dando um bypass nisso, o que a gente vai fazer? Eu vou dar um alt insert aqui, uma nova interface chamada account events. Ou account event, né? Esse cara, ele também vai ser uma sealed interface. E esse cara ele estende de domain event. Aqui dentro, aqui que a gente vai colocar todos os eventos pertinentes ao account event.

**[01:32]** Então, por enquanto, a gente vai ter o account created. E implementa o account event. E aí a gente tem aqui alguns atributos. Então, os atributos que tiverem aqui dentro são os atributos que a gente quer propagar para o mundo externo. Propagar para todos os ouvintes desses nossos eventos, desses nossos agregados. Então, quem que a gente quer propagar, por exemplo? Uma conta foi criada, então a gente pode propagar o ID da conta que acabou de ser criada. De repente a gente pode propagar o e-mail, para despachar um e-mail de boas-vindas. E podemos propagar também o nome, por exemplo, que vai estar lá no e-mail justamente de boas-vindas.

**[02:22]** Então, vamos colocar esses caras. E tem um detalhe que eu chamo a atenção de vocês aqui, é que nos eventos a gente vai trabalhar apenas com os tipos primitivos. A gente não vai colocar a value object aqui, justamente para não ter que ficar fazendo parse e unparse de eventos, de criar uma implementação dele com tipos primitivos, fazendo unmarshal para tipos normais. Então, como a gente vai persistir esses eventos no banco, mais pra frente, com a implementação de um outbox pattern, é melhor, eu achei a abordagem mais interessante, também olhando na literatura, armazenar esses caras com tipos primitivos mesmo, mas a gente vai criar um construtor que recebe o account e recebe os agregados para popular esse cara de maneira mais segura.

**[03:16]** Vamos lá, string accountid, string e-mail, string fullname e, por último, o instanceocurredon. E aí, o que a gente vai colocar aqui? Então, aggregateType e aggregateId. Esse aggregateType e o aggregateId vão ser basicamente uma implementação aqui no account event. Default, aggregateId, e a gente vai definir aqui o accountId.

**[04:09]** Esse cara, todos os eventos, praticamente, que são de account event, eles vão ter essa propriedade. Então, por padrão, esse método aqui, esse getter, ele já é implementado no record class aqui, já que a gente definiu aqui esse accountId. Então, o que a gente vai retornar aqui no aggregateId é basicamente uma chamada, um proxy para o accountId. E no aggregateType, a gente vai fazer também default e todos os eventos que herdarem de account event vão herdar esse type aqui, que a gente vai definir aqui em cima. private static final string type igual a account.

**[05:02]** Esse type. Bacana? E aqui a gente vai criar um construtor de account created recebendo o nosso account. E chamando basicamente o nosso dis, passando unaccount.id.value, unaccount.email.value, unaccount.name.fullname, e instant.instantUtils.now. E aí o fullname basicamente a gente vai criar dentro de name, esse cara aqui é concat dis.firstname.concat, espaço.

**[06:01]** Firstname concatenado com o lastname, concat lastname aqui. Beleza. E claro, também é super importante a nossa validação aqui. Tem que ser publico, na verdade não pode ser privado. E é dis.assertions.assertNotEmpty, account.id. account.id.shouldNotBeEmpty. E aí eu vou duplicar isso aqui porque acontece basicamente pra email, pra fullname e pro assertNotNull.

**[06:51]** shouldNotBeNull. Show de bola. Então, recapitulando, a gente criou o conceito da Sealed Interface Account Event. Esse event tem de domain event. O domain event ele obriga que todo mundo que herdar ele tenha o occurred on, o aggregate ali e o aggregate type que a gente vai utilizar mais pra frente, vocês vão ver que vai fazer sentido. Como eu estou definindo uma interface comum que todos os eventos daquele agregado vão estender, fica fácil a gente fazer esses joguinhos aqui então, por exemplo, não preciso fazer com que todo evento tenha a sobrescrita desse cara.

**[07:36]** Como eu sei que todos eles vão ter o account.id, que é o ID relacionado àquele evento, a gente consegue fazer as jogadinhas e o aggregate type basicamente vai dar pra todo mundo também. Aqui a gente pode deixar maiúsculo, não vai fazer muita diferença. E aqui a gente está recebendo o construtor que é o que a gente vai usar que vai receber o account e depois a gente está validando aqui também. Inclusive a gente pode até criar um teste, ele vai falar pra criar um teste global, mas a gente pode criar um teste pra cada um desses caras. Antes disso, onde que a gente vai usar? A gente vai usar aqui, no new account, eu vou colocar unaccount aqui, final var, e aí no unaccount eu vou registrar um new account created passando unaccount.

**[08:36]** E esses caras aqui, por exemplo, a gente até pode usar import estático. Importo eles, só pra facilitar, deixar mais sugar ainda. Trabalho só direto com esses caras, não preciso trabalhar sempre com a interface de fora. E por fim, vamos para os testes. Vamos fazer os testes tanto dos comandos que a gente adicionou aqui, quanto dos domain events na próxima aula.

---

← [Modificando a entidade account através de comandos](../m03-agregado-account/f335-m03-a05-modificando-a-entidade-account-atraves-de-comandos.md) · [Testes de eventos da entidade account](../m03-agregado-account/f335-m03-a07-testes-de-eventos-da-entidade-account.md) →
