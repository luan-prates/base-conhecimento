---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 2
titulo: "Testes unitários do caso de uso de criação de genre"
duracao: "10:15"
status: transcrita
conteudo_id: 8701
video_id: "ae80dd8e-eb75-40e7-a648-091d383296cc"
temas: []
---

# Testes unitários do caso de uso de criação de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Boas-vindas ao módulo de usecases de genre](../m11-usecases-de-genre/f330-m11-a01-boas-vindas-ao-modulo-de-usecases-de-genre.md) · [Implementando o caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a03-implementando-o-caso-de-uso-de-criacao-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai implementar os testes unitários, a gente vai começar com o TDD do nosso caso de uso de criação de categoria, de criação de gênero, então o Create Genera Use Case. Então, bora lá, eu vou expandir aqui o nosso projetinho, a gente vai focar nesse módulo na camada de application, a camada onde tem as business rules, enterprise, application business rules, a camada de enterprise é a parte de domém, então vamos lá, a gente vai começar com os testes, primeiro de tudo a gente vai criar um package novo aqui, vou usar o atalho comand N, mas cada um vê se o seu emac vai funcionar, talvez se for o Windows talvez funcione, não tenho certeza, mas criei a pastinha aqui de Genera, e deixa eu ver o que a gente tem aqui, a gente tem um Use Case Test que depois até a gente pode remover, ele é meio inútil, mas vamos copiar este cara aqui e colocar aqui.

**[01:09]** Então, a gente basicamente precisa, vai se chamar Create Genera Use Case Test, bacana, a gente também separa por pastas aqui, então a gente andou separando ele por pastinha, então vamos fazer o seguinte, vamos mover esse Use Case Test aqui dentro, só pra ele ficar como, pra ele segurar a pasta, e a gente vai criar a pastinha Create aqui, vou jogar agora este cara pra cá, e aí até a gente pode criar uma outra pasta, como por exemplo a do Update, e apagar esse Use Case Test aqui, que ele não serve pra nada, beleza, então temos aqui o base. Vamos lá, então vamos começar a fazer os testes, o que a gente sabe que a gente vai precisar aqui, então o primeiro é injetar, na verdade a gente até pode fazer já, então vamos injetar uma classe que não existe ainda, então o build vai quebrar, faz parte do TDD, mas a gente vai precisar do Default Create Genera Use Case, então Use Case aqui, Target, ele vai ter o Inject Mocks, que vai ser o cara que a gente vai injetar as dependências mockadas nele, e que dependências são essas?

**[02:30]** Genera Gateway, então esse já existe, então Mock, e também a gente vai precisar do Category Gateway, beleza, então Mock pra esse cara também, como o Category vem antes, vem Stay depois de, eu vou deixar ele aqui antes, deixa eu colapsar esse cara pra gente focar no centro da tela aqui, então, beleza, vamos lá, vamos fazer o primeiro teste aqui, então Given Avalid Command, Underline, When Calls Create Genera, Underline Should Return Genera ID, legal, então o que a gente vai fazer aqui nos nossos Credentials Mocks, então vamos fazer igual a gente fez nos últimos Controllers, então o Given, e aí a gente vai colocar aqui todas as nossas variáveis, que no caso são constantes, que a gente vai usar como parâmetros e pra fazer a assertividade do resultado, então Expect Name, então aqui é o nome do nosso gênero, que no caso pode ser Ação, isso é um gênero, depois Final Var IsActive, que é um Boolean, então vamos colocar aqui no cenário Feliz True, e depois a gente vai Final Var Expected IsActive e Expected Categories, que no caso a gente vai colocar como uma Collection, pode ser um ListOf mesmo, não tem problema, vai ser uma coleção

**[04:14]** vazia e a gente tem que tipificar ele aqui pra Category ID, pra ficar mais fácil de comparar depois, legal, então basicamente a gente vai chamar o Create Genera sem categoria alguma, é um cenarinho bem básico mesmo, bem cenarinho assim, feliz, então vamos lá, depois disso, o que a gente precisa na hora que a gente vai executar o Create, assim como a gente fez pra categoria, então a gente vai precisar de um comando, CREATE GENERA COMMAND .with, passando Expected Name, Expected IsActive e Expected Categories, então Final Var A , beleza, a gente tem um comandinho aqui, e agora, tem um pequeno detalhe que é o seguinte, o comando ele não vai receber Category ID, ele vai receber uma lista de String que representa o ID da categoria, então a gente vai criar um métodozinho Helper aqui, asString, e vai ser o seguinte, ele vai se tornar uma lista de String, asString, e ele vai receber uma lista de Category ID, poderia ser até genérico, poderia né, tipo uma lista de objetos também funcionaria, mas como a gente não vai reutilizar pra outra coisa, a gente pode fazer simples assim, então vamos mapear pra GetValue

**[06:00]** .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue

**[08:53]** .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue .getValue

---

← [Boas-vindas ao módulo de usecases de genre](../m11-usecases-de-genre/f330-m11-a01-boas-vindas-ao-modulo-de-usecases-de-genre.md) · [Implementando o caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a03-implementando-o-caso-de-uso-de-criacao-de-genre.md) →
