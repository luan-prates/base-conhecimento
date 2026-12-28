---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 4
titulo: "Teste de integração no caso de uso de deletar um plano"
duracao: "07:29"
status: transcrita
conteudo_id: 13261
video_id: "bd6d7466-4014-46c2-bbdd-bf365bfc2e8b"
temas: []
---

# Teste de integração no caso de uso de deletar um plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Testando a criação do plano no banco de dados](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a03-testando-a-criacao-do-plano-no-banco-de-dados.md) · [Teste de integração no caso de uso de deletar um plano validar o not found exception](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a05-teste-de-integracao-no-caso-de-uso-de-deletar-um.md) →

## Transcrição

**[00:00]** Continuando, agora vamos ao nosso próximo teste. Então, vamos eleger o próximo aqui. Então, dentro de planos, aí temos os nossos case e agora vamos fazer esse delete. O delete tem um pequeno detalhe, porque a gente mudou a implementação em relação aos nossos outros micro-serviços. Então, vamos trabalhar neste cara. Vamos lá nos nossos testes, vou criar de forma manual mesmo. É um pouco mais fácil, na realidade, de ficar passando o F, etc, etc. Aplication, dentro de application a gente tem o nosso useCase e dentro do useCase a gente deixou todos juntos aqui. DeletePlan, useCase, teste. Nunca esqueça o fixo teste.

**[00:47]** Vamos criar o nosso teste. Pronto. DeletePlan. Certo. Então, para deletar um plano aqui, vamos entender o que ele precisa. A gente precisa de um ID de um plano, mas antes disso eu preciso criar um plano. Então, eu vou precisar aqui fazer um plan model. No caso, o nosso model vai ser justamente o nosso plan. Certo. Vamos mesclar aqui para asModel. Melhor mesmo. Uma quinta de model. Para remover esse conceito de entidade. Uma vez que eu tenho um plano aqui, eu já consigo, então, fazer a nossa brincadeira.

**[01:33]** Então, vamos criar aqui. useCase. Recebe new. Delete. UseCase. Aqui a gente precisa passar a nossa interface. Então, eu vou usar o bind dela. Faço aqui o nosso plan. Repositor interface. Vou fazer aqui direto, sem criar variável. Já que a gente entendeu esse conceito antes. Aqui a gente já pode usar a nossa action. Então, faço response. Recebe. UseCase. Execute. Aqui eu passo o nosso new input.

**[02:19]** Plan. Aqui, basicamente, eu passo o id. Aí o id, a gente tem ali o nosso id. Recebe o nosso model id. Beleza. O id que foi persistido no banco. O id aqui, é só conferir. Ele é do tipo string. Então, está aqui. Do tipo string. Perfeito. Então, é isso que a gente precisa. Então, nós temos o nosso Arrange. Action. E agora a gente vai fazer a nossa session. Então, faço expect. O que esse cara aqui precisa ser? Então, no primeiro caso, eu espero que ele retorne um DeleteOutputPlane2. Então, Subi. Instance.

**[03:05]** Off. Eu espero que ele seja um objeto disso. Beleza. Vamos rodar esse teste aqui. Poderia rodar apenas esse teste aqui, mas aqui já está ok pra gente. Olha só. Já deu certo. É o que eu posso fazer aqui. Agora eu posso verificar se esse valor realmente foi removido. Deixa eu só conferir uma coisa aqui. A gente trabalhou com os OutDelete. Se não trabalhou, se tivesse trabalhado, eu teria como verificar. O que o Laravel tem é a verificação para isso. Existe esse database. Esse aqui. Database. Missing. Aí tem o AssetsOffDeletes.

**[03:51]** Vamos verificar se esse valor realmente foi removido. Então, com isso eu valido se esse valor realmente foi removido. Perfeito. O valor foi realmente removido. Então, o primeiro cenário aqui está ok. É exatamente isso que a gente precisa. O segundo cenário agora, o que a gente vai fazer? Eu vou criar um segundo teste. Porque agora show shows exception and not found. Ou seja, quando eu encontrar o plano, ele tem que estar uma exceção. Esse cara aqui está repetido, o que eu vou fazer? Eu vou jogar isso aqui para o nosso hooks.

**[04:41]** Before each. Aqui no before each, eu faço isso daqui. X aqui. Aqui eu chamo esse cara de X use case. Pronto. Esse cara é especifico daqui. Eu não faço mais use case. Por enquanto eu vou testar apenas este. Então eu faço on.

**[05:29]** Vou rodar aqui, vou rodar apenas este teste. Perfeito. Veja que passou. Rodou apenas ele. É o que eu preciso. Só para verificar se não quebrou nada o que a gente fez ali. Aqui está ok. Nesse segundo caso aqui, eu não preciso fazer isso aqui mais. Já fiz isso ali em cima. Aqui eu passo um dis. Não preciso criar um model, já que eu vou passar um valor fake. Aqui é uma entrada do usuário, então esse valor pode vir um valor fake. Fake. Invalid ID. Aqui eu não vou fazer esse missing. E não tem esse retorno. Então, por hora, o que eu vou fazer? Não tem nenhuma exceção. Quando meu delete, vamos abrir ele aqui, só para ver o que acontece.

**[06:15]** Meu delete retorna um boolean, true ou false. O falso, se não encontrou o registro, ele vai retornar um falso. Então, o que a gente vai fazer? Vou pegar esse response. Nem preciso pegar ele. Vou fazer um truce. E aqui a gente passa o nosso Entity Not Found Exception. Já tem esse cara aqui. É quando não é encontrado. Truce mesmo. Não se confundam, porque o patch para o PHP1 estimula bastante. Esse sentido aqui, de validar. Obviamente, eu também poderia enfiar um try catch aqui. Não vai estourar essa exceção. Esse aqui vai dar um erro. Não deveria.

**[07:11]** Porque eu estou esperando a exceção. Vamos ver o porquê. Vamos abrir aqui o nosso Eloquent. Aliás, essa aula está ficando muito longa. Eu vou validar essa exceção na nossa próxima aula.

---

← [Testando a criação do plano no banco de dados](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a03-testando-a-criacao-do-plano-no-banco-de-dados.md) · [Teste de integração no caso de uso de deletar um plano validar o not found exception](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a05-teste-de-integracao-no-caso-de-uso-de-deletar-um.md) →
