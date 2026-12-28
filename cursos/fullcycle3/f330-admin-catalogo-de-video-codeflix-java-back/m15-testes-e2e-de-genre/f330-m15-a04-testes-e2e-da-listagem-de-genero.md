---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de genre"
aula: 4
titulo: "Testes e2e da listagem de gênero"
duracao: "04:47"
status: transcrita
conteudo_id: 8949
video_id: "6251a220-f33f-493d-83ff-7eeaa2bd1b7c"
temas: []
---

# Testes e2e da listagem de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de genre](f330-m15-testes-e2e-de-genre.md)

← [Utilizando a dsl para os testes e2e de categoria](../m15-testes-e2e-de-genre/f330-m15-a03-utilizando-a-dsl-para-os-testes-e2e-de-categoria.md) · [Testes e2e de get de gênero por id](../m15-testes-e2e-de-genre/f330-m15-a05-testes-e2e-de-get-de-genero-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste da listagem de gênero end-to-end, igual a gente já estava fazendo aqui no módulo. Então, bora lá. Vamos abrir aqui o gênero end-to-end test. A gente já tem aqui a nossa estrutura. É basicamente adicionar os novos métodos. Eu vou surrupiar os métodos de listagem aqui da categoria, porque ele já está bem estruturado. Então, deixa eu copiar. São 1, 2, 3 e aqui já é o get por id. Beleza, então são 3 métodos end-to-end para a parte da listagem. Então, deixa eu colapsar para a gente enxergar melhor aqui. E agora a gente vai ir alterando cada um. Então, vamos garantir que o GenreRepository está vazio. A gente vai criar, na verdade, a gente vai criar gêneros. Então, Given a Genre, o parâmetro aqui é o ativo e o último é a categoria. E a gente vai criar a categoria vazia mesmo, porque na listagem não faz diferença. Beleza, então vamos lá. Ação, Esportes e Drama. Show de bola.

**[01:31]** Nesse aqui, ele vai navegar por todas as páginas de gênero. Então, a gente vai utilizar aqui o page 0 e o per page 1, para que a gente possa ter 3 páginas e a quarta venha vazia. Então, 0 e 1, beleza? Current page vai ser 0, per page 1, total 3 itens na listagem 1. E o primeiro, como a ordenação padrão é por nome ascendente, então o primeiro é ação. Na segunda página é drama. Então, aqui na página 1 é drama. E na terceira página é esportes. Na última é vazio. Beleza. As a catalog admin should be able to search between all genres.

**[02:19]** Então, aqui GenreRepository. Deixa eu copiar o nosso mockup aqui de cima. Trazer aqui para baixo. Vamos trazer aqui para baixo. Opa, aqui para baixo também. Beleza, então ele vai filtrar. Então, se na drama, deveria trazer drama. Beleza. E aí aqui, as a catalog admin should be able to search all genres. Ah, esse cara nem tem, porque ele quer fazer o sort. Beleza, então vamos fazer o sort by name desk. Então, ação, esportes, drama, deve vir o esportes em primeiro, depois drama e depois ação.

**[03:18]** Porque a gente vai estar usando name desk. Beleza. Ah tá, e aqui é listgenres. Listgenres, listgenres e aqui também listgenres. Como o nosso listgenres não existe, a gente vai lá criá-lo agora. E aqui também é GenreRepository. Então vamos lá, assim como a gente tem aqui, vamos copiar, não tem muito segredo, e vamos trazer aqui para parte de gênero. Vamos renomear esses três caras aqui para listgenres. E aqui a gente vai passar genres. Bacana, então agora já está funcionando.

**[04:07]** Vamos executar todos os testes aqui da nossa classe. E, muito possivelmente, deveria passar todos. E agora a gente já tem a parte de listagem, end-to-end testada. Docker, OBS e testes end-to-end. Tá uma demorada. Bom, é isso, todos os nossos testes passaram. Espero que vocês tenham gostado mais dessa aula. Vejo vocês na próxima aula. Tchau, tchau.

---

← [Utilizando a dsl para os testes e2e de categoria](../m15-testes-e2e-de-genre/f330-m15-a03-utilizando-a-dsl-para-os-testes-e2e-de-categoria.md) · [Testes e2e de get de gênero por id](../m15-testes-e2e-de-genre/f330-m15-a05-testes-e2e-de-get-de-genero-por-id.md) →
