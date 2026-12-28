---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 2
titulo: "Criando as migrations da entidade categoria"
duracao: "03:56"
status: transcrita
conteudo_id: 8417
video_id: "815314dd-f377-49d5-96d4-d1dbbc9bbe5c"
temas: []
---

# Criando as migrations da entidade categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Criando a entidade jpa da categoria](../m06-infraestrutura-e-categoria/f330-m06-a01-criando-a-entidade-jpa-da-categoria.md) · [Criando o jpa repository da categoria](../m06-infraestrutura-e-categoria/f330-m06-a03-criando-o-jpa-repository-da-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula passada a gente criou uma entidade JPA que o Hibernate vai utilizar para manipular as informações com a moda de persistência. E agora a gente vai criar um Migration para essa entidade, que é o Migration do Flyway para que o Flyway execute e crie a nossa tabela no banco de dados, tá bom? Vamos lá, search main resources migrations, a gente tinha deixado alguns migrations mods aqui da última vez, o undo ele dropa, o category tá ok, e aqui o initial a gente tem esses caras aqui que eu vou remover e vou passar novos caras aqui. Então quem que a gente vai colocar aqui na nossa tabela de categoria? Ela vai ter um ID, a gente vai mapear como varchar 36, que é a quantidade de caracteres que tem no nosso UUID, e ela vai ser not null e a gente já vai definir como um primary key aqui.

**[01:03]** Este primary key já informa para o MySQL que essa é a chave primária que precisa criar uma unique em cima desse nosso atributo, e uma própria unique já é um index, então a gente não precisa criar um index redundante aqui. Beleza, a gente vai ter o name, que ele também é varchar, só que ele é 255, not null. A gente vai ter o description, só que ele é 4000 e pode ser nulo. A gente vai ter o active, que ele é o tipo boolean. Nas versões mais recentes do MySQL o tipo boolean funciona normal, antigamente a gente usava o tinyInt de 1, que seria 1 e 0, mas aqui como ele já funciona vamos utilizar boolean, not null e default true, ou seja, por padrão ele é true, mas a gente sempre vai passar um valor aqui.

**[02:04]** Vamos criar então o createdAt, esse cara é um dateTime com a precisão de 6 casos depois dos segundos e ele é not null. Beleza, agora o updatedAt, a mesma coisa, e por último o deletedAt, e esse cara é nullable. Feito isso, como é que a gente executa as migrações? Vou colocar aqui null porque ele é nullable. Como é que a gente executa as migrações? Vamos até o terminal, aqui a gente vai utilizar .gradle, flywayMigrate, ele vai dar um problema porque a gente já tem um cara, lembra que eu ensinei pra vocês na aula de flyway sobre o checksum, então ele já tem um cara executado.

**[03:08]** O que eu vou precisar fazer agora? Como aquilo que a gente foi executado não é o script que a gente quer, eu vou utilizar o flywayClean para que ele limpe o banco de dados local, então se eu for aqui no meu datagrip, ele tem aqui o último script, só que ele deletou tudo, então tome muito cuidado com o flywayClean. E agora sim a gente vai utilizar o flywayMigrate, se a gente for lá no nosso banco de novo, ele vai ter criado a nossa tabela categoria com todas as informações aqui, tá vendo, o boolean virou o timeInt e o nosso migration está prontinho. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade jpa da categoria](../m06-infraestrutura-e-categoria/f330-m06-a01-criando-a-entidade-jpa-da-categoria.md) · [Criando o jpa repository da categoria](../m06-infraestrutura-e-categoria/f330-m06-a03-criando-o-jpa-repository-da-categoria.md) →
