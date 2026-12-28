---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 1
titulo: "Boas-vindas ao módulo"
duracao: "04:44"
status: transcrita
conteudo_id: 8788
video_id: "11f8e813-79c4-40f6-a4e2-d0e1b886a419"
temas: []
---

# Boas-vindas ao módulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Implementando o caso de uso de listagem de genre](../m11-usecases-de-genre/f330-m11-a14-implementando-o-caso-de-uso-de-listagem-de-genre.md) · [Criando a entidade jpa pivo genre categories](../m12-infrastructure-genres/f330-m12-a02-criando-a-entidade-jpa-pivo-genre-categories.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e bem-vindos ao módulo 10, o novo módulo que a gente vai trabalhar com a infraestrutura de gênero. Apenas para vocês recordarem, quando a gente fala de camada de infraestrutura, o que a gente está falando? Estamos falando da camada que tem as implementações dos gators e as implementações podem ser variadas. Normalmente a gente usa repository para acessar um banco de dados, um data source persistente, a gente pode usar o sufixo client, que normalmente é um client HTTP, a gente pode usar filesystem, que normalmente lê alguma coisa que está no próprio servidor, como se fosse um arquivo.

**[00:48]** Existem várias implementações de gators, que é o que fica na infraestrutura, assim como as camadas de entradas também, web interfaces, message brokers, toda essa camada de entrada fica na infraestrutura, passa por interface adapter, vai para a camada de caso de uso, que pode passar por outra interface adapter para ir para uma camada de gateway. Então isso tudo fica dentro da infraestrutura e eu gostaria de ressaltar aqui que na camada de gênero a gente tem o nosso primeiro relacionamento com outro agregado, então gênero se relaciona com categoria, são dois agregados raiz que temos aqui no nosso domínio dentro dos WDD, então o relacionamento entre eles se dá de muitos para muitos, então um gênero pode ter muitas categorias, assim como uma categoria pode ter muitos gêneros, então o que seria isso?

**[01:46]** Então, por exemplo, gênero ação pode estar dentro da categoria filmes, assim como documentários também pode estar dentro do gênero ação, e aí o gênero ação logo tem duas categorias, então um gênero com muitas categorias, mas eu também posso ter um outro gênero, não só serial killers, dentro de documentários, dentro de séries, então eu começo a ter uma categoria para muitos gêneros também, esse é um relacionamento many-to-many. E como que a gente faz para mapear dentro de um ORM, ou até mesmo no banco de dados, um relacionamento de many-to-many? Seria adicionando uma tabela categoria e de uma coluna categoria e de dentro da tabela de gênero, seria adicionando então uma coluna gênero e de na tabela de categorias?

**[02:44]** Não é possível, porque como é muitos para muitos, não dá para ter uma única coluna categoria e de, e também não dá para ficar criando coluna dinâmica, categoria e de 1, categoria e de 2, categoria e de 3, não é viável. Então, para fazer isso acontecer, precisamos de uma tabela intermediária, que chamamos de uma tabela pivô, que faz o meio de campo entre o relacionamento das duas tabelas, que a gente vai chamar de gêneros-categorias. Então, a grosso modo, na visão de gênero para categoria, é um muitos para muitos, mas na tabela pivô o relacionamento muda, na tabela pivô o relacionamento é de 1 gênero para muitas categorias, mas é de 1 para N na tabela de categorias.

**[03:32]** Então, nessa tabela de gêneros-categorias, a gente vai ter, por exemplo, gênero e de 1, que seria o gênero ação, mapeado para categoria e de 1, que seria a categoria filmes. Gênero e de 1, novamente, ação, mapeando para a categoria e de 2, que seria documentários. Gênero e de 1 para 3, que seria séries. E aí depois eu teria o gênero 2, que é aventura para filmes, aventura para séries, aventura para documentário. Então, isso tudo fica na tabela pivô, e da tabela gênero-categorias, é 1 para muitos. Assim como a tabela gênero-categorias para categoria, é muitos para 1, porque eu tenho aqui na tabela de categorias ação, filme e séries para o mesmo gênero, e vamos ter gênero, gênero, gênero para uma categoria.

**[04:31]** Então, temos essa diferença aí. Bacana? Então, vamos lá pôr a mão na massa e começar a codificar essa nossa aula.

---

← [Implementando o caso de uso de listagem de genre](../m11-usecases-de-genre/f330-m11-a14-implementando-o-caso-de-uso-de-listagem-de-genre.md) · [Criando a entidade jpa pivo genre categories](../m12-infrastructure-genres/f330-m12-a02-criando-a-entidade-jpa-pivo-genre-categories.md) →
