---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 11
titulo: "Implementando o endpoint de listagem de castmember"
duracao: "05:06"
status: transcrita
conteudo_id: 9280
video_id: "bf82465a-a3c4-45d6-81d8-c21c7a4f5094"
temas: []
---

# Implementando o endpoint de listagem de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Testes integrados do endpoint de listagem de castmember](../m20-api-de-castmember/f330-m20-a10-testes-integrados-do-endpoint-de-listagem-de.md) · [Testes de serialização da classe castmemberresponse](../m20-api-de-castmember/f330-m20-a12-testes-de-serializacao-da-classe.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o último método que está faltando, que é o do ListarCastMembers. Exatamente. Então, bora lá. Vamos abrir aqui o sub-módulo de Infrastructure. SearchMan.java.PackagePrincipal.APICastMember. Deixa eu minimizar pra gente focar aqui no centro da tela. E agora a gente vai implementar esse cara. Vamos deixar aqui em cima junto com o getById, antes do getById mesmo. Então, bora lá. O retorno dele vai ser um pagination de CastMemberListResponse.

**[00:47]** Ele é esse dito cujo ainda não existe, então a gente vai ter que criá-lo. Vamos dar uma pausa aqui pra criar esse cara dentro de Models. Então, CastMemberListResponse. Ele vai ser, na verdade, um RecordClass. E ele vai ter aqui StringName, StringId, CastMemberType. E o StringCreatedAt. Show de bola. Bom, vamos importar ele aqui. Bacana. Então, vai ser um GetMapping que produces MediaType.Application.JsonValue.

**[01:38]** Beleza. Deixa eu minimizar de novo pra gente focar no centro da tela. Deixa eu copiar os APIs Responses aqui. E vamos modificar a nomenclatura aqui. Então, ListAllCastMembers. Ele vai retornar um 200. Então, CastMembersRetrieved. Ou então, 500. Bacana. Bom, agora a gente tem que declarar aqui os Parameters. Então, RequestParam. Como é bastante parâmetro, vamos fazer o seguinte.

**[02:25]** Vamos copiar aqui do gênero. Deixa eu ficar reescrevendo ele. Aumenta a margem de erro. Então, vamos colar aqui. Sort não é obrigatório e o valor default é vazio. Page não é obrigatório e o valor default é 0. PerPage não é obrigatório e o valor default é 10. Sort não é obrigatório e o valor default é Name. Dir não é obrigatório e o valor default é Ask. Beleza. Vamos no nosso controller então. Agora a gente precisa criar aqui esse último método. Vamos importar o caso de uso. Então, PrivateFinalList. CastMembersUseCase.

**[03:10]** E com a ajuda da IDE vamos colocar aqui no nosso construtor. Beleza. Vamos lá embaixo. Não, está aqui. Vamos colocar o final em todos os parâmetros. Final, final, final, final. E belezinha. Agora a implementação do nosso ListCastMember é super simples. Então, dis.ListCastMember.executeNew. SearchQuery. Passando page, perpage, search, searchDirection.

**[04:02]** E aí o resultado. CastMember.presenter. Só que esse cara ainda não tem. Então, a gente vai criá-lo aqui. Esse é o ListResponse. Que vai ser criado a partir do ListOutput. Então, ele não tem esse cara. Como é que está o ListResponse? Ah, tá. Vamos fazer igual o outro. String aqui pra tudo ele. Beleza. Agora sim. Bom, a implementação é isso. Vamos voltar lá para o nosso teste. Vamos executar todos os nossos testes para garantir que todos eles estão passando após a nossa implementação.

**[04:54]** E perfeito. Como esperado, todos os nossos testes passaram. Então, é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de listagem de castmember](../m20-api-de-castmember/f330-m20-a10-testes-integrados-do-endpoint-de-listagem-de.md) · [Testes de serialização da classe castmemberresponse](../m20-api-de-castmember/f330-m20-a12-testes-de-serializacao-da-classe.md) →
