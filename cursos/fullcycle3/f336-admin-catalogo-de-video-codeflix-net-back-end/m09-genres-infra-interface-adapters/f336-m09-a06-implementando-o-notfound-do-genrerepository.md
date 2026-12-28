---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 6
titulo: "Implementando o NotFound do GenreRepository"
duracao: "06:59"
status: transcrita
conteudo_id: 8390
video_id: "a588b63d-a29b-4bff-affb-f1ce6ac6ef4c"
temas: []
---

# Implementando o NotFound do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando o GetGenre do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a05-implementando-o-getgenre-do-genrerepository.md) · [Teste do delete do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a07-teste-do-delete-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Bom, nessa aula aqui a gente vai dar para o segmento, né, e fazer aquela questão do get quando não encontra, né, que tem que dar um exception, ok? Mas antes, a gente vai fazer um pequeno refactoring ali no que a gente fez na aula passada, que foi no nosso get que encontra, né, o get que dá certo. Eu vou apenas puxar aqui, vamos lá, repositories, generate repositories. A gente fez com find, porém, vai ser mais legal aqui a gente trabalhar com o nosso as-node-tracking, ok, para ele já tirar qualquer vínculo, né, não ficar traqueando essa entidade. E também aqui o first-are-the-full-async, ok?

**[00:48]** E outra coisinha também é passar aqui, né, nosso conciliation-token, que a gente acabou não propagando ele. Tanto aqui, quanto aqui também. To-list-async e conciliation-token, né, a gente sempre passa ele aí para caso, né, haja um cancelamento da operação, a gente consegue cascatear esse cancelamento. E aqui, na verdade, vai acabar sendo o id, x.id, igual, igual ao nosso as-gid. Ok, então, agora, belezinha, continua passando aqui, beleza, vamos rodar novamente, só para confirmar.

**[01:40]** Rodando... E ok, passou? Passou, perfeito, passando os dois, então. Vamos voltar lá no nosso teste, aqui no teste de integração, repositórios. Aqui, né, repositórios, a gente vai no nosso gem repository e vamos fazer o teste aí do que não encontra, né? Então, eu vou copiar um cara igual esse, até, só para usar de exemplo aí, vamos fazer igual e vamos lá. Ok, então, get true when not found. O get tem que lançar exception, né, para não encontrar. Beleza.

**[02:27]** Então, aqui, na verdade, eu vou, não preciso cadastrar, eu vou deixar cadastrar, né, eu vou até cadastrar esse meu gem aqui, vou deixar cadastrar igual a gente cadastrou, exatamente igual, save changes, cadastrou um carinha aí, repository, só que em vez de buscar aquele cara, eu vou buscar um outro id qualquer, vou criar aqui um id, var, exemplo-gid, exemplo-gid, igual a gid, vamos só trazer aqui, se ele não está ainda, using system, new gid. Ok, esse exemplo-gid aqui, né, é exemplo not found gid, só para ficar claro aí, vai ser um exemplo que dá not found, ok?

**[03:18]** Perfeito. Então, aqui, na hora que eu dou o get, em vez de usar o id que eu já cadastrei, eu vou usar esse exemplo aqui que nem existe na nossa persistência, né. E aqui, como vai dar um exception, eu vou transformar esse carinha aqui, então, em um, em uma task, né, vai ser var action, na verdade, var action igual, e aí a gente usa aqui uma, uma lambda, ah tá, tem que ser isso, é isso. Beleza, agora então ele conseguiu, aqui está na action, então em vez disso aqui tudo, agora o que eu vou verificar vai ser, se a action, né, action.should, opa, should.show, show, show async, e o que ele tem que lançar, vai ser uma not found exception, not found exception, ok, with message, with message, e a mensagem que eu espero que esse carinha me retorne vai ser a nossa gênera, aí o id do gênero aqui, que vai ser o nosso exemplo not found id, not found ponto, ok, e esse carinha aqui eu dou um await, porque ele vai ser async, né, perfeito, eu espero isso, eu espero que me chegue aqui um exception, né, bom, beleza, então, né, a gente vai verificar se ele vai vir esse exception mesmo,

**[05:02]** vamos rodar aqui só pra gente ver o que vai acontecer se a gente rodar, ele vai, acredito que ele vai dar um exception, né, de nu, muito provavelmente, mas não vai ser um exception que a gente espera, né, com certeza não, porque a gente não nem colocou ele lá, mas vamos ver então, que ele jogou aqui, né, expected, né, uma exception not found, mas encontrou uma invalid operation exception, né, vamos lá agora, vamos fazer esse carinha direito aqui no get, ok, aqui, né, ele pega o gênero, faz aqui, belezinha, e vai ser nesse momento aqui que a gente vai verificar se o gênero existe, e aí a gente fez o nosso not found exception, né, aquele método, então a gente tem aqui o not found exception, que tem um método estático, not found exception, vamos só pra ver ele, e aqui eu tenho true if nu, true if nu, e eu passo então o gênero, que é o que vai verificar se é nu, e aqui a mensagem, né, e a mensagem, então, eu coloco gênero, o id do gênero, aqui, id, not found, not found, que é o que a gente espera, seja lançado o exception, agora vamos testar novamente, ver se vai passar certinho, vou até mandar os três aqui pra já garantir também que eu não quebrei nada do que já estava, né, vamos lá, vamos ver se vai passar, beleza, bom, tudo passou, ou seja, realmente jogou o exception agora, e realmente quando tinha, continuou tudo ok, beleza, então quando eu encontrar, ele vai jogar o exception,

**[06:43]** not found exception aí, então, pelo menos o get, a gente já fechou aí também, já está belezinha, o get, belezinha o insert, na próxima aula a gente parte pro delete, beleza, bom, muito obrigado por testar comigo mais uma aula, e até a próxima, hein, valeu, abração.

---

← [Implementando o GetGenre do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a05-implementando-o-getgenre-do-genrerepository.md) · [Teste do delete do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a07-teste-do-delete-do-genrerepository.md) →
