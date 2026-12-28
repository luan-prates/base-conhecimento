---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de categoria"
aula: 6
titulo: "Testes e2e de atualização de categoria por id"
duracao: "07:30"
status: transcrita
conteudo_id: 8594
video_id: "092aa0c3-b29c-4ee7-93cf-b89164755d9c"
temas: []
---

# Testes e2e de atualização de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de categoria](f330-m09-testes-e2e-de-categoria.md)

← [Testes e2e de get de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a05-testes-e2e-de-get-de-categoria-por-id.md) · [Testes e2e de delete de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a07-testes-e2e-de-delete-de-categoria-por-id.md) →

## Transcrição

**[00:00]** Olá! Sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste de update de categoria por ID end-to-end. Então, vamos lá na nossa classezinha aqui de teste end-to-end. A gente vai colapsar pra vocês enxergarem melhor. E aí eu vou fazer o que? Eu vou copiar esse get por ID aqui. Vou colar aqui embaixo. E aí a gente vai começar o testezinho aqui. Então, as a category admin, I should be able to update a category by its identifier. Ok. Então, vamos aqui ó. Given a category.

**[00:45]** E a gente vai mudar aqui pra, vamos criar como inglês. Movies, sem descrição. E ok, ativo. E aí a gente vai usar esses caras pra atualizar. A gente nem precisa ter aqui o retrieve. A gente não vai usar esse cara. A gente vai usar o ID aqui. Mas a gente vai usar o ID para chamar o updateCategory. Esse cara também nem precisa ter um método DSL de suporte. Então, vamos lá no postezinho, só vamos copiar. E given a category, a gente vai copiar esse cara. Ele só precisa disso aqui.

**[01:31]** Então, eu vou colar aqui. Ele é um updateCategoryRequest. Expected name, expected description, expected is active. Aqui é true. Beleza. Então, aRequestBody, ele vai ser um put. Categories, um put pro ID. Beleza. Perform, eu não quero ver esse cara. Ele não vai ser, ele vai ser um isNotNoContent. Ok. E aí agora a gente vai usar o CategoryRepository pra fazer um findByID.

**[02:16]** FindByID. ActualID.getValue.get. E aí final, var, actual. Category aqui e a gente vai fazer as verificações aqui em cima. Então, isActive, getCreatedAt, getCreatedAt, getDeletedAt. Beleza. Vamos ver o que ele tá reclamando aqui. Algum lugar faltou ponto e vírgula. Aqui, faltou ponto e vírgula. Além disso, eu vou deixar ele rodando aqui, mas a gente já vai criar os outros dois caras que é inativar uma categoria e ativar uma categoria.

**[03:01]** Então, eu vou criar um testezinho específico pra esses dois. Então, vamos lá. GetACategoryCosminha should be able to inactivate a category by its identifier. Então, given a category que vai estar ativa true, eu vou até fazer o seguinte. Eu vou deixar esses caras aqui. A gente vai usar, porque eu não quero... Olha, o teste quebrou ali. A gente já vai ver o que quebrou. Mudar a descrição. O que eu vou mudar é apenas o isActive. Então, eu vou deixar ele como true aqui, pra criar como ativo e passar pra inativo.

**[03:47]** Então, aqui ele vai, beleza, fazer o put, vai passar pra inativo. O nome não vai mudar. E aí, ele vai verificar aqui. Então, assertNotNull. E o isActive vai ser falso, como a gente estava falando aqui em cima. Então, beleza. Vamos ver o que quebrou aqui. Expected no content. Perform a request. But was 200. Vamos ver como é que está o nosso category API. Update. Ah, é 200. A gente está retornando no OK. Deixa eu ver como é que está a implementação aqui, pra eu me lembrar. UpdatedById.

**[04:32]** E retorna OK deste cara. Ah, tá. Então, a gente está retornando no OK. Então, isOK aqui. E isOK. isOK aqui. Beleza. Eu vou aproveitar e já vou criar o método IShouldBeAbleToActivate. Então, é o contrário. A gente cria inativo e ativa ele. Então, true, false. E aí, ele assertNull aqui. IShouldBeAbleToActivateCategory. Foi de bola. Vamos rodar todos os testes aqui da nossa classe.

**[05:18]** Porque a gente criou três novos, corrigi um. E vamos ver se vai estar tudo passando bonitinho. Vamos lá, vamos lá. Beleza, passou, passou, passou. E dois quebraram. Vamos ver o que estes caras estão quebrando. ExpectedNull, but was a categoria mais assistida. IShouldBeAbleToActivate.

**[06:05]** A categoria mais assistida. Cadê? IShouldBeAbleToUpdate. Vamos ver o que este aqui quebrou. ExpectedNull. Vamos ver. Ah, getDescription, não. GetDeletedAt. Acabou passando aqui, a gente não viu. GetDeletedAt, deixa eu atualizar aqui. O primeiro método, GetDeletedAt. O segundo, DeletedAt. O terceiro, DeletedAt.

**[06:52]** Aê, bacana, agora vai. Acabou passando no autocomplete do IntelliJ. Ainda bem que temos os asserts bem ricos. E muita gente que não faz os asserts ricos, como este. Faz um assert muito simples. Asserta só a propriedade que quis mudar. E acaba que você não vê essas falhas. Então, vamos lá. Beleza, beleza, excelente. Então, todos os testes aqui de update passaram. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes e2e de get de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a05-testes-e2e-de-get-de-categoria-por-id.md) · [Testes e2e de delete de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a07-testes-e2e-de-delete-de-categoria-por-id.md) →
