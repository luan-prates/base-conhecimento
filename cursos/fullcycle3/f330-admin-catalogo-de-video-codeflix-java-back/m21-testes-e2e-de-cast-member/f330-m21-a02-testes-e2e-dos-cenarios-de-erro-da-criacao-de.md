---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de cast member"
aula: 2
titulo: "Testes e2e dos cenários de erro da criação de castmember"
duracao: "04:52"
status: transcrita
conteudo_id: 9286
video_id: "e1fee3b8-646f-42c8-b976-255c211c781c"
temas: []
---

# Testes e2e dos cenários de erro da criação de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de cast member](f330-m21-testes-e2e-de-cast-member.md)

← [Testes e2e da criação de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a01-testes-e2e-da-criacao-de-castmember.md) · [Testes e2e da listagem de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a03-testes-e2e-da-listagem-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer o cenáriozinho infeliz da parte de criar um Cast Member, já que a gente fez apenas o cenário feliz na última aula e todo o stub e eu não me lembro se a gente fez cenários infelizes também para os outros entidades, mas é super importante a gente fazer esse teste integrado, esse teste end-to-end para garantir também que quando a gente receba um erro de validação, a gente receba um erro tratado com status code pertinente que veio desde lá da nossa camada de application, perfeito? Então bora lá, eu vou começar copiando e colando aqui esse método, vamos nos renomear Então, as a catalog admin, I should be able to see a deleted error by creating a new Cast Member with invalid values.

**[01:05]** Legal, então eu deveria ver um erro tratado ao tentar criar um Cast Member com valores inválidos. Então, o que eu vou fazer aqui, eu vou fazer diferente, da mesma forma como a gente tem o given a Cast Member aqui, eu vou fazer o seguinte, eu vou criar um cara para ele que é given a Cast Member result, e aí nesse given a gente vai criar o given result, que é basicamente é fazer só essa partezinha aqui e retornar o resto, beleza, então given result, given a Cast Member result, given result, e aí a gente retorna esse cara que vai retornar ali também, então basicamente o que a gente vai usar ele agora, a gente vai ter um result actions, então actual result, e aí a gente vai fazer os asserts aqui, então actual result and expect, a gente até pode fazer direto aqui, a gente não precisa nem dessa variável, então given a Cast Member result and expected status, então mockmvcresultmatchers.status.unprocessableentity, 422, que a gente está retornando, e aí a

**[02:47]** mensagem também, unexpected, jsonPath, agora não lembro se é .message ou .errors, vamos verificar aqui, opa, equalMatchers do hamcrest, .equalTo, vamos dar uma olhadinha lá no nosso IT, Cast Member API Test, então aqui vamos lá para cima, vamos ver como ele está aqui, nameShouldNotBeNull, então esse aqui é o nosso expected error message, a gente vai passar o nome string nula, e isso aqui que a gente precisa, perfeito, agora vamos executar o nosso teste, ele vai demorar um pouquinho né, porque ele é um teste change to end, então vamos esperar, perfeito, então ele passou aqui, e dá para ver a exception

**[04:29]** aqui, excelente, então é isso né, espero que vocês tenham gostado, mostrei uma outra maneira de a gente testar os cenários infelizes aqui né, existe também a maneira que a gente nem precisava criar esse cara, era chamar o desmock MVC direto, também é uma opção, mas aproveitei para já reutilizar algumas coisas e dar um nome mais claro para ele, então espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes e2e da criação de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a01-testes-e2e-da-criacao-de-castmember.md) · [Testes e2e da listagem de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a03-testes-e2e-da-listagem-de-castmember.md) →
