---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 2
titulo: "Testes unitários do caso de uso de criação de castmember com fixtures"
duracao: "11:05"
status: transcrita
conteudo_id: 9038
video_id: "2db31a95-c615-41a5-998a-8a586dd3f49f"
temas: []
---

# Testes unitários do caso de uso de criação de castmember com fixtures

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Boas-vindas ao módulo de usecases de castmember](../m17-use-cases-cast-members/f330-m17-a01-boas-vindas-ao-modulo-de-usecases-de-castmember.md) · [Implementando o caso de uso de criação de castmember](../m17-use-cases-cast-members/f330-m17-a03-implementando-o-caso-de-uso-de-criacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar esse módulo fazendo os testes unitários, então um TDD, do nosso caso de uso de criar um Cast Member. Então, bora lá. No último módulo, a gente andou trabalhando bastante aqui no Domain, então por hora a gente vai deixar ele fechado, não vamos mais utilizá-lo. Vamos focar aqui no Application, lembra que são os casos de uso da nossa aplicação. Então vamos expandir aqui, ele tem o Category, tem o Genre que a gente andou trabalhando e aqui em cima temos também, não temos ainda nada, a gente vai começar com o TDD, então vamos começar aqui por baixo, com o NGN aqui para o Mac, para criar um novo pacote que vamos chamar de Cast Member. Legal, vamos seguir o mesmo padrão dos outros, então Create, Delete, Retrieve, Update e no Retrieve tem o Get e tem o List. Então eu vou criar aqui o primeiro pacotinho que é o que a gente vai trabalhar agora.

**[01:05]** Package, Create. Show de bola, então vamos lá, vamos começar. Create Cast Member UseCaseTest, esse cara ele estende de UseCaseTest, e aí o UseCaseTest implica em implementar esse GetMocks que, recordando um pouquinho, é para utilizar toda vez antes do método resetar os mocks do Mockito, perfeito? Beleza, então o que a gente vai injetar aqui? A gente vai injetar o DefaultCreateCastMemberUseCase e vamos chamá-lo de UseCase. Esse cara ele vai ter um InjectMocks. Ele vai depender diretamente do nosso Cast Member Gateway, porque é através do Gateway que a gente consegue interagir com os data sources. Então tá aqui, esse cara vai ser mockado. Já que ele é um cara mockado, a gente vai retornar ele aqui então no nosso GetMocks.

**[02:21]** Beleza, então já temos a base, vamos começar aqui com o primeiro teste, que vocês já sabem bem que é receitinha de bola. Então aqui, teste do Jupyter, public, o nome do método e o corpo. Vamos colocar aqui então, given a, opa, faltou o retorno aqui, given a valid command when calls createMember, vou deixar abreviado, should return it. Melhor, vamos colocar tudo aqui, Cast Member, porque é o nosso agregado. Então vamos lá, given when then. Bacana, o que a gente está acostumado a fazer é o seguinte, é declarar aqui expected e aí o valor aqui, o nome. Então nos outros, por exemplo, a gente usou Vendizel. Nesse módulo vamos fazer diferente, eu vou trazer para vocês aqui um novo carinha, que é o Faker. Alguém aí conhece o Faker? O Faker, também conhecido como Fixture, os brasileiros conhecem como Fixture, mas tem um pacote, uma biblioteca, chamada Java Faker, que ele cria esses mocks para a gente, ficando um pouquinho mais real e aí a gente não precisa criar na mão e ele também já adiciona uma variância nos testes. Então eu vou trazer aqui o teste Implementation com GitHub Java Faker versão 1.0.2. Vamos dar um sync aqui

**[04:07]** do Gradle, ele vai trazer a biblioteca e enquanto ele traz a biblioteca, legal, ele já trouxe, a gente vai criar uma classe aqui chamada Fixture. Essa classe está aqui na raiz do application, ela vai ser final, para que ninguém estenda ela, e ela na verdade vai ser uma classe muito simples. O que a gente vai fazer aqui é, na verdade, fazer um encapsulamento dessa biblioteca Faker, e aí os nossos métodos que vão expor as classes úteis vão ser consumidas e aí por debaixo dos planos a gente vai utilizar o Faker. Isso nos ajuda a ter um baixo acoplamento com essa classe de mock, de variância de nomes. E aí a gente, se precisar alterar, vai ser mais fácil. Então, PrivateAestheticFinalFaker, Faker igual a NewFaker. Então, basicamente estamos instanciando aqui a classe principal do Faker, e é através dela que a gente vai usar. Então, vamos expor aqui o primeiro cara que é AestheticStringName. Então, esse cara vai ser um método útil para retornar um nome, que é uma instância de uma string,

**[05:49]** de maneira randômica, através do Faker. Então, return Faker.name.fullname. Beleza. Aqui no nosso método, em vez de a gente precisar colocar na mão, a gente vai chamar fixture.name. E aí já vai gerar um nome randômico para a gente. Olha que bacana. Então, FinalVarExpectedType igual, normalmente a gente faz o que? CastMemberType e coloca um type aqui também. Como já estamos utilizando o conceito de fixture para injetar dinamicamente um valor, vamos utilizá-lo para o nosso CastMemberType também. Para fazer isso, a gente vai fazer o seguinte, a gente vai criar uma classe estática aqui no nosso fixture, que vai ser focado nos métodos helper do CastMember. Aqui o name é genérico, várias entidades têm name. Agora, esse CastMemberType é exclusivo do CastMember. Então, deixa eu trazer ele para cá, e ele vai ser CastMemberType.

**[06:59]** Aqui o nome do método vai ser apenas type. E a gente vai utilizar aqui o options e definir quais são as opções, que no caso são essas duas aqui. E aí o Faker vai retornar para a gente uma opção dessa aqui, de maneira randômica. Para chamar esse cara, da mesma forma, fixture.CastMember.Type. Bacana, então agora a gente tem o nosso typezinho aqui também, para a gente continuar o nosso método. Então, agora vamos instanciar o comando, finalVar aCommand igual a new CreateCastMemberCommand. Esse cara vai receber o expectedName, expectedType e apenas isso. Vamos utilizar aqui o shortcut with, o métodozinho, e aí agora a gente vem para o próximo passo, que é de fato chamar o caso de uso, então useCase.execute, passando a command e actualResult. Então, esse cara, na verdade, vamos manter o padrão chamado actualOutput, o output do caso de uso. E, é claro, o caso de uso, para criar, ele chama um método que é um método do Gateway, então a gente precisa mocar esse cara também. Então, moquito.when CastMemberGateway.create moquito.n, então

**[08:49]** vamos importar estaticamente esse cara, import estaticamente esse cara, then answer, e aí returns firstArg, e aí importar estaticamente esse cara. Ou seja, ele vai retornar o que veio no primeiro parâmetro. Beleza, então chamou o caso de uso, temos o output, agora a gente pode fazer os assertions, então assertNotNull, actualOutput.id, e o próprio actualOutput, para garantir que ele não vai ser nulo. Depois disso, a gente vai utilizar o verify, para verificar se os atributos foram setados corretamente na nossa entidade. Então CastMemberGate.createArgDatAMember, e aí vem a nossa lâmbda verificando. Então objects.equals expectedName e aMember.getName, legal. Objects.nonNull, e aí vamos passar o getId aqui, legal, and, beleza. Agora expectedType, getType, e agora os outros nonNull também, então getCreatedDat

**[10:35]** e o getUpdatedDat. Vamos ver se tem mais alguma coisa aqui, mas são só esses caras. Bacana, fizemos um testezinho, o cenário mais feliz que tem, a gente vai executar, ele vai quebrar porque a gente não tem ainda a implementação, que vamos fazer na próxima aula. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Boas-vindas ao módulo de usecases de castmember](../m17-use-cases-cast-members/f330-m17-a01-boas-vindas-ao-modulo-de-usecases-de-castmember.md) · [Implementando o caso de uso de criação de castmember](../m17-use-cases-cast-members/f330-m17-a03-implementando-o-caso-de-uso-de-criacao-de.md) →
