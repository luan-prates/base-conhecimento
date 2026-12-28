---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 12
titulo: "Escrevendo o teste do endpoint de update"
duracao: "07:48"
status: transcrita
conteudo_id: 9167
video_id: "f27495c2-b853-4a23-8cbf-374fc2cd6dc9"
temas: []
---

# Escrevendo o teste do endpoint de update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Testando a validação do Create](../m14-castmembers-api-interface-adapters/f336-m14-a11-testando-a-validacao-do-create.md) · [Implementando o endpoint de Update](../m14-castmembers-api-interface-adapters/f336-m14-a13-implementando-o-endpoint-de-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, sejam muito bem-vindos, muito bem-vindos a mais uma aula. E nessa aula aqui a gente vai partir então para o nosso próximo endpoint que ia ser testado primeiramente e depois implementado, beleza? A gente já fez aqui o createCacheMember, né? Vamos para o update agora, vamos ver aqui se é realmente o update. Isso! A gente já tem o get, já tem o delete, já tem o create e agora vamos criar o update também. Vou abrir aqui, add, né? New folder. UpdateCacheMember, cast. UpdateCacheMember, belezinha. Vou abrir aqui, add, class. Vai ser o nosso updateCacheMemberTestAPI, né? UpdateCacheMemberAPITest, na verdade. UpdateCacheMemberAPITest.

**[00:49]** UpdateCacheMemberAPITest, beleza. Só rever aqui o nome da fixture, né? Vou abrir aqui. Column. CacheMemberAPIBaseFixture, beleza. Vamos ver se a galerinha daqui espera que vai ser public. E aqui a gente faz o seguinte. A nossa collection vai ser nameOf. Opa, nameOf. UpdateCacheMemberAPI. Opa, na verdade. Cadê? Acabei de ver ali, já esqueci o nome dela, mas vamos buscar aqui.

**[01:37]** Tchã, tchã, tchã. So, CacheMemberAPIBaseFixture. Ok, baixo aqui. Bom, belezinha. UpdateCacheMemberAPI. A gente já sabe então agora que a gente vai receber aqui por ingestão de dependência, né? Uma fixture. Private, ready only. Nossa fixture. Fixture. E aqui então a gente dá um start aqui. Na verdade é porque eu estou usando o ReSharper, né? Mas aí pode clicar ali no control. E ir lá no Generate Constructor e gerar também. Vai dar na mesma. Beleza. E bom, aqui vamos lá. Vamos ser mais um fact, né? E primeiro teste vai ser o update normalzinho. O update que dá certo, né? O caminho feliz.

**[02:23]** Então, vamos lá, nameOf. Vou chamar de update, esse método mesmo. Beleza. Vamos aí para o nosso... Então, o trait. Trait. Esse trait vai ser... Aqui a gente está no end-to-end. Então, end-to-end. Barra API. Ok, API está no maiúsculo, né? E aqui então a gente põe Cache members. Barra update. Update. Beleza. É o cache members que a gente está testando e o barra update. Ok. Então, aqui vai ser public. Async. Task. Ok.

**[03:09]** E o update, né? Vai até ser um tanto parecido com o que a gente já tem no nosso create mesmo. No create? Não, no get, né? No get a gente já tem alguns itens cadastrados. Então, vamos aqui no get. A gente copiar, pegar uma boa base aqui dele. Ah, na verdade é end-to-end, né? É end-to-end assim. Eu pus end-2-end. Porque as vezes a gente chama de end-to-end com dois ali. Então, end-to-end. Beleza. E aí vamos colocar aqui pro update. Então, beleza. Aqui eu tenho os exemplos. Peguei um cara de exemplo, né? Vou criar aqui var new name. Vai ser igual, né? Eu pego aqui na fixture.

**[03:55]** fixture.get value name. E também var new type igual a nossa fixture. Na verdade, get random type. Get random get random cache member type. Beleza. Então, eu peguei um new type, um new name aqui. Belezinha. Vou chamar agora o update. O update normalmente é o put. Então, vamos lá. Put. Opa, que isso. Aí, put. Beleza. Vai retornar de fato um return response com cache member model output mesmo. Exatamente isso. E aqui eu passo o id do exemplo que eu quero alterar. Só que aí também eu passo o objeto aqui, né? Que é o payload, que vai ser um new update cache member input.

**[04:47]** Ok. Vamos importar esse cara. Então, belezinha. E bom, esse cara recebe aqui um guide, né? Que é o id. Que vai ser o guide. Vai ser o nosso exemplo.id Além disso, ele recebe também um name que vai ser então o new name. Ok. E ele recebe também o type, né? Que vai ser o new type. Beleza. Bom, ele vai executar isso. Beleza. E aí a resposta é que eu espero que o id seja o exemplo.id de fato. E eu espero que o name na verdade, seja o nosso new name. New name. Ok. E também o data seja o nosso new type. Na verdade o type seja o nosso new type. New type. Belezinha até aqui. E aí eu quero ir lá no banco de dados e ver se ele alterou no banco de dados também, né? Então var cache member from db cache member from db. Ok.

**[05:43]** Vai ser igual a vou dar um await na nossa fixture. Persistence. Aí eu dou um get by id e passo o nosso exemplo.id. Exemplo.id. Beleza. Ah, opa. Na verdade aqui o id é mais escuro. Tá belezinha. E aqui então eu edifico, né? Esse cara cache member aqui should not be null. Ok. E bom, uma vez que ele não seja null então cache member from db, o name tem que bater, né? Então new name .choose be new name. Ok. E também o type, né? Vamos ver se o Copilot vai ser esperto. Opa, o type já bateu. E também o id, cache member from db .id. Vamos ver se o Copilot já vai dar aquele apoio.

**[06:33]** Beleza, também já bateu. Tá beleza. O id tem que bater com o exemplo.id enquanto o name tem que bater com o new name e o type tem que bater com o new type. Beleza. Então esse aqui é o teste lá no banco pra ver se alterou no banco também. E aqui é o teste da response pra ver se o endpoint respondeu bonitinho. E bom, vamos executar esse cara então. Vamos lá. Opa, na verdade é aqui o teste, né? Opa, beleza. Isso aqui a gente já testou, já deu tudo certo. Tá ok. E esse carinha aqui? Esse carinha novo aqui. Update cache member api.cache.update. Vamos executar. Aqui, né, a gente vai receber aí provavelmente um 405, né, método nessa aula, que a gente ainda não tem um put ali no nosso cache members barra id. A gente não tem um put ali. Então a gente já vai lá e cria. Só que é na próxima aula.

**[07:19]** Pra não ficar muito grande essa aula aqui. Vamos só confirmar se é isso mesmo, o problema que ele, o mal passar que ele vai dar aqui, aí a gente já parte lá pra próxima aula. Vamos ver. Realmente não passou. Vamos ver aqui o que ele deu. Esperava um 200, né? Mas foi encontrado um 405, método natural aí. Então é isso aí mesmo. Perfeito. Na próxima aula a gente parte pra implementar nosso endpoint aí de update do cache member. Beleza? Bom, muito obrigado por estar comigo mais uma aula e até a próxima. Abração. Valeu.

---

← [Testando a validação do Create](../m14-castmembers-api-interface-adapters/f336-m14-a11-testando-a-validacao-do-create.md) · [Implementando o endpoint de Update](../m14-castmembers-api-interface-adapters/f336-m14-a13-implementando-o-endpoint-de-update.md) →
