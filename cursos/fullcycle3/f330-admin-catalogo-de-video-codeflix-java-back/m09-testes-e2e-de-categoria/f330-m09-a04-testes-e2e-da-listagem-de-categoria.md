---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de categoria"
aula: 4
titulo: "Testes e2e da listagem de categoria"
duracao: "12:28"
status: transcrita
conteudo_id: 8592
video_id: "43b4977a-610e-45ad-a9ed-50aaf8d1bfab"
temas: []
---

# Testes e2e da listagem de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de categoria](f330-m09-testes-e2e-de-categoria.md)

← [Testes e2e da criação de categoria](../m09-testes-e2e-de-categoria/f330-m09-a03-testes-e2e-da-criacao-de-categoria.md) · [Testes e2e de get de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a05-testes-e2e-de-get-de-categoria-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a parte da listagem da categoria. Então, a listagem tem bastante cenários bacanas. A gente vai também criar um método novozinho helper, que é o listCategories, pra gente usar aqui e usar mais de uma vez. Então, vamos lá. Vamos primeiro criar o nosso métodozinho aqui de teste, public void. A gente vai criar o nome dele sendo caso de uso, igual o outro. Então, as a catalog admin, I should be able to page all categories.

**[00:47]** Na verdade, I should be able to navigate to all categories. Beleza. Colocar o teste padrão. Vamos colocar esses dois asserts aqui, pra garantir que não vai rolar nenhum conflito. A gente vai copiar esse given aqui, que a gente vai usar ele. Então, a gente vai colocar três vezes o given aqui. É o seguinte. Filmes. Vamos colocar aqui como nul mesmo. E true. Tá reclamando. Ah, tá. Precisa lançar a exception aqui.

**[01:33]** Filmes, documentários e séries. Beleza. Então, os três ficaram aqui. Então, o que a gente vai testar aqui agora? Vamos testar a parte da listagem. Então, a gente vai criar um métodozinho helper chamado listCategories. E ele vai receber dois parâmetros. O primeiro é a página, que é zero. E o por página, quantas páginas eu quero que retorne. Então, a gente vai colocar um, no caso. Vamos criá-lo então aqui. Ele vai retornar. Por enquanto, vamos deixar void. ListCategories. Então, final int page. Final int per page.

**[02:23]** Bacana. Vamos começar a implementação assim como a gente faz para os outros. Ele é um get. Então, vamos lá. Cadê o nosso getzinho aqui? Vamos copiar, que vai ser bem parecido. Beleza. A diferença é que é o seguinte. Opa. Então, você recebe aqui. Ele não tem id. Então, get. E aqui a gente tem parâmetros a mais. Então, query parâmetro. Quais parâmetros? Page. String.var off. Page. Per page. Beleza.

**[03:10]** Inclusive, tem mais parâmetros que a gente não declarou aqui, mas a gente já pode fazer. Vamos fazer para todos. Vamos lá ver o nosso CategoryController, quais os parâmetros. Eu já até me esqueci. Então, aqui ó. Page per page. Search. Final. String. Search. Sort. Final. String. Sort. Final. String. Direction. Beleza. Deixa eu quebrar uma linha aqui para não ficar muito ruim para vocês enxergarem. Beleza. Então, sort.

**[03:55]** E aqui é o dir. Aqui não precisa do string, porque ele já é uma string. Aqui é o sort direto. E aqui é o direction. Direction. Show de bola. E aí o que a gente pode fazer é retornar direto essa listagem aqui, tá? A gente nem precisa assinar uma variável, a gente vai retornar ela direto. Para usar nos Assets lá em cima, nos métodos. Eu vou criar um método sobrecarga aqui, ó. Que é para facilitar só recebendo a página mesmo. Page per page, tá? Page view per page. Beleza.

**[04:40]** Return list categories page per page string vazia. E aí string vazia. String vazia. Beleza. O que ele está reclamando aqui? Unhandle OSF. A gente tem que trazer para tudo. Fizemos aqui o nosso método Zimhelper para listar categoria. E é aqui agora que a gente começa a fazer os Assets. O que a gente espera do retorno dessa nossa listagem de categorias. Então vamos lá. Vamos começar aqui com endExpect status is ok. Então endExpect JSONPath.

**[05:30]** Então vamos esperar aqui. CurrentPage equal to, tem que usar do matchers do hamcrest. Equal to 0. Então, 7 que importa. Beleza. Agora a gente pode esperar que perPage é igual a 1. E a gente pode esperar que o total seja 3. Foram 3 que a gente persistiu no banco. E a gente pode esperar que dentro dos itens a gente tenha a quantidade de 1.

**[06:16]** Que é o que a gente paginou. E dentro dos itens em si o item 0.name seja igual ao documentários. Afinal a ordenação padrão é por name e ask. Então o primeiro vai ser documentários que começa com D. Perfeito. Vamos copiar e seguir aqui a paginação. Então agora eu estou na página 1. Eu continuo com 1 por page 1. Então essa página agora é 1. PerPage continua 1. Total 3. Quantidade 1. Só que agora ele é o filmes. E aí vamos colar de novo estando na página 2. CurrentPage 2.

**[07:04]** PerPage 1. Total 3. Item 1. E agora é o séries. E a gente pode criar mais um falando na página 3. Então currentPage 3. Só que ele vai ter um size de 0. Que agora ele retorna vazio. A gente já não tem mais nada. Então vamos executar esse nosso testezinho. E além desse teste. A gente vai criar os outros também. Que é o teste testando a busca. E testando a ordenação. Vamos mudar. Vamos fazer uma ordenação por descrição desk. Pra ser bem diferente. Com uma outra propriedade inclusive. Do que o padrão que é name e ask. Então vamos testar aqui. Garantir que está funcionando também. Vamos deixar esse testezinho passar. E a gente já começa a fazer esses outros dois testes. E depois roda tudo de uma vez.

**[07:51]** Então está aqui. Beleza. Passou. Show de bola. Esse aqui é um testezinho bem completo. Vamos copiar ele aqui. Vamos colar aqui embaixo. E agora é. A gente até pode remover. A gente não precisa de tudo isso. Beleza. Vamos mudar o nome. Admin. I should be able to. Search. Between. All. Categories. Então tem as minhas categorias aqui. E aí eu vou passar agora. Só um search aqui. Espero que venha só filme. Vamos deixar tudo minúsculo mesmo. Filme. E aí eu vou criar um outro métodozinho. Helper aqui. É um método que recebe apenas uma string. Search.

**[08:38]** Então. Página. Na verdade não receber a página é ruim também. Então ele é um métodozinho helper. Porque ele recebe os três primeiros caras. Page per page. Search. Beleza. Então. Página zero. Por páginas um. Beleza. Então current page zero. Per page um. Total. Eu quero que volte um apenas. Porque é o único que vai dar net com fio. E eu quero que seja aqui o filme. Então. É o que mais faz sentido. Beleza. Agora eu vou copiar esse aqui. Vou pôr aqui para baixo.

**[09:24]** E a gente vai mudar o nome. Então. As a category admin. I should be able to. Search. All categories. By. Description. Desk. Então aqui eu vou tirar o filtro. E vou colocar. Search. Description. E. Direction. Desk. Então agora não tem filtro algum. Eu estou trazendo a página zero. Por página um. A gente até pode colocar aqui três. Vamos trazer tudo. Então. Por página três. Página zero. Per page três. Total três. Has items três. E aí a gente faz o assert aqui com os nomes. Então. O zero.

**[10:09]** Como é descrição. Vamos ter que criar aqui. Description. Do filmes. Vamos colocar como C. Os documentários. Vamos colocar como Z. E das séries. Vamos colocar como A. Apenas para facilitar. Então. O primeiro. Vai ser séries. Porque aí começa com A. Depois é o filmes. E depois é documentados. Que é com Z. Então. Um e dois aqui. Beleza. Vamos executar então. Todos os testes aqui da nossa classe. Para garantir que não tem nenhum quebrado. E aí a gente praticamente já fez o teste completo. Da listagem também. Testamos. Uma listagem paginada. Testamos filtrando. E testamos ordenando para uma outra propriedade.

**[10:54]** Que no caso é a descrição. E com uma outra direção. Que no caso é Desk. E não ASCII. Ficou de boa. Vamos deixar passar. Pã pã pã. Beleza. Executando. Opa. We should give description. O primeiro. Vamos ver aqui. Como é que ele voltou. Vamos descer. Zero. Deveria ser Names. Mas. Ah. Pera aí. Aqui a gente colocou Desk. Então. O primeiro é Z. Documentários. Depois é Filmes.

**[11:42]** Depois é Séries. Filmento. Que era Desk. Agora vai passar. Beleza. Vamos ver. Pã pã pã.

---

← [Testes e2e da criação de categoria](../m09-testes-e2e-de-categoria/f330-m09-a03-testes-e2e-da-criacao-de-categoria.md) · [Testes e2e de get de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a05-testes-e2e-de-get-de-categoria-por-id.md) →
