---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade categorias"
aula: 6
titulo: "Tornando a classe category um AggregateRoot"
duracao: "08:08"
status: transcrita
conteudo_id: 8271
video_id: "6655654a-6754-423b-af34-209c3c5ec03b"
temas: []
---

# Tornando a classe category um AggregateRoot

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade categorias](f330-m03-entidade-categorias.md)

← [Implementando as classes do DDD](../m03-entidade-categorias/f330-m03-a05-implementando-as-classes-do-ddd.md) · [Introdução as validações de negócio](../m03-entidade-categorias/f330-m03-a07-introducao-as-validacoes-de-negocio.md) →

## Transcrição

**[00:00]** Fala pessoal, na hora passada a gente implementou as classes que vão definir os nossos modelos seguindo o DDD, os Tactical Patterns do DDD, e agora a gente precisa importar e utilizar essas nossas classes dentro do nosso modelo de categoria, afinal o modelo de categoria ele está bem simplesão, bem dummy, que ainda não representa uma modelagem seguindo as práticas do DDD, então vamos lá, o que a gente vai começar fazendo? Primeiro vamos dar o comportamento, vamos dizer quem que a categoria é, e a nossa categoria é um agregado, se lembra? Então vamos colocar aqui que ela estende de Aggregate Root, o agregado raiz ele recebe um tipo que é o identificador, lembra? Só que esse identificador a gente ainda não tem, porque havíamos mapeado o identificador da categoria como uma String, agora a gente precisa encapsular essa String, que seria o ID da nossa categoria, dentro de um objeto de valor que é de fato o ID da categoria, que representa esse identificador único, e aí sim passar o identificador único, o objeto de valor pertinente ao ID da categoria aqui como parâmetro do Generics, e como é que a gente faz isso então? Vamos criar aqui um novo cara que é o CategoryID, esse CategoryID ele vai estender de Identifier,

**[01:43]** e ele vai encapsular então o querido ProtectedFinalStringValue, então ele sim vai ter um valor intrínseco dentro dele, e na verdade a gente pode inclusive deixar esse valor privado, ninguém vai enxergar esse valor, ninguém vai acessar esse valor, e aí como ele é privado a gente precisa implementar um construtor pra ele, e um construtor que recebe esse cara, mas um construtor privado, um construtor que não vai ser acessado de fora, porque? Porque pra construir uma instância de CategoryID, só poderá ser construída utilizando os FactoryMethods expostos pela classe, e quais serão eles? Vamos construir três FactoryMethods para facilitar, então o primeiro deles, ele é o mais importante, que vai se chamar Unique, esse cara vai ser de fato utilizado para gerar um novo ID de categoria, e aí a gente vai retornar a categoria passando o UUID.random.toString e toLowerCase, então é esse cara que a gente vai usar toda vez que quiser criar um ID novo, me dá um ID, a gente chama Unique, combinado? Depois disso a gente vai criar outros dois, que serão Helpers, que serão construtores FactoryMethods que facilitarão algumas coisas aqui na nossa utilização. E é ele, o CategoryID from,

**[03:27]** e vai ser uma String, an ID, então quando vier uma String, por exemplo, fomos no banco de dados e agora a gente vai converter o valor que estava no banco aqui para o ID de categoria ou do teste, então é esse cara que a gente vai chamar, passando um ID, e vamos criar um outro, que será, ele vai conter o mesmo nome, from, como se fosse uma sobrecarga, mas ele recebe um UUID, então an ID também. E aí sim, a gente vai chamar a mesma coisa e aqui o nosso Category, retornando o ID.toString, toLowerCase, combinado? Inclusive, esse outro cara aqui a gente pode utilizá-lo lá de baixo, o Unique pode usar aqui esse from que recebe um ID e já deixa ele como toString e como toLowerCase, beleza? Bom, dito isso, feito esses status, o que mais que a gente precisa? A gente precisa do getValue, então a gente precisa de alguma maneira recuperar o valor, a gente precisa adicionar uma constraint aqui, objectsRequireNonNull, então esse cara também não pode ser nulo jamais, precisa ter sempre um valor aqui nele, mas como a gente está passando aqui, gerando aqui, esses caras aqui a gente não vai lidar, então a gente vai lidar lá. E os últimos dois caras que são

**[05:09]** os equals e o hashCode, galera. Então vamos utilizar o mesmo gerador aqui do próprio IntelliJ, vamos selecionar no equals os campos que a gente quer, que é o value, no hashCode o value, e a gente fala qual não pode ser nulo, que são ambos esses caras aqui. Então ele já está geradinho aqui pra gente, beleza? Bom, agora sim a gente pode passar aqui pro nosso aggregateRoot que o id é esse cara, e a gente não precisa mais declarar o id aqui, afinal a gente já está declarando lá na entidade. E aí a diferença é que aqui no nosso construtor agora a gente precisa receber o id, então vamos mudar aqui o nome dos parâmetros pra ficar um pouco mais bonito, né? Então anId, aName, aDescription, isActive, aCreationDate, aUpdateDate e aDeleteDate. Então assim diz um pouco mais o que são esses parâmetros, então vamos passar, na verdade a gente vai chamar aqui o super, passando o nosso id, esse cara é o aName, aDescription, isActive, aCreationDate, aUpdateDate e aDeleteDate.

**[06:44]** Ok, aqui a gente também precisa alterar, então o id não vai ser mais isso aqui, vai ser o categoryId.unique, lembra? Esse cara que a gente criou, que gera um novo id, e o getId a gente não vai ser mais isso aqui, ele é o categoryId. Então já alteramos aqui para utilizar um agregado raiz, um aggregateRoot, e vamos ver como está o nosso teste, se eventualmente nosso teste quebrou ou não, vamos rodar ele separadamente. Passou, vamos executar então todos os testes do projeto aqui, para ver se estão todos passando. Passaram também, e é isso. Então, recapitulando, a gente modificou o nosso modelo, o nosso domínio de categoria para que ele estenda o agregado raiz, informando que ele é um aggregateRoot, e criamos, convertemos o id dele, que era uma simples string, para um objeto de valor. Então agora esse id ele representa algo, então a gente já começa a ter uma modelagem mais estratégica aqui, representando o nosso domínio real. Combinado? Bom, então por hoje é isso, te vejo na próxima aula.

---

← [Implementando as classes do DDD](../m03-entidade-categorias/f330-m03-a05-implementando-as-classes-do-ddd.md) · [Introdução as validações de negócio](../m03-entidade-categorias/f330-m03-a07-introducao-as-validacoes-de-negocio.md) →
