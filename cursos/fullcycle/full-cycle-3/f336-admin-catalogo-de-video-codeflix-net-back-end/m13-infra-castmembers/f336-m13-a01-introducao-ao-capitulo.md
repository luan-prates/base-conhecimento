---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 1
titulo: "Introdução ao capítulo"
duracao: "01:23"
status: transcrita
conteudo_id: 8901
video_id: "b38e818e-c73c-407c-9ff3-b5a41984b1f8"
temas: []
---

# Introdução ao capítulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Refactoring do ListCastMembers](../m12-use-cases-castmembers/f336-m12-a19-refactoring-do-listcastmembers.md) · [Teste do Insert CastMemberRepository](../m13-infra-castmembers/f336-m13-a02-teste-do-insert-castmemberrepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo a mais uma aula e a mais um capítulo, né? A gente entra aqui no nosso capítulo 12, que vai ser o capítulo focado no Interface Adapters de Infra relacionado à Cached Member, né? Quando eu falo isso, Interface Adapters de Infra, eu estou me referindo aos repositórios, à implementação dos repositórios. A gente já tem as interfaces deles, né? Lá no nosso domínio, aqui nas entidades, e agora a gente vai partir para implementar, né? De fato, essas interfaces, a implementação dessas interfaces, que são os gateways aqui, De maneira puramente técnica, o repositório que a gente vai implementar é um gateway para o banco de dados, é um gateway entre a nossa aplicação, os use cases e o banco de dados, né? De maneira mais focada no domínio, ele tem toda uma importância para o domínio, porque ele representa todos os itens daquela agregação ali que o nosso sistema tem, ele representa uma coleção de itens, então ele tem essa importância para o domínio.

**[00:49]** Mas de maneira técnica, ele é um gateway aqui para acessar o banco de dados, ok? Então, nessa parte aqui, a gente vai atacar a parte de interface adapters focada na parte de Infra, porque depois a gente vai atacar a interface adapters focada no controller. Mas, por enquanto, a gente vai atacar aqui, a gente vai fazer os testes do repositório, fazer o repositório por quantia, com o teste de integração. Depois do repositório pronto, a gente vai também integrar ele com o use case, fazer um teste de integração entre o use case e os repositórios. Enfim, vai ser bem legal aí, espero que você goste desse capítulo também, e vamos que vamos! Até a próxima aula! Abração! Valeu!

---

← [Refactoring do ListCastMembers](../m12-use-cases-castmembers/f336-m12-a19-refactoring-do-listcastmembers.md) · [Teste do Insert CastMemberRepository](../m13-infra-castmembers/f336-m13-a02-teste-do-insert-castmemberrepository.md) →
