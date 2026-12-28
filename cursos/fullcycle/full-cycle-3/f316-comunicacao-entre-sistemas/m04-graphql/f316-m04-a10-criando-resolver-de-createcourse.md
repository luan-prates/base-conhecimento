---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 10
titulo: "Criando resolver de CreateCourse"
duracao: "03:52"
status: transcrita
conteudo_id: 9890
video_id: "0bb0ac8d-f45b-4dfa-b5a4-8dafecd1fa37"
temas: []
---

# Criando resolver de CreateCourse

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Implementando CourseDB](../m04-graphql/f316-m04-a09-implementando-coursedb.md) · [Implementando QueryCourses](../m04-graphql/f316-m04-a11-implementando-querycourses.md) →

## Transcrição

**[00:00]** Bom pessoal, agora o que a gente vai fazer? A gente vai querer criar o nosso curso aqui. Como que nós vamos criar? Dentro do meu resolver, você vai ver que eu tenho o método createCourse. Porém, lembra que eu tenho aquele resolver onde a gente injetou o categório DB? Eu vou ter que injetar aqui também o nosso courseDB. Se eu não injetar o meu course db eu não vou conseguir acessar esse course aqui no meu resolver então agora a gente vai fazer exatamente o que a gente fez no create category a gente dar um um create aqui para a gente e a gente tem um input ponto description vamos ver ah tá, description que ele não era obrigatório, beleza se ele tiver erro ele retorna Caso ele não retorne A gente vai retornar o name O description e o category Eu não preciso retornar agora Porque eu estou criando apenas o curso Legal?

**[01:16]** Então criamos aqui o nosso resolver de category De course Agora o que eu preciso fazer? Eu preciso ir aqui no meu server e lembra que nós tínhamos o Category DB? Eu vou ter que criar o meu Courses DB, obviamente, e aqui embaixo no meu Resolver eu vou injetar o meu Courses DB também, que nem eu tinha feito com o meu Category. Outra coisa que eu preciso fazer eu vou fazer antes de dar pau é criar a nossa tabela então eu vou colocar create table courses onde eu tenho id, string name, string description opa name, string description, string category id, string, description, string, category, id, string.

**[02:10]** Beleza? E agora que eu criei, eu vou rodar a minha aplicação novamente. E agora que eu for rodar a minha aplicação eu vou criar minha mutation tá de categoria de cor se né eu vou colocar aqui ó mutation create cor se eu vou colocar create cor se onde eu tenho um input e esse input vai ter o que? O name do course, que eu vou chamar de full cycle, description do course, que eu vou chamar the best, e eu vou colocar aqui o category ID, que eu vou pegar o ID dessa categoria aqui, legal?

**[03:04]** CategoryId, que eu vou pegar o ID dessa categoria aqui. Legal? Que vai ser essa aqui para a gente. Beleza. E agora, depois que a gente fez isso aqui, eu posso simplesmente retornar o que eu quero, que é o ID e o name do meu course, por exemplo. E agora eu vou rodar vou colocar create corte e criou o meu curso aqui ó e dm e o site aqui pra gente legal a próximo vídeo vamos fazer a mesma coisa tá pro quer recort? Então, vamos nessa aí, porque ainda tem um detalhe que a gente vai ter que falar, galera. Vai ter um detalhe que a gente vai ter que falar.

**[03:51]** Segura aí.

---

← [Implementando CourseDB](../m04-graphql/f316-m04-a09-implementando-coursedb.md) · [Implementando QueryCourses](../m04-graphql/f316-m04-a11-implementando-querycourses.md) →
