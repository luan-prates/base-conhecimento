---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases cast members"
aula: 7
titulo: "TDD e usecase de listar os cast members"
duracao: "08:00"
status: transcrita
conteudo_id: 8068
video_id: "84ecfdb7-9df1-4885-8286-cc6eeef832a5"
temas: []
---

# TDD e usecase de listar os cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases cast members](f338-m16-use-cases-cast-members.md)

← [TDD e usecase de listar o cast member pelo id parte 2](../m16-use-cases-cast-members/f338-m16-a06-tdd-e-usecase-de-listar-o-cast-member-pelo-id.md) · [TDD e usecase de listar os cast members parte 2](../m16-use-cases-cast-members/f338-m16-a08-tdd-e-usecase-de-listar-os-cast-members-parte-2.md) →

## Transcrição

**[00:00]** Vamos agora trabalhar no nosso próximo teste, que vai listar os registros paginados. E agora a gente vai fazer uma lógica aqui para reaproveitar algumas coisinhas, que é interessante. Sempre que você ver que pode aproveitar algo, faça isso. Continuando com o CTRL J, a gente nomeia o BASH. Coloca pra cima. Agora a gente vai criar então o nosso list categóricos. Lembrando que você pode ter dois use cases. Um que lista todas as categorias e outro que trabalha com paginação. Como eu vou trabalhar apenas com paginação, então eu vou utilizar só esse. Obviamente aí você pode ver o use case pra cada um. Então agora é o listCastMembers. No plural, só mudou o S aqui. Bastante cuidado pra não confundir. Teste criado.

**[00:47]** Vamos para a prática. Então, como de prática, use case, recebem listCastMembers, use case. Vamos definir o nome space desse cara. Use case. Beleza. Vamos criar essa implementação.

**[01:32]** Vamos dentro de core. Use case. Vamos dentro de CastMembers. CastMembers. Perfeito. Copiar aqui. Cadê esse outro? Pelo menos até aqui. A gente na browser já aproveita um pouco aqui o que já tinha. E aqui agora é o listCastMembers. Precise. A gente já tem o repositor. Perfeito. Aqui já está previamente certo, então não tem que ser um corte aqui.

**[02:17]** Deixa eu ver se o name space tá errado. ListCastMembers.useCase. Name space. Core.useCase.CastMembers. Perfeito. Então, core.useCase.CastMembers. Certo. O Doro tá passando ele. Deixa eu ver se o nome da tecla ficou errado também. Ficou. Um erro leva a vários outros erros. Agora sim. Está abrindo. Se eu puxar no ctrl agora abre. Vamos atualizar aqui também. Agora que eu tenho que passar o repositor, eu tenho que fazer o repositor. Então, o repositor.

**[03:03]** O repositor. Agora que eu tenho que passar o repositor, então deixa eu marcar esse repositor. Deixa eu pegar desse aqui. Injeto o nosso repositor no construtor. Porém, agora eu vou chamar o nosso PyGenate. E esse PyGenate aqui. E agora eu acho que eu quero reaproveitar, que é o seguinte. Vou olhar aqui um de general, de categoria, tanto faz. Vou encontrar aqui um de lists. Lists, lists, generals. E eu criei aqui um método que já ajuda bastante pra ter este cara aqui.

**[03:55]** E já ficou um dinâmico interessante, que eu consigo passar inclusive os itens aqui de forma dinâmica. E eu poderia passar outras informações também, como itens total, currentPage, firstPage e etc. O que eu posso fazer? Eu vou jogar aqui dentro de uma Crate, porque eu poderia criar uma classe, estender dessa classe, essa classe se estender de testCase, mas enfim. O que eu posso fazer? Vou dar um ctrl-c nesse daqui. Vou criar uma Crate. E eu reutilizo essa Crate em todos os cases de testes. Aqui dentro de useCase de nossos testes, de unidade de useCase. Vou criar aqui um CodeMaker Crate. Podia ser até um useCase Crate, porque eu poderia ter outros métodos que eu pudesse aproveitar, chamados de useCase.

**[04:41]** useCase Crate. E vamos implementar essa Crate. O nome ficou errado. .php, agora sim. OurNameSpace é testes. Ficou dentro de unit, dentro de useCase. Crate com o nome de useCase Crate. Aí tudo que eu pudesse aproveitar entre os nossos testes de unidade, eu jogo para cá. Como, no caso, o nosso mockPageManager.

**[05:27]** Importo o nosso mocker aqui. E simples. Agora, eu venho neste nosso teste daqui. Importo o nosso mocker também. Vou fechar aqui para não esquecer. Agora, eu venho neste cara daqui, e utilizo essa Crate. Use é a nossa useCase Crate. E nela, agora, eu já tenho aqui o nosso mockPagination. Eu posso, inclusive, passar os itens de forma dinâmica. Isso ajuda demais. Eu poderia, agora, até reescrever os outros métodos, os nossos testes, para utilizar esse mesmo cara aqui, mas é interessante a gente saber que tem essas opções. Então, aqui.

**[06:19]** Eu deixo o método paginate, que é o nome que tem que ter lá. Garanto que ele foi chamado de alguma vez. E aqui, eu retorno o nosso mockPagination, que é esse cara que a gente acabou de criar. Eu faço disso. mockPagination. E, voilá! Simplesmente teve mais para a gente, agora. Perfeito! Perfeito, perfeito, perfeito! Em todos os lugares, depois, se eu quiser fazer isso, basta simplesmente excluir esse método lá, utilizar a Crate, e desacelerar. Então, beleza! Vou ver o que mais a gente ainda pode fazer. Posso, inclusive, garantir que passou os parâmetros.

**[07:05]** E, para isso, para a gente garantir que passou os parâmetros, é até interessante fazer aqui um teste já com o space. Ou seja, eu verifico se passou os parâmetros, filtros, etc. Isso eu mostrei lá no módulo de genres, onde eu mostrei a gente faz o teste dessa forma aqui, e eu também faço um space para verificar se passou todos os nossos parâmetros. Filtros, etc. Beleza! Está certo! Vamos ver o que mais a gente ainda pode fazer aqui. Eu vou criar o nosso método execute. Para isso, estou usando o nosso teste para obrigar aqueles caras. Use case, execute. E, por hora, está pronto. O que a gente vai fazer agora nas próximas aulas, eu já criei o Ditio, vou elevar os retornos, e é isso aí.

**[07:59]** Bora!

---

← [TDD e usecase de listar o cast member pelo id parte 2](../m16-use-cases-cast-members/f338-m16-a06-tdd-e-usecase-de-listar-o-cast-member-pelo-id.md) · [TDD e usecase de listar os cast members parte 2](../m16-use-cases-cast-members/f338-m16-a08-tdd-e-usecase-de-listar-os-cast-members-parte-2.md) →
