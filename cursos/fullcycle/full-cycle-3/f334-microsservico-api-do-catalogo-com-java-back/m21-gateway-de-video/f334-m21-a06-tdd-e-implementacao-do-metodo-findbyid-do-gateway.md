---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de video"
aula: 6
titulo: "TDD e implementação do método findById do gateway de video"
duracao: "06:42"
status: transcrita
conteudo_id: 12677
video_id: "7ed90fde-6e55-4a4e-9b86-a449227a575a"
temas: []
---

# TDD e implementação do método findById do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de video](f334-m21-gateway-de-video.md)

← [TDD e implementação do método delete do gateway de video](../m21-gateway-de-video/f334-m21-a05-tdd-e-implementacao-do-metodo-delete-do-gateway.md) · [Testes integrados do método findAll do gateway de video](../m21-gateway-de-video/f334-m21-a07-testes-integrados-do-metodo-findall-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula. Bom, na aula de hoje a gente vai fazer o findById do nosso querido VideoGateway. Então bora lá. Eu vou, na verdade, vamos ver aqui o do gênero. Given we've got findById... É, beleza. Então vamos fazer o seguinte. given with kept findById é beleza, então vamos fazer o seguinte ó eu vou pegar esse carinha aqui né, do create, na verdade é do create o do create completo esse do create já meio que né, verifica verifica quase o findById, mas beleza, vamos trazer aqui. e aqui a gente tem todas as propriedades, ele full, aqui a gente está persistindo, a gente nem precisa criar esse cara, poderia ser um new video document, e aí a gente pode já usar ele aqui como persistência então tirar esse cara aqui

**[01:46]** diz video repository.save tira esse cara, tiro find by id, video expected id e vou dar um get aqui porque tem que ter, esse cara aqui vai pra vala, esse cara aqui não faz sentido, e esse cara aqui também não faz sentido, basicamente isso aqui que a gente vai comparar, e a gente vai comparar data com data, year com year e aqui o name com name então vamos executar os testes para garantir que o findById está correto que na verdade, ah, esquecemos de implementar, então vamos trazer aqui basicamente disk.videorepositor.findbyid, videoid com o map to domain, esse cara é quase que um teste para o to domain então beleza, agora sim, vamos executar Opa! a categoria foi diferente muito provavelmente por causa disso aqui, aqui é o castMembers

**[03:34]** antes. Vamos parar ele? Vamos primeiro fazer o outro e ai a gente já volta pra ele então given invalid id when called find b should return empty então só o id ali tá tudo bem Ah, e no findById a mesma coisa aqui, né? Se o vídeo id for nulo, always blank, optional.empty Então, a gente vai passar um id inválido A gente vai esperar que ele esteja vazio mesmo, não tem problema.

**[04:25]** FindById, a gente vai verificar que esse cara, ActualVideo, Not Null, Assert True, isEmpty. E aí vamos já fazer os outros que é o o seguinte, given null id, então a gente vai passar aqui, null, e a gente vai Mismatch ID, ou seja, como se tivesse dado um id que não encontra com nenhum cara persistido então é isso, só pra garantir que ele passou, foi até a base, fez a query não retornou ninguém e a gente está recebendo um empty, não, tipo uma exception, um not found beleza, beleza, vídeo persisted, opaa aqui acho que deve ter algum também vídeo banner trailer o banner tá por último aqui ó é por isso que é complicado né vamos colocar aqui o banner thumbnail thumbnail half e aqui a gente vai fazer a mesma coisa banner thumbnail thumbnail half

**[06:07]** beleza vamos rolar todos os testes agora porque como a gente já estava mantendo esse padrão abre muita margem para erro né, se a gente não continuar seguindo esse padrão aí, show de bola então todos os testes passaram e por enquanto foi meio bestinha mas o próximo método, o findAll vai ser legal, eu garanto pra vocês vamos trazer algumas coisas novas aí, então, até já

---

← [TDD e implementação do método delete do gateway de video](../m21-gateway-de-video/f334-m21-a05-tdd-e-implementacao-do-metodo-delete-do-gateway.md) · [Testes integrados do método findAll do gateway de video](../m21-gateway-de-video/f334-m21-a07-testes-integrados-do-metodo-findall-do-gateway-de.md) →
