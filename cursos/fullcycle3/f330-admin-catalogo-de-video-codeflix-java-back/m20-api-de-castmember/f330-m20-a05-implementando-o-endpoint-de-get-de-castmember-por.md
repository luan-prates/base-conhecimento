---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 5
titulo: "Implementando o endpoint de get de castmember por id"
duracao: "08:24"
status: transcrita
conteudo_id: 9274
video_id: "0f473dec-bbd5-4ae6-a170-b2edd1b047a9"
temas: []
---

# Implementando o endpoint de get de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Testes integrados do endpoint de get de castmember por id](../m20-api-de-castmember/f330-m20-a04-testes-integrados-do-endpoint-de-get-de.md) · [Testes integrados do endpoint de atualização de castmember](../m20-api-de-castmember/f330-m20-a06-testes-integrados-do-endpoint-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação agora de fato do GetCastMemberById, porque fizemos apenas o TDD, o teste integrado, nas últimas aulas. Então, bora lá. Vamos primeiro vir aqui no CastMemberApi, e aqui a gente vai colocar o nosso novo método de GetCastMemberById. Então, o que a gente precisa aqui? A gente vai retornar um cara que ainda nem existe, então a gente vai retornar aqui, ou será que a gente já criou? Deixa eu ver aqui, CastMember, deixa eu fechar o app, Infrastructure, Search, Main, Java, CastMemberModels, não existe.

**[00:50]** Então, a gente vai criar ele já já, que é o CastMemberResponse. O nome do método, GetById, e aqui o parâmetro, que é o PathVariableStringId. Vamos colocar o GetMapping com o value sendo id, e que ele produz um MediaType bacana. Operation, a gente tem que sempre documentar, GetCastMemberById, manter o padrãozinho, identifier, legal. E aí os API Responses, deixa eu copiar isso aqui pra cá. Então, 200, CastMemberFound, e Validation, Validation não tem, a gente vai mudar pra 404, então, CastMemberWasNotFound, e o 500, que é o interno erro foi lançado. E esse aqui, CastMemberRetrieved. Beleza. Então, agora a gente vai criar esse nosso pojozinho aqui dentro de

**[02:36]** InfrastructureCastMemberModels, novo Java Record, e vamos lá, StringName, ele vai ter tudo que a gente já conhece. CastMemberType, InstantCreatedAt, UpdatedAt, e por último o id aqui. E aí a gente pode criar um método helper aqui, ou fazer igual estamos fazendo nos outros, que é criar um queridinho Presenter. E aí a gente vai criar um CastMemberPresenter, e aí a gente vai criar o nosso método que vai mapear de CastMember pro CastMemberResponse, então ele vai retornar um CastMemberResponse, ele vai se chamar Present, e ele vai receber um CastMemberAmember. Return new CastMemberResponse, e aqui vai vir todos os nossos getters.

**[04:05]** Então, Type, RememberCreatedAt, RememberUpdatedAt, bacana. Se você tiver na dúvida, poderia ser tudo String aqui? Poderia, porque no Presenter a gente já tem o formato da forma como a gente negociar com o nosso front-end, por assim dizer. Então vamos fazer diferente dessa maneira, vamos fazer tudo String aqui. E aí, qual que é a diferença? Então aqui por exemplo, a gente vai fazer o tratamento na mão, então .name, a gente poderia colocar um toLowerCase aqui de repente.

**[04:52]** Mas vamos deixar só o nome, aqui a gente pode chamar o ToString direto, ou então usar DateTimeFormatter, IsoLocalDateTime por exemplo, pra formatar esse cara do jeito que a gente quiser. Então aqui é onde a gente vai tratar a informação pra ela ficar de acordo com o que a gente negociou com o nosso cliente. Então o ToString aqui já chama esse IsoInstance que ele já formata bonitinho pra gente. Então é como se fosse a formatação direta e completa. Então é aqui que a gente faz essa parte. Beleza, vamos rodar aqui os nossos testes. A nossa implementação era simples assim.

**[05:50]** Opa, faltou é claro, trazer aqui pro controller né, a parte mais importante. Então vamos injetar o PrivateFinalGetCastMemberByUseCase, com a ajuda da IDE a gente vai colocar o novo parâmetro aqui no nosso construtor. Vou quebrar uma linha, e aqui ObjectsRequiresNormalReceitaDeBolo. Beleza, então dis.getCastMemberByUseCase, recebe o ID, e aí a gente vai chamar o CastMemberPresenter.PresentAMember aqui.

**[06:39]** Na verdade ele retorna o Output, então a gente tem que trazer aqui o Output. A Member.ID, ele já retorna esse cara. A Member.Name, Type, CreateJet, UpdateJet. Beleza, agora sim. Vamos executar aqui todos os nossos testes. Opa, alguma coisa quebrou aqui. Produce, TypeDirector. Ah tá, a comparação, e a gente acabou colocando aqui Type, em vez de colocar apenas o Name, por exemplo, ele está comparando com o tipo.

**[07:36]** Então, obviamente não ia pegar. E aqui, Wanted, opa, ExpectedID, .getValue, aqui ó, .getValue. Então vamos executar novamente. E, pera aí que eu coloquei para executar só um teste. Beleza, só esse passou, mas vamos executar todos para garantir que todos estão passando, inclusive o de cima que também estava quebrando. Excelente, então todos os nossos testezinhos de GetById passaram. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de get de castmember por id](../m20-api-de-castmember/f330-m20-a04-testes-integrados-do-endpoint-de-get-de.md) · [Testes integrados do endpoint de atualização de castmember](../m20-api-de-castmember/f330-m20-a06-testes-integrados-do-endpoint-de-atualizacao-de.md) →
