---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 3
titulo: "Criando a entidade jpa da genre"
duracao: "12:00"
status: transcrita
conteudo_id: 8790
video_id: "94b96410-54c0-4983-aba4-2c88b29b6f4f"
temas: []
---

# Criando a entidade jpa da genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Criando a entidade jpa pivo genre categories](../m12-infrastructure-genres/f330-m12-a02-criando-a-entidade-jpa-pivo-genre-categories.md) · [Criando as migrations do agregado genre](../m12-infrastructure-genres/f330-m12-a04-criando-as-migrations-do-agregado-genre.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai mapear, de fato, a nossa JPA Entity do nosso agregado de gênero. A gente andou trabalhando no Pivot, agora vamos para o agregado de gênero, de fato. Então, esse aqui era o Pivot que a gente andou trabalhando na última aula, e até está quebrado o gênero ID, porque a nossa entidade ainda está vazia e vamos trabalhar nela agora. Então, vamos lá. O que a gente precisa fazer aqui? Então isso aqui também é uma receita de bolo, vocês precisam aprender, memorizar. O que a gente precisa fazer para converter uma classe em uma entidade de JPA? Basicamente, arroba Entity, tá? Esse é o mais importante. E aí a gente, de tabela, vamos usar a tabela. Então, Name Generous, para falar qual é o nome dessa tabela aqui. Legal, vamos começar aqui mapeando. Então, aqui não tem muito segredo, né? Private String Name, Private String ID, ele vem antes, tá? Então deixa eu pôr aqui, beleza. Private Boolean Active, a gente já vai, vamos mapear o relacionamento com a nossa tabela Pivot, né? Então, General Category JPA Entity, vou dar o nome de Categories. Private Instant Created At, e aí os outros atributos dessa parte de auditoria é o Updated At e o Deleted At. Foi de bola. Agora vamos começar fazendo a transcrição desses atributos para a coluna de fato da tabela, né? Então

**[01:44]** é um indicativo para o Hibernate. Não é obrigatório, mas é bacana a gente pôr. Então, Column Name ID e, obviamente, Nullable False. Column Name Name, Nullable False. Column Name Active, Nullable False. Esse cara aqui, a gente vai ter o nosso relacionamento, então lembra que eu falei que é One-To-Many, né? Uma categoria para muitos registros da tabela de gênero categoria? Então, One-To-Many. E a gente vai usar o Mapped By aqui, Genera, que é o atributo que vai ser o relacionamento lá na tabela que a gente está falando, que é esse aqui, que é esse nome aqui. Então, a mesma coisa que eu falei na última aula, se eu mudasse isso aqui para XPTO, isso aqui teria que ser XPTO, tá? É o metadado do atributo da classe.

**[02:41]** Beleza. One-To-Many, aqui a gente vai usar Cascade All, né? Então, basicamente, ao remover, ao editar, ao atualizar, vai se propagar para a nossa tabela filha. Vamos usar o FatType Lazy, porque a gente, na verdade, isso aqui é importante a gente falar, tá? Esse cara, ele pode ser Lazy ou pode ser Eager, né? Por padrão, ele é Lazy. Mas, como a gente, sempre que a gente busca o nosso Genera JPA Ent, a gente vai buscar os relacionamentos, né? Porque é a interface do agregado, a gente pode mudar esse cara e converter ele para Eager, tá? Só que, isso aqui é muito importante você tomar cuidado, porque para esses relacionamentos, né? Por que Lazy é o padrão?

**[03:37]** Porque se você não for utilizar de fato essa informação, sei lá, em algum outro projeto que você não está utilizando DDD, ou em algum outro lugar que não faz sentido, você pode gerar Queries SQL, né? Selects a mais, desnecessariamente, porque você não vai usar essa informação. Então, por isso que o padrão é Lazy, né? O que significa ser Lazy? Ele não vai buscar, não vai gerar essas Queries de início, ele vai buscar apenas a entidade, né? A tabela, o JPA Genera. E aí, se você chamar o Getter, né? Através de um Proxy, quando você chamar GetCategories, ele vai gerar os SQLs para buscar esses relacionamentos e utilizar aqui. Então, diferente do Lazy, que ele vai fazer On Demand, né? Conforme você executa um Get, o Eager, ele já vai buscar direto numa Query só. Então, ele já vai buscar, tipo, meio-mundo, né? Que seria aqui os relacionamentos, com uma única Query. E como nesse caso, a gente sempre quer isso, faz sentido mapear como um Eager aqui, tá?

