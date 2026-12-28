---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Teste de integração usecase CastMember"
aula: 3
titulo: "Testes integrados do caso de uso de delete de castmember"
duracao: "05:48"
status: transcrita
conteudo_id: 9240
video_id: "a9a1c8e2-cc6e-4214-914d-6f512e5f0995"
temas: []
---

# Testes integrados do caso de uso de delete de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Teste de integração usecase CastMember](f330-m19-teste-de-integracao-usecase-castmember.md)

← [Testes integrados do caso de uso de get de castmember por id](../m19-teste-de-integracao-usecase-castmember/f330-m19-a02-testes-integrados-do-caso-de-uso-de-get-de.md) · [Testes integrados do caso de uso de atualização de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a04-testes-integrados-do-caso-de-uso-de-atualizacao.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste do DeleteById integrado, o caso de uso. Então, bora lá. Na última aula a gente andou fazendo aqui o do retrieve e o do create, então agora vamos para o delete. Eu já vou aproveitar aqui, já vou criar a pastinha delete. Beleza. Agora a gente vai lá na camada application e vamos copiar a classe, vamos copiá-la aqui para o nosso pacote mudando o sufixo para it. Integration test. Ok, então agora vamos focar aqui no centro da tela, vamos limpar e converter ela para o integration test. Então, a nossa notation, aqui que a gente está usando, não extende aquele cara, aqui é auto-irig, para que o Spring possa injetar essa nossa implementação. Aqui é um spybin e vamos precisar também do CastMemberRepository, que vai ser um auto-irig, e aí vamos passá-lo aqui para cima. Ok. Bom, vamos lá. Então agora, given a invalid id, when calls delete, CastMember should delete. Ok, então vamos importar o fixture aqui. Beleza, então a gente já está criando o CastMember, aqui a gente está mocando, só que aqui a gente não vai mocar. A gente primeiro tem que persistir esse CastMember no nosso banco de dados. Beleza, estamos persistindo aqui. Agora é

**[01:48]** importante que a gente verifique de que existe, de fato, um usuário lá no nosso banco de dados. Inclusive, a gente pode até fazer o seguinte, a gente pode criar dois caras, então amember1 e amember2, e persistir os dois caras e verificar que existem dois caras aqui no nosso banco. Existem dois diferentes. Aí a gente vai pedir para excluir, a gente vai excluir o primeiro cara. Beleza. Vai verificar de que realmente ele passou pelo gate uma única vez com aquele id do primeiro membro. Beleza, e aí agora a gente vai fazer o count de novo, para garantir que a gente tenha apenas um remanescente no banco de dados, e também vamos verificar ExistsById com esse identificador aqui, que é false, assert false. ExistsById string getValue. Esse cara, ele não vai existir, e a gente pode até pôr um assert true aqui pro amember2.getId.getValue. Então, basicamente, o que a gente está falando? Depois de chamar o delete, só vai restar um cara no nosso banco, este que a gente passou não vai ser encontrado, e este aqui, que a gente já persistiu também, ele vai estar lá para cobrir eventual bug de

**[03:33]** deleteAll, por exemplo. Beleza. Given an invalid id, when calls delete, it should be ok. Ok, então na verdade, isso aqui a gente não precisa mocar nada, é meio que só deixar id, e aí aqui a gente pode, vamos verificar que tem um, e aí a gente cria um aqui no banco de dados, só para garantir que também não foi chamado nenhum deleteAll por engano. Então, basicamente, é por isso. Esse cara aqui, eu vou até passar direto aqui. Vamos quebrar aqui em 3, beleza. Então, estamos persistindo um cara, no banco de dados a gente tinha um, chamou o delete, verificou, e continuou com um no banco, beleza.

**[04:29]** Given an invalid id, when calls delete, amember2.randomException, ok. Ah tá, então esse cara aqui a gente está, de fato, mocando uma exception do nosso gate, uma exception randômica, e tá tudo bem, a gente pode manter esse cara, a gente simplesmente, vamos fazer igual a este aqui, é onde a gente persiste esse cara no nosso banco, beleza, e a gente verifica que tinha um antes, e verificamos que ele continua tendo um depois, tá bom, show de bola. Então, vamos executar aqui a nossa classe de testes.

**[05:31]** Testes integrados, e quase. Excelente, então todos os nossos testes passaram com sucesso. Bom, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de get de castmember por id](../m19-teste-de-integracao-usecase-castmember/f330-m19-a02-testes-integrados-do-caso-de-uso-de-get-de.md) · [Testes integrados do caso de uso de atualização de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a04-testes-integrados-do-caso-de-uso-de-atualizacao.md) →
