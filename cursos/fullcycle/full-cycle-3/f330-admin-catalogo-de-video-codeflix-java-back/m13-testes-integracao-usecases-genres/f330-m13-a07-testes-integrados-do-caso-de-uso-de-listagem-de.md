---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração Usecases Genres"
aula: 7
titulo: "Testes integrados do caso de uso de listagem de gêneros"
duracao: "03:23"
status: transcrita
conteudo_id: 8811
video_id: "02ea93cd-aa3b-4964-99da-c776af7320e1"
temas: []
---

# Testes integrados do caso de uso de listagem de gêneros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração Usecases Genres](f330-m13-testes-integracao-usecases-genres.md)

← [Testes integrados do caso de uso de atualização de genero](../m13-testes-integracao-usecases-genres/f330-m13-a06-testes-integrados-do-caso-de-uso-de-atualizacao.md) · [Criando controller de gênero](../m14-api-de-genre/f330-m14-a01-criando-controller-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai testar o último caso de uso, que é o do listar gêneros. Então, bora lá. Vamos fazer assim como a gente fez para os demais. Vamos lá em cima, abrir o retrieve list e copiar o nome aqui. O nosso caso de uso integrado de listar gênero vai ser um pouquinho mais simples. Por quê? Porque o grosso da lógica a gente testou lá no Gateway. Lembra que a gente fez já a paginação, a busca por termos, etc. Então, a gente não precisa ficar repetindo o teste aqui. Por isso, a gente vai deixar ele mais simplista. Então, vamos lá. Vamos fazer o seguinte. Vamos copiar tudo aqui. A gente vai utilizar um método preenchido e um método vazio, que já é suficiente, porque a gente já teve os asserts em outros lugares. Então, isso aqui sai fora. Esse cara aqui é auto-wired. Beleza. Esse cara aqui, abstração. O Gateway a gente vai injetar ele também. Show de bola. E a gente vai também usar o general repository aqui. Beleza. Auto-wired. Show de bola. Então, com esses três caras a gente já pode começar a verificar. Beleza. Então, esses caras a gente precisa persisti-los. Então, já tem

**[01:40]** uma listagem ali, ação e aventura. A gente vai chamar general repository.saveallandflush. E aí, vamos passar aqui. genus.string.mapgeneraljpeentity. Vamos converter para jpentity. ToList e ponto vírgula. Para a gente poder persistir toda a informação aqui. Beleza. Uma vez persistido, a gente vai vir aqui. Isso aqui não precisa mais. Isso aqui era parte do mock atual e o find all também não precisamos mais verificar esses caras. E os itens, como tem o lance da ordenação, a gente vai fazer igual a gente já aprendeu. assertTrue.size é igual igual ao ponto size deste cara e o esperado contém all deste aqui. Bacana. O próximo é o vazio. Então, ele é bem mais simples. Esse cara a gente só tira aqui. Beleza. Esse cara também. AssertEquals é uma lista vazia. E nesse último cara aqui, throwsRandomException, a gente nem precisa dele, porque ele não vai fazer diferença nesse caso. Talvez lá quando a gente for testar a camada de API, porque daí vai cair no exception handler. Aí faz sentido. Aqui não vai fazer muita diferença. Show de bola. Executamos os testes. Os testes passaram. Tudo está funcionando. Perfeitamente integrado. Espero que vocês tenham gostado desse módulo que foi um pouquinho mais rápido. Vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de atualização de genero](../m13-testes-integracao-usecases-genres/f330-m13-a06-testes-integrados-do-caso-de-uso-de-atualizacao.md) · [Criando controller de gênero](../m14-api-de-genre/f330-m14-a01-criando-controller-de-genero.md) →
