---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 12
titulo: "Implementando o caso de uso de get de genre por id"
duracao: "05:42"
status: transcrita
conteudo_id: 8711
video_id: "5b252b35-2c67-4deb-9f63-70c8bd1a7c0f"
temas: []
---

# Implementando o caso de uso de get de genre por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Testes unitários do caso de uso de get de genre por id](../m11-usecases-de-genre/f330-m11-a11-testes-unitarios-do-caso-de-uso-de-get-de-genre.md) · [Testes unitários do caso de uso de listagem de genre](../m11-usecases-de-genre/f330-m11-a13-testes-unitarios-do-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula passada a gente fez os testes unitários, né, do GetGeneralById. E nessa aula a gente vai criar de fato o nosso caso de uso, né. Então vamos lá. Vamos abrir o application, search, main, java, general. Vamos criar um novo package chamado retrieve. Aí agora a gente criou um outro package chamado get, e a gente vai então criar aqui, primeiro de tudo, o general output. Tá, então esse cara vai ser o resultado final do nosso GetById, ele é um record. Ele então tem um string id, string name, boolean isActive, ele tem também uma listagem de categorias.

**[00:52]** Deixa eu só ver o negocinho aqui, como é que tá, isActive, beleza. Então, ele tem uma listagem de string de categorias, instant created at, instant updated at e instant deleted at. Tô de bola. Legal, então new general output, e aqui a gente vai começar a preencher.

**[01:50]** E esse aqui a gente vai fazer o map. A gente vai coletar esse cara pra uma lista de string, né, então, legal. Aí, general.createdAt, general.updatedAt, general.deletedAt. Tô de bola. Já temos o nosso output, agora a gente precisa gerar então o nosso GetGeneralByIdUseCase. Vamos lá, ele é uma classe abstrata, ele vai estender de UnaryUseCase, ele recebe uma string e retorna o general output.

**[02:50]** Legal, agora a gente então vai criar a nossa implementação, né, então default GetGeneralByIdUseCase. Tô de bola, vamos colar isso aqui, esse cara estende GetGeneralById, aqui vamos colocar final, a gente já sabe que precisa ter o GetGeneralById. Get, opa, GetGeneralById, legal. Vamos colocar então aqui final, object requires non-null, tô de bola. E aqui a gente vai retornar então, general.output.from.this.general.gated.findById, general.id.from.aid, só que na verdade não é assim.

**[03:51]** A gente vai retornar, retornar este cara e passar o from como method reference pro map. Legal, or else, row, not found, exception aqui. A gente até pode lançar direto o new NotFoundExceptionAggregate, que é o nosso general.class e o identifier, né, que é o nosso queridinho aqui.

**[04:38]** Vamos colocar pra uma variável, a.general.id, final.var, a gente passa o a.general.id aqui pra frente, legal. Beleza, então, o que tá faltando, vamos ver, quem é esse NotFound, ah tá, falto, não, peraí, ah tá, é que na verdade é o if, tô de bola. Vamos voltar lá no nosso testezão, general.get esse cara, agora ele já não tem mais nenhum erro, vamos executar o teste, garantir que tá tudo passando.

**[05:25]** E excelente, os nossos dois testes passaram, vamos rodar todos os testes de application aqui de novo, né, só pra garantir que ainda tá tudo em cima, e excelente, tudo em cima. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de get de genre por id](../m11-usecases-de-genre/f330-m11-a11-testes-unitarios-do-caso-de-uso-de-get-de-genre.md) · [Testes unitários do caso de uso de listagem de genre](../m11-usecases-de-genre/f330-m11-a13-testes-unitarios-do-caso-de-uso-de-listagem-de.md) →
