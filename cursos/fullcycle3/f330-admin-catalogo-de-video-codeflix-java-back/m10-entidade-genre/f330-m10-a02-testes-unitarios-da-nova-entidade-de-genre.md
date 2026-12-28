---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 2
titulo: "Testes unitários da nova entidade de genre"
duracao: "09:31"
status: transcrita
conteudo_id: 8638
video_id: "b3502f8b-2244-40ab-974a-dec94a9d4c9b"
temas: []
---

# Testes unitários da nova entidade de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Boas vindas ao módulo de agregado de genre](../m10-entidade-genre/f330-m10-a01-boas-vindas-ao-modulo-de-agregado-de-genre.md) · [Modelagem da entidade de genre](../m10-entidade-genre/f330-m10-a03-modelagem-da-entidade-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai começar pelos testes, assim como começamos lá no agregado de categoria, vamos começar fazendo o TDD da nossa nova entidade, que é um agregado raiz de gênero. Então bora lá, a gente vai deixar de lado agora a infraestrutura, vamos deixar de lado a Application e vamos focar aqui no Domain. Então a gente vai direto para os testes, que já tem o teste de categoria, e o que eu vou fazer é apertar aqui no meu Command N para gerar um package novo dentro de Domain chamado Genre, que seria gênero. Vamos então criar aqui uma nova classe chamada GenreTest. Eu vou ficar falando gênero em vez de genra, porque é uma palavra que tem um sotaque, então gênero é mais fácil, mas eu vou estar escrevendo tudo em inglês e falando gênero em português, porque acho que fica um pouquinho mais fácil. Então vamos lá, já temos a nossa classe de teste, e qual vai ser o primeiro teste que a gente vai criar aqui. Vai ser muito parecido com o que a gente tem lá para a categoria, então vamos lá. Public void givenValidParams when all new genra should instantiate a genra. Não consigo falar gênero, vai sair gênero mesmo, e quando der eu falo gênero. É que é estranho falar gênero e escrever genra.

**[01:45]** Mas enfim, vamos lá. Bom, o gênero é um pouco mais fácil, porque a gente não vai precisar de descrição, vai ser só expectedName igual a, por exemplo, ação, e finalVar expectedIsActive, que vai ser um true ou falso. Então, para o primeiro construtor, a gente não vai criar com ele recebendo direto as categorias. A gente vai criar um primeiro construtor, que na verdade vai ser um construtor, vai ser um StaticFactoryMethod, que vai receber apenas o nome e o estou ativo. Então vamos lá. Como é que seria, então, genra.newGenra Passando o expectedName e o expectedIsActive. Então, finalVar actualGenra.

**[02:49]** E aí a gente vai ter o nosso gênero aqui. E aí vamos lá fazer para os asserts então. Então assertions, assertNotNull, actualGenra. Beleza. Aí a gente agora vai fazer assertNotNull.getId. Beleza. Vamos para o próximo agora, que vai ser um assertEqualsExpectedName com o getName. Beleza. EqualsExpectedIsActive com o isActive. Beleza. Agora a gente vai vir para o notNull de novo, né, para ver o getCreatedAt.

**[03:41]** O notNull de novo para o getUpdatedAt. A gente pode também verificar o seguinte, assertEquals, vou até colocar aqui em cima, expectedCategories e um zero. expectedCategories.getCategories.size. Beleza. E o último é o deletedAt, que a gente vai esperar que seja assim nulo, né. AssertNull. Show de bola. Bom, vamos passar para os próximos testes então, né.

**[04:28]** Então esse aqui é um testezinho cenário feliz. Agora a gente vai fazer um teste cenário triste. Então, given, invalid, null, name, when calls new genre, invalidate, should instantiate a genre, should receive a error. Legal. Beleza. Então esse cara a gente vai passar null name, né, como a gente escreveu ali, expectedName, beleza.

**[05:18]** Então, passando o nome nulo, o que acontece? Ele vai gerar a instância para a gente e aí a gente precisaria chamar aqui, por exemplo, o validate. Então a gente vai fazer o seguinte, vamos fazer assertions.assertThrows, domainException, e aí aqui vai ser a chamada. Então, actualGeneral, validate, new, true, validationHandler, né, que vai ser o handlerzinho que ele vai pegar o primeiro erro e lançar uma exception.

**[06:07]** Legal. E aí aqui a gente faz o seguinte, vamos assinalar isso aqui, finalVarException, show de bola. Então aqui a gente tem a exception. E aí a gente pode verificar o errorCount e o errorMessage, né. Então, deixa eu tirar esses caras aqui. Aqui a gente vai declarar expectedErrorCount, que é igual a 1, expectedErrorMessage, que é igual a name, shouldNotBeNull, e beleza, é isso aí.

**[06:58]** E agora a gente faz os asserts aqui. Assertions.assertEquals, actualExpectedErrorCount, actualException.getErrors.size, e aí o expectedEquals para expectedErrorMessage, ponto, deixa eu ver se a gente criou, então é getErrors.get0.message. Show de bola. Então, agora a gente já está fazendo o primeiro cenário infeliz, né, agora a gente pode fazer um outro cenário infeliz, que é validar criando com o nome vazio, né, invalidEmptyName.

**[07:48]** Então a gente vai voltar para o var aqui, e aqui a gente vai pôr um simples texto, um espaço vazio aqui, e aí nameShouldNotBeEmpty. Show de bola, e aí a gente pode criar mais um testezinho aqui, que é given, invalidNameWithLength. greater than 255, when calls general invalidate should receive error. Então aqui a mensagem de erro vai ser nameMustBeBetween 1 and 255 characters.

**[08:46]** Show de bola, e aí a gente vai ter que passar um name gigante aqui, né, então eu vou fazer o seguinte, eu vou pegar lá do categoryTest, que lá a gente já tinha gerado um texto gigante, aqui por exemplo, então eu vou usar este texto aqui. Show de bola. Bom, este é o primeiro passo, já criamos aqui quatro testezinhos, né, eu vou rodar, porque é o primeiro passo e vai quebrar, né, este nosso teste, que ainda não tem implementação, e aí na próxima aula a gente implementa de vez o nosso agregado. Combinado? Vejo vocês na próxima aula.

---

← [Boas vindas ao módulo de agregado de genre](../m10-entidade-genre/f330-m10-a01-boas-vindas-ao-modulo-de-agregado-de-genre.md) · [Modelagem da entidade de genre](../m10-entidade-genre/f330-m10-a03-modelagem-da-entidade-de-genre.md) →
