---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de cast member"
aula: 1
titulo: "Testes e2e da criação de castmember"
duracao: "10:23"
status: transcrita
conteudo_id: 9285
video_id: "a9f8514a-d261-46ba-a541-57719f096def"
temas: []
---

# Testes e2e da criação de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de cast member](f330-m21-testes-e2e-de-cast-member.md)

← [Testes de desserialização da classe createcastmemberequest](../m20-api-de-castmember/f330-m20-a15-testes-de-desserializacao-da-classe.md) · [Testes e2e dos cenários de erro da criação de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a02-testes-e2e-dos-cenarios-de-erro-da-criacao-de.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje vamos começar o módulo de testes end-to-end para a camada de Cast Member. Então, bora lá! Primeiro a gente vai trabalhar aqui focado na parte de infrastructure, nesse módulo, e focado na parte dos testes. Então, aqui a gente já tem uma pastinha end-to-end, que são todos esses testes. Na última, o módulo de end-to-end, a gente criou o mock.dsl, que é para facilitar a gestão dos nossos mocks e, inclusive, a comunicação com os nossos serviços. E aí a gente vai criar aqui uma nova pastinha, então, chamada Cast Member, Cast Member, aonde a gente vai colocar o novo arquivinho aqui, chamado Cast Member end-to-end test. Bacana! Esse Cast Member, ele implementa o mock.dsl, ele precisa aqui do MVC, e aí a gente vai trazer aqui, então, da mesma forma como a gente fez com os outros caras, a gente vai fazer aqui, então, end-to-end test, test containers, e aí vamos começar a configurar e injetar os bins que a gente precisa aqui. Então, o mock.mvc é um deles, mvc, auto-irig, vou espreguir e injetar. A gente vai precisar também do Cast Member, Cast Member, repository, auto-irig, e a gente vai precisar fazer mais umas

**[01:48]** configuraçõezinhas aqui para a gente estartar o test container, para ele estartar uma SQL debaixo dos planos pra gente, que a gente possa se conectar para executar os testes end-to-end. Então, como é que a gente vai fazer isso? new private static final mysqlContainer mysqlContainer igual a new mysqlContainer, e aí a gente vai passar aqui, mysql, dois pontos, latest, e aí vamos quebrar uma linha, deixa eu colapsar pra gente focar aqui. Nessa linha de baixo, vamos usar o if password, 123456, o if username root, e o if database name adm-videos.

**[02:46]** Aí, bacana. Precisamos anotar esse cara com o arroba container, do teste container, e por último, a gente vai precisar configurar as propriedades deste container, configurar o Spring com as propriedades que esse container criou. public static void setDataSearchProperties, e aí esse cara precisa de um finalDynamicPropertyRegistry, e aqui DynamicPropertySearch. Bacana. E aí a gente vai colocar registry.add mysql.port, e uma lambda aqui pra pegar do mysqlContainer.getMappedPort 3306. Bacana. Então a gente vai setar essa property aqui no Spring dinamicamente com o valor que veio aqui do teste container. E essa property a gente usa lá nos resources, só pra vocês lembrarem. Então a gente usa, cadê? Aqui, mysqlSchema, URL, beleza, aqui também URL, aqui no teste changeToAngle a gente injeta aqui esse property. Beleza. Bom, esse aqui é o básico que a gente precisa, acho que a gente já pode começar a ir para os testes. Então vamos começar essa de hoje com um teste de criação de um CastMember. E bora lá, public void t, testezinho aqui do Jupyter.

**[04:36]** E a gente vai começar. Então vamos começar com asacatalog.admin I should be able to create a new CastMember with valid values. Bacana. A gente vai precisar do throwsException aqui. Beleza. Então vamos começar com assertions, assert true, mysqlContainer.isRunning. Então pra cada teste rodar a gente precisa garantir que o mysql tá sendo executado com sucesso. Aí a gente vai ter um outro assert equals, que é 0 CastMemberRepository.count. Ou seja, não é pra ter ninguém cadastrado no nosso banco na hora de a gente executar esse teste. Bom, agora vamos lá.

**[05:43]** Então finalVar expectedName igual a fixture.name. FinalVar expectedType igual a fixture.CastMember.Type. Bacana. Agora, given a CastMember expectedName expectedType. Bom, chegamos aqui no primeiro método que a gente vai precisar criar, que é o método que vai de fato criar um CastMember no nosso serviço. Então lembra que a gente criou esse mooc esse dela. A gente vai precisar criar a mesma coisa aqui, mas pro CastMember.

**[06:28]** Então deixa eu copiar esse cara. Delete a genre. Deixa eu só pra facilitar. Vamos nomear aqui. Na verdade eu nem quero fazer isso aqui. Genre. Vamos trazer esse aqui pra cá. Category. E agora a gente vai começar o do CastMember. Deixa eu copiar esse cara de novo. Vou trazer. Na verdade Cast vem antes de Category. Então vamos trazer ele pra cá. CastMember. Beleza. A gente vai precisar do given a category. Então a gente vai precisar da mesma coisa, mas para CastMember. Então given a CastMember. Aqui ele vai retornar um CastMemberId. E aqui a URL vai ser CastMembers. E aqui vai ser create CastMemberRequest.

**[07:31]** E a gente vai receber a name e vamos receber um CastMemberType. E aí o resto a gente tira fora. Vamos passar o type aqui pra nossa request. E aí. Perfeito. É isso que a gente precisa. Agora ele já vai estar funcionando aqui. Então a gente consegue receber esse cara como um valor aqui. Então ActualMember vai ser o id do CastMember recém criado. E aí a gente vai começar a colocar as validações. Então a gente vai usar agora do repository pra fazer um findById ActualMember.getValue.getFindById ActualMember.getValue.getFindById Agora vamos fazer os assertions. Então assert equals expectedName ActualMember.getName ExpectedType ActualMember.getType ExpectedType Agora vamos para os not null. Assert not null ActualMember.getCreatedYet GetUpdatedYet A gente sabe que como ele acabou de ser criado, o UpdatedYet e o CreatedYet precisam ser iguais.

**[09:10]** GetUpdatedYet. E por último não. É isso mesmo. Dessa maneira a gente já está verificando muito bem que o nosso CastMember foi criado. Vamos executar aqui o nosso teste então. Como é um teste end-to-end, então precisa subir o container, ele é um teste mais demorado, já sabemos muito bem disso, envolve Docker, envolve um monte de coisa.

**[10:05]** Mas passou corretamente como esperado. Então, bacana. Bom, é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes de desserialização da classe createcastmemberequest](../m20-api-de-castmember/f330-m20-a15-testes-de-desserializacao-da-classe.md) · [Testes e2e dos cenários de erro da criação de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a02-testes-e2e-dos-cenarios-de-erro-da-criacao-de.md) →
