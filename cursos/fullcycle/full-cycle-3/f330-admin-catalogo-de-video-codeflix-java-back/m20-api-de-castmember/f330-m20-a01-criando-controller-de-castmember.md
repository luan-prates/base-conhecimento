---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 1
titulo: "Criando controller de castmember"
duracao: "07:02"
status: transcrita
conteudo_id: 9243
video_id: "eaecb819-3dc4-4707-aa42-4bceab6911d3"
temas: []
---

# Criando controller de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Testes integrados do caso de uso de listagem de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a05-testes-integrados-do-caso-de-uso-de-listagem-de.md) · [Testes integrados do endpoint de criação de castmember](../m20-api-de-castmember/f330-m20-a02-testes-integrados-do-endpoint-de-criacao-de.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula e a mais um módulo, né? Então, vamos começar aqui o módulo de API de Cast Member, né? Trazer pra vocês aqui a parte das rotas da nossa aplicação voltada ao resource de Cast Member. Então, bora lá! A gente vai continuar trabalhando aqui no submódulo de infraestrutura. E na aula de hoje, a primeira aula do módulo, a gente vai criar aqui a nossa API e o controller. Só que a gente ainda não vai fazer as implementações porque a gente vai fazer com base nos TDDs. Então, bora lá! A gente precisa aqui de uma interface nova, né? Cast Member API. E a gente precisa de um controller que implementa essa interface e conecta tudo.

**[00:54]** Então, Cast Member Controller que implementa Cast Member API. Bacana! Lá na API, a gente vai colocar as implementações que a gente já conhece das outras APIs, né? Pra dizer que esse cara é um recurso REST e um básico de uma documentação com Swagger, com SpringDocs. Então, vamos lá! O que a gente precisa aqui? Request Mapping. Pra falar qual é o recurso RESTful que esse cara tá atendendo. Então, ele vai ser Cast Members. Então, localhost 8080 barra Cast Members. Legal!

**[01:41]** E a gente precisa do tag. Opa, também tem name aqui. Que agora é o nome desse recurso lá na documentação que vai se chamar, que irá se chamar Cast Members. Bacana! A partir daqui, a gente vai trazer todos os métodos que a gente já conhece de outros controllers, também de outras APIs. Então, por exemplo, Response Entity. Create. Com um Request Body. E aqui a gente ainda não tem esse cara, né? A gente vai criar que vai ser o Inputs.

**[02:27]** E esse cara recebe um PostMapping. Então, Consumes MediaType Application.json e Produces Application.json aqui. A documentação, né? Então, Operation. Ele tem um Summary. Create a New Cast Member. E, Arroba API Response, né? Ele tem mais de uma. Então, Arroba API Response no singular agora. Response Code 201. Description Created Successfully.

**[03:25]** Legal! E aí temos os outros aqui que a gente pode colocar também, que seria 422. Evalidation Error Was Thrown. E 500 aqui, né? Então, An Internal Server Error Was Thrown. São descrições genéricas, né? Então, aqui no seu caso, no seu projeto real, o ideal é que você coloque algo um pouco mais rico para declarar os erros aqui.

**[04:10]** E aí, como a gente adicionou um método na nossa interface, obviamente o nosso contrato aqui vai quebrar porque a gente precisa implementá-lo. Então, eu vou trazer aqui o Create para cá, mas a gente ainda não vai trabalhar nele, né? Porque a gente vai fazer o TDD individual de cada um. A gente só vai deixar apenas aqui para vocês verem. E aí o nosso Controller, né? Ele precisa da Notation REST Controller para que o Spring entenda que este cara é um bin gerenciado do Spring e gere a implementação para a gente e injete aonde precisa. Antes de terminar a aula, vamos também já gerar a nossa classe de testes aqui. Então, Infrastructure API, a gente tem aqui o Categoria e o Gênero.

**[04:57]** Então, vamos trazer também o nosso querido Cast Member, né? Cast Member API Test. Excelente, eu vou trazer aqui o Arroba Controller Test, Cast Member API. E aí já vamos deixar pronto aqui, né? A gente sabe que a gente precisa do MockMVC. E aqui no cenário a gente precisa do ObjectMapper e aí depois são simplesmente o MockBin nos casos de uso. Então, vamos fazer a mesma coisa aqui. Então, ObjectMapper e private createCastMemberUseCase arroba MockBin.

**[05:52]** Vamos trazer os outros também. Então, private deleteCastMemberUseCase MockBin. Private getCastMemberByUseCase MockBin. Agora, listPrivate listCastMemberUseCase MockBin. E private updateCastMemberUseCase MockBin. Perfeito. Então, a nossa classe de teste já está pronta para começar a receber os TDDs.

**[06:41]** O nosso controller já está pronto para ter as implementações. E a nossa interface, que vai ser a declaração dos nossos resources junto com a documentação, também já está pronta para começar a receber os métodos. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de listagem de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a05-testes-integrados-do-caso-de-uso-de-listagem-de.md) · [Testes integrados do endpoint de criação de castmember](../m20-api-de-castmember/f330-m20-a02-testes-integrados-do-endpoint-de-criacao-de.md) →
