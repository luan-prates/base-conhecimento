---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 6
titulo: "Criando a entidade e o relacionamento jpa de video genre"
duracao: "08:17"
status: transcrita
conteudo_id: 9657
video_id: "a04a2e38-4b0e-4755-a9c7-f104f3fa9d45"
temas: []
---

# Criando a entidade e o relacionamento jpa de video genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Criando a entidade e o relacionamento jpa de video category](../m24-infrastructure-de-video/f330-m24-a05-criando-a-entidade-e-o-relacionamento-jpa-de.md) · [Criando a entidade e o relacionamento jpa de video castmember](../m24-infrastructure-de-video/f330-m24-a07-criando-a-entidade-e-o-relacionamento-jpa-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje nós vamos fazer o relacionamento de vídeo com Genre, que são os gêneros. Então, bora lá! Assim como da categoria, vai ser muito próximo, então a gente vai precisar de um VideoGenreID, igual fizemos para a categoria aqui, e vamos precisar de um VideoGenreJPAEntity. Então bora lá, vamos criar aqui o VideoGenreID, esse cara é o arroba Embedable, ele implementa Serializable, importante, todo Embedable precisa implementar um Serializable, e ele tem dois caras aqui, que é um UUID do Vídeo e um UUID do Gênero, GenreID, ColumnNameVideoID, NullableFalse, ColumnNameGenreID, NullableFalse.

**[01:20]** Vamos criar um construtor com os dois, e vamos criar um construtor vazio, Final, e esse construtor é privado. A gente vai agora criar o FactoryMethod, então VideoID, FromFinal, VideoJPA, opa, na verdade a gente só precisa das Strings mesmo, UUID, e Final, UUID, GenreID, Return, New, passando os dois.

**[02:07]** Bom, vamos precisar aqui do equals e hashCode, importantíssimo, vamos precisar aqui dos getters e setters, opa, dos getters e setters, bacana, e é isso, então o UUID é simples assim. Agora vamos voltar aqui para a persistência para criar o VideoGenreJPAEntity, aí, perfeito.

**[03:01]** Então, ArrobaTable e ArrobaEntity, o nome da entidade será VideoGenre, e o nome da tabela será VideoGenres, a gente vai ter o VideoGenreID como identificador, e EmbedID, vamos ter aqui um relacionamento com a VideoJPAEntity, que ele é um ManyToOne, muitos para um, FetchType Lazy, e ele é um Maps, e ele tem o MapsID da propriedade VideoID que foi embedada lá.

**[03:58]** Vamos precisar de um construtor vazio, vamos precisar de um construtor com todos os parâmetros, e este cara pode ser privado. Vamos precisar de um FactoryMethod, VideoGenreJPAEntity.from, FinalVideoJPAEntity e FinalGenreID, bacana, Return New VideoJPAEntity, Video.getID e UUID.from, opa, na verdade, VideoGenreID.from.UUID e UUID.fromGenre.getValue, e aí depois a gente vai passar o próprio vídeo, entendeu?

**[04:57]** É basicamente chamar esse construtor aqui, que ele passa o VideoGenreID que a gente está criando aqui, para criar a precisa do ID do vídeo e precisa do UUID do gênero, que no caso precisa ser como UUID, e ele está aqui como uma String. Esse encapsulamento poderia estar feito aqui dentro também, receber uma String e converter, mas pode ser meio perigoso, então a gente já fala aqui do ponto de vista de quem está chamando essa classe, precisa explicitamente passar um UUID, fica a carga de quem está chamando converter de alguma maneira. Beleza, então basicamente é isso que a gente precisa aqui, agora a gente precisa dos outros carinhas, então getters e setters, equals e hashCode aqui, e aí perfeito, devidamente gerado.

**[05:55]** Agora vamos até o vídeo e criar o relacionamento com eles, então aqui, a gente vai fazer algo muito parecido, então eu vou copiar aqui, vamos colar GenresMappedByVideo, e é VideoGenre MappedByEntity, vamos duplicar e falar que o Genres inicia com 3, no privado ele também vai iniciar com 3. No construtor from aqui, a gente está chamando este privado, ok, e aí aqui, a gente vai pegar getGenres, addGenre, esse cara não existe, então vamos criá-lo aqui, vai ser muito igual a esse aqui, então vou só copiar, só que ele recebe um GenreID, e ele instancia um VideoGenreMappedByEntity e seta dentro de Genres, aí show de bola.

**[07:19]** Aqui agora, da mesma forma, a diferença aqui é getGenres, que a gente ainda não criou, então vamos criar esse getter e setter aqui, agora lá em cima, getGenresString, GenreID from getGenreID, show de bola. Então já fizemos o add, já fizemos isso aqui, no toAggregate, já setamos aqui também no FactoryMethod, na hora de preencher a entidade, beleza, aqui também foi inicializado um capacite small de 3, ok, perfeito, então é isso, o relacionamento já está criado, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade e o relacionamento jpa de video category](../m24-infrastructure-de-video/f330-m24-a05-criando-a-entidade-e-o-relacionamento-jpa-de.md) · [Criando a entidade e o relacionamento jpa de video castmember](../m24-infrastructure-de-video/f330-m24-a07-criando-a-entidade-e-o-relacionamento-jpa-de.md) →
