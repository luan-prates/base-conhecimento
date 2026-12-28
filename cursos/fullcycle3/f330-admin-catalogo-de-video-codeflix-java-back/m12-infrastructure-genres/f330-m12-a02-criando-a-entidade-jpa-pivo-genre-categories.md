---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 2
titulo: "Criando a entidade jpa pivo genre categories"
duracao: "10:33"
status: transcrita
conteudo_id: 8789
video_id: "e669e5f8-bcee-43d3-ad78-aaecd808f132"
temas: []
---

# Criando a entidade jpa pivo genre categories

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Boas-vindas ao módulo](../m12-infrastructure-genres/f330-m12-a01-boas-vindas-ao-modulo.md) · [Criando a entidade jpa da genre](../m12-infrastructure-genres/f330-m12-a03-criando-a-entidade-jpa-da-genre.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar a criar a nossa infraestrutura de gênero, de fato, e vamos começar mapeando a tabela Pivot que eu comentei nas aulas anteriores. Então vamos aqui, vamos expandir. A gente tem o nosso módulo Application, o módulo Domain e o módulo Infrastructure, que no caso é o módulo que a gente vai focar esse módulo. Então vamos expandir aqui, search javaman e aqui no pacote principal infrastructure a gente vai criar um novo pacote. Então vou usar aqui comand-n para criar um pacote chamado genera. Apenas para deixar com que não colapse as subpastas ali dentro, eu vou criar já o nosso módulo GeneraMySQLGateway, só que a gente não vai trabalhar no Gateway ainda, eu vou deixar ele aqui só para poder criar a estrutura de pastas sem que fique colapsando. Então vamos criar o primeiro cara que é o Persistence, esse cara é onde vai ficar tudo relacionado à persistência do gênero. Então vamos criar duas classes aqui, a primeira se chama GeneraCategory, que é o relacionamento de gênero para categoria e o sufixo JPAEntity, que a gente está usando aqui para diferenciar um Entity do DDD com um Entity do JPA. E vamos criar uma outra que é GeneraCategoryId, porque para fazer essa tabela pivô e para fazer esse

**[01:46]** relacionamento de um para muitos do gênero com a tabela pivô, a gente vai precisar ter uma chave composta de id, então cada linha da tabela pivô no ORM é representada por uma chave composta, que a chave composta é gênero e categoria. Bom, vamos lá, então o que a gente tem que fazer aqui? Vamos marcar esse cara como Embedable, Embedable do Javax Persistence, para falar que essa id vai ser inteira colocada dentro de quem utilizá-la, basicamente é isso que esse cara faz, para dizer que todos os atributos aqui vão ser atributos raiz da entidade que mapear ela. Legal, então o que a gente vai colocar aqui? Vamos colocar os ids, então GeneraId e PrivateStringCategoryId. Vamos utilizar aqui o ColumnNameGeneraId, anulable ou falso, claramente, e aqui ColumnCategoryId.

**[02:58]** Legal, assim como a gente já está usando esse padrão, então vamos precisar para o JPA, para o Hibernate, a gente precisa ter um construtor padrão vazio, público, para que ele possa usar para instanciar e depois setar as informações, e a gente também vai utilizar um construtor privado com todos os atributos, então FinalStringAGeneraId e FinalStringACategoryId, deixa eu corrigir o som aqui. Legal, então DisGeneraId igual a GeneraId, Dis.CategoryId igual a CategoryId.

**[03:45]** De boa, assim como a gente também está fazendo para todos os cenários, a gente vai criar um FactoryMethod GeneraCategoryId, então para basicamente receber esses atributos, vai ficar um pouquinho mais claro e a gente vai retornar simplesmente, vai chamar o construtor, estamos encapsulando o construtor aqui. Legal, agora a gente vai colocar getters e setters, então eu vou usar o próprio gerador da IDE para gerar, e é importante aqui a gente gerar o equals e o hashCode, utilizando as duas propriedades. Por que isso? Porque é através do equals e do hashCode que a gente vai saber que o Hibernate vai conseguir dizer se um relacionamento saiu ou entrou da lista que já existia. É basicamente com o equals e com o hashCode que a gente vai conseguir comparar o que saiu e o que entrou para que a gente consiga remover, fazer um delete ou insert no banco de dados.

**[04:51]** Então isso aqui é muito importante fazer sentido. Beleza, então basicamente é isso que a gente precisa. Agora vamos para a entidade de fato. Então aqui, arroba Entity, arroba Table, Name, aqui vai ser Generous Categories, que é o relacionamento entre as duas tabelas. Então o que a gente vai colocar aqui? Vamos mapear como Private, General Category ID, o ID dessa entidade, só que a gente não vai usar o convencional ID que a gente estava usando nos outros, a gente vai usar o Embedded ID, ou seja, a gente vai embedar todas essas propriedades como um ID dentro dessa nossa JPA Entity, porque ele justamente é um ID composto, com mais de uma coluna.

**[05:46]** Beleza, e por último a gente vai colocar aqui o mapeamento com o próprio General JPA Entity, que no caso ainda não existe. Vamos apenas criá-lo a classe aqui, que a gente vai trabalhar nele na próxima aula. Vamos criar a classe aqui, e aí agora sim a gente mapeia como gênero aqui, e precisamos colocar as annotations, então a gente precisa colocar many-to-one, ou seja, muitas dessa row, dessa gênero categoria, para um gênero lá. E aqui a gente basicamente vai colocar só isso, e vamos colocar Maps ID, General ID, que é qual o atributo da minha classe JPA que representa o relacionamento com o gênero JPA Entity, e o atributo é o metadado da classe, não a coluna do banco de dados, por isso que não tem o underline aqui, que é basicamente isso aqui, tá vendo?

**[06:49]** Se eu mudasse para XPTO aqui, precisaria colocar XPTO aqui, perfeito? Show de bola! Assim como a gente fez para o nosso ID, a gente também vai precisar de um General Category, General Category JPA Entity, que é um construtor público e vazio, vamos criar um privado com as propriedades aqui, então Final General JPA Entity e General, e Final Category ID, Category ID, legal! Dis.genera igual a Agenera, e Dis.id igual a GeneraCategory.from Agenera.get.

**[07:48]** Ah tá, a gente ainda não criou esse cara, então é por isso que ele vai reclamar, que seria basicamente GetID, e Category.getValue, que a gente vai mapear o valor dentro do nosso Category ID. Show de bola! Beleza, agora o que a gente vai fazer é o seguinte, vamos criar então o FactoryMethod GeneraCategoryID, assim como a gente fez com as outras classes, a gente vai utilizar o mesmo padrão, que é basicamente New GeneraCategoryID passando Agenera passando ACategoryID, legal!

**[08:42]** Vamos criar então aqui, vamos sobrescrever o Equals e o HashCode, assim como a gente fez para o nosso ID, só que a gente não vai levar em consideração a JPA Entity, a gente vai levar em consideração apenas o nosso identificador, porque é através dele que a gente sabe se a entidade é realmente igual a outra, como se estivéssemos comparando o ID. A gente vai fazer o seguinte, gerar final aqui, final aqui, beleza, comparando apenas o ID. Show de bola! E aí agora a gente pode usar e gerar os Gets e Sets aqui sem problema, e eu gosto de usar o Getter aqui, então eu vou só substituir aqui pelo Getter e o Setter.

**[09:27]** Show de bola! Bom, basicamente é isso, então a gente mapeou a nossa tabela Pivot, esse cara vai ficar reclamando até que a gente codifique a nossa entidade principal, e a gente vai fazer na próxima aula e depois também criar o nosso repositório. Espero que vocês tenham gostado, espero que vocês tenham entendido, é um assunto um pouco complexo mesmo, é interessante também que vocês vão olhar na literatura para entender um pouco mais sobre como funciona o Embed ID, Embed Able, relacionamento do JPA. Existe um cara que eu sempre recomendo que é o Vlad Mihalcea, se escreve assim, Vlad Mihalcea. Esse cara era um Core Committer do Hibernate e um Java Champion, então ele fala muito sobre Hibernate e JPA, toda essa camada de persistência com o Java, ele é um mago nesse assunto e eu sempre recomendo também que vocês olharem o blog dele.

**[10:27]** Mas é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Boas-vindas ao módulo](../m12-infrastructure-genres/f330-m12-a01-boas-vindas-ao-modulo.md) · [Criando a entidade jpa da genre](../m12-infrastructure-genres/f330-m12-a03-criando-a-entidade-jpa-da-genre.md) →