**[04:38]** Legal. E aí, a gente também vai usar o Orphan Removal True. Bacana. Então, aqui a gente também vai usar o Column CreatedAt, no Labofalse, e a gente vai usar aqui, ó, Specification, né? Então, Final Column Definition, que vai ser DateTime de 6, né? Então, é a precisão que a gente quer armazenar, que é com a precisão 6, o equivalente a microsegundos. Beleza. UpdatedAt. E, por último, esse aqui vai poder ser nulo, né? Então, DeletedAt. Legal. Os atributos já foram. Bom, a gente já sabe que a gente precisa de um construtor público e default, né? Vazio. Vamos criar um privado e com os atributos aqui. Então, vamos criar um chamado, com todos os atributos, né? Basicamente, aName, opa, anId, anId, aName, finalString, ou melhor, boolean, isActive. Nesse construtor, a gente não vai colocar o nosso mapeamento com a tabela pivô. Por quê? Porque aqui na tabela pivô, a gente tem, a gente precisa da referência da tabela, ou melhor, da entidade.

**[06:10]** Então, a gente vai primeiro instanciar a entidade jpa-general, jpa-êntice, pra gente ter a referência do objeto, e aí, depois, com a referência do objeto, a gente vai chamar o AddCategories, passando ele mesmo como referência, né? Porque a gente precisa da tabela pivô. Legal. Então, finalInstantCreatedAt, finalInstantUpdatedAt e finalInstantDeletedAt. Legal. Dis.id, igual a anId. Dis.name, igual a inName. Dis.active, igual a isActive. Dis.categories, igual a newHashSetCategories.

**[07:03]** Dis.createdAt, igual a createdAt. Dis.authCreatedAt e Dis.deletedAt. Legal. Cetamos todas as propriedades. Agora sim, a gente pode criar o nosso Static Factory Method, mas antes, vamos criar os getters, os setters e o método convencional de add e remove de categoria. Então, primeiro, vamos gerar aqui, getter e setter pra tudo. Legal. Vamos gerar aqui o métodozinho Acho que aqui tanto faz ser public como private, mas vamos deixar como private. void addCategory, finalCategoryId, basicamente dis.categories.addCategory.from.

**[08:08]** Dis.id. E a mesma coisa que tem o add, a gente também pode ter o remove. Então, vamos criar aqui o remove e basicamente remove esses mesmos caras aqui. Legal. Agora sim, podemos trabalhar no Factory Method pra gerar uma nova JPA Entity. Então, from o agregado, genra, agenra e também vamos ter aqui embaixo o método public genraToAggregate, que é converter essa entidade pro agregado. Vamos lá, return finalVarEntity, igual a new JPA Entity. E aí vamos colocar aqui os atributos, agenra.getId, agenra.getName, aqui é .getValue, agenra.isActive, agenra.createId, updateId, agenra.deleteId. Legal. Return an Entity e aí a gente vai fazer o seguinte, agenra.getCategories.forEach an Entity, addCategories.

**[09:43]** Então, pra cada uma das categorias IDs que veio no nosso agregado, a gente vai chamar o addCategory, porque no nosso construtor ele inicia como vazio. Aqui no ToAggregate, então return genra.if, genra.id.from.getId, getName, getIsActive, getCategories.stream.map, vamos mapear aqui esse cara. Each é igual a CategoryId.fromEach.getId, .getCategoryId, e aí o list. Legal. CreatedAt, updatedAt e o deletedAt. Então é isso, convertemos a nossa entidade pro agregado, convertemos o agregado pra nossa entidade JPA. Show de bola. Bom, vamos lá ver se parou de quebrar a nossa int, então ponto, agora tem um getIg, agora tá funcionando.

**[10:52]** E vamos, por último, criar o nosso repositório. GenraRepository, ExtendsJPARepository, GenraJPAEntry e String aqui. Então é basicamente qual é a entidade e qual é o identificador, o tipo de identificador que é um StringId. Eu poderia ter um repository desse pra tabela Pivot? Também poderia. Você vai mapear da mesma maneira, só que você vai mapear o Id composto aqui, você vai mapear o GenraCategoryId e GenraCategoryJPAEntry. Mas como a gente não vai usar, não vamos precisar fazer.

**[11:37]** Bom, é isso, criamos o nosso repository, criamos a nossa entidade PAI, criamos o Pivot e o Id do Pivot. Basicamente estamos prontos pra começar a fazer o nosso Gateway, criar os migrations e testá-los. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade jpa pivo genre categories](../m12-infrastructure-genres/f330-m12-a02-criando-a-entidade-jpa-pivo-genre-categories.md) · [Criando as migrations do agregado genre](../m12-infrastructure-genres/f330-m12-a04-criando-as-migrations-do-agregado-genre.md) →
