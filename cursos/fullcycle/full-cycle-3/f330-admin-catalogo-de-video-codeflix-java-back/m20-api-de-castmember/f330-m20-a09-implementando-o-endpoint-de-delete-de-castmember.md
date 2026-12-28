---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 9
titulo: "Implementando o endpoint de delete de castmember por id"
duracao: "04:23"
status: transcrita
conteudo_id: 9278
video_id: "a0202d72-4e83-42ef-8fc0-ba0e99ccc953"
temas: []
---

# Implementando o endpoint de delete de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Testes integrados do endpoint de delete de castmember por id](../m20-api-de-castmember/f330-m20-a08-testes-integrados-do-endpoint-de-delete-de.md) · [Testes integrados do endpoint de listagem de castmember](../m20-api-de-castmember/f330-m20-a10-testes-integrados-do-endpoint-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje vamos fazer a implementação do deleteCastMemberById. Lembra que fizemos os testes aqui nas últimas aulas? Então, bora lá. Abri o nosso CastMemberAPI, que é a interface que declara os recursos para o Spring. Vamos copiar aqui o do put e vamos só alterar algumas coisas. Então, aqui vai ser deleteById, ele vai ser void, aqui ele vai ser deleteMapping e o responseStatus dele vai ser noContent. Operation, deleteCastMemberById, 204 aqui do noContent, CastMemberDeleted, 404 não existe, 422 não existe, 500 pode até existir.

**[01:00]** Bacana, então o delete vai receber o identificador e não tem payload nenhum. Show de bola. Vamos até o nosso CastMemberController para declarar o nosso delete e o nosso delete é bastante simples. Então, vamos trazer aqui o caso de uso, private final, deleteCastMemberUseCase, deleteCastMemberUseCase aqui, vamos trazer para o nosso construtor, final, e aí aqui, objectRequiresNoneNull, e aí aqui a gente vai colocar o finalzinho também, ids.delete.execute.id, excelente. Vamos voltar lá para o nosso teste, vamos rodar todos os testes, e esse cara também vai passar.

**[02:04]** Opa, given the var when calls deleteById, é o content-type, será? 415, vamos ver aqui, CastMemberExpectedId, delete, vamos ver se ficou, deleteMapping, CastMemberAPI, ok, CastMembers, delete, castMembers, id, deixa eu ver o erro aqui de novo, ah tá, possivelmente é por conta disso aqui, porque lá a gente colocou consumes e produces, beleza. Como a gente não consome e a gente também não produz nada, é um no-content, a gente nem precisa declarar aquilo lá no nosso controller, isso é indiferente, o importante é vir o deleteById, e agora de fato veio e de fato passou. Bom, é isso, deixa eu aproveitar, deixa eu ver se, bom, a gente não precisa mexer nisso agora, mas nesses outros caras a gente só tá com produces, mas na real a gente nem precisa do produces aqui, poderíamos tirar, vamos tirar para manter o padrão aqui de tudo, aqui também, porque ele não

**[03:47]** produz nada, é no-content em todos os cenários, na categoria e no gênero, então não faz muito sentido a gente ter isso aqui, vamos rodar todos os testes aqui de API, para ver se de repente essas alterações não quebraram, tá, não quebrou nenhum teste, então tá tudo bem, então de fato não precisa, por isso que a gente tirou. Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de delete de castmember por id](../m20-api-de-castmember/f330-m20-a08-testes-integrados-do-endpoint-de-delete-de.md) · [Testes integrados do endpoint de listagem de castmember](../m20-api-de-castmember/f330-m20-a10-testes-integrados-do-endpoint-de-listagem-de.md) →
