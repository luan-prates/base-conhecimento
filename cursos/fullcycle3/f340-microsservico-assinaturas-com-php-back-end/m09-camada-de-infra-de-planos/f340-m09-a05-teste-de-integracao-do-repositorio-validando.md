---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 5
titulo: "Teste de integração do repositório validando persistência"
duracao: "08:22"
status: transcrita
conteudo_id: 13090
video_id: "d6cd954d-71dc-4dd9-b335-084488a08185"
temas: []
---

# Teste de integração do repositório validando persistência

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Corrigindo erros de migrations nos testes com pest php](../m09-camada-de-infra-de-planos/f340-m09-a04-corrigindo-erros-de-migrations-nos-testes-com.md) · [Testando exceptions do repositório com o pest php](../m09-camada-de-infra-de-planos/f340-m09-a06-testando-exceptions-do-repositorio-com-o-pest-php.md) →

## Transcrição

**[00:00]** Então vamos continuar com a nossa brincadeira, fazendo mais testes, quanto mais testes melhor. Vamos aqui dentro de testes, feature, app, nosso plano é postware test, beleza. Então aqui a gente simplesmente verificou se persistiu os dados, mas eu vou verificar se persistiu os dados de forma correta. Aqui ó, eu vou verificar se persistiu este plano, porque ele pode retornar um plano diferente do que foi persistido, isso a gente pode validar também. Vamos verificar aqui ó, se persistiu o name, se persistiu a description, beleza, roda aqui de novo e tudo certo, maravilha, então persistiu certinho. O que eu vou fazer? Agora eu vou dar um check, verificar se está retornando a entidade correta.

**[00:51]** Então o que a gente pode fazer? Eu vou lá no repositório, repositório aqui, beleza. Aqui eu não retornei o que foi persistido do banco, então é importante retornar o que foi persistido do banco. Então retornar aqui é o new, e aqui eu passo as informações que foram retornadas do banco. Este id aqui ele pode dar um problema, não só pode como vai, vou ver aqui porque errou o plano. Eu até passei na ordem errada aqui as informações, vou até passar com parâmetros não viados. O id, ele é o id, então já deu erro ali, o nome e a description, beleza.

**[01:39]** Este id aqui, ele é do tipo value object, então tem que dar erro, porque nesse caso a gente não tem um objeto de valor, porque eu tenho um string que está retornando para mim. Vamos só ver o erro acontecer, deu um erro, porque aqui espera um tipo id, beleza. Então tem que converter este cara aqui para o id, então a gente tem que ler o objeto de valor, o id, e aqui a gente tem o método lá, aliás, eu passo o new, o id, e aqui eu passo o nosso id. Agora sim. Agora está dando outro erro, um invalid argument exception falando que o nosso id é inválido.

**[02:30]** Legal, então vamos ver porque este cara aqui está inválido. Vou dar um dd aqui, só para a gente deburrar o que tem deste id, um plano id, porque o nosso objeto de valor ali deu um erro, retornou um 1, está super errado, não é para ele persistir um 1. Também porque aqui, se a gente der um plano id, eu tenho um id, certinho. C, indefinido, o método id, certo, porque aqui eu criei um plano, plano, eu estou trabalhando com dois planos aqui, vou chamar de model, model também está ali em cima, mas é um local, meio, beleza, eu devia ter chamado de entity, para ficar mais separado os nomes aqui.

**[03:45]** Vou dar aqui de novo, olha, o bloco está certinho, beleza, e agora só faço um model e o que a gente tem? Em modo id, está me retornando um 1, está muito errado este cara, então, aqui está ok, só fazer um casting aqui para desencargo de consciência, converto isto aqui para string, beleza, vai continuar retornando um 1, ok. Então, vamos lá no nosso model, falta algo importantíssimo, agora que eu lembrei, no nosso model, e aqui, como a gente está trabalhando com id, a gente faz este rest o ids, isso é só isso que eu precisava, e agora sim, deixa eu ver se ele está colocando o id de forma correta, porque dependendo, basta simplesmente fazer o casting ali do nosso id, vamos ver aqui, eu tenho este id do model, e eu tenho o nosso plano id, tem que ser o mesmo, se for errado, alguma coisa errada não está certa, é o mesmo, perfeito, perfeito, perfeito, porque este rest o id já faz o casting, tudo bonitinho, já resolve tudo para a gente, então, aqui está ok, beleza, bota aqui de novo, passou, maravilha, passo aqui, beleza, então, aqui a gente já tem a entidade, e agora eu posso verificar se esta entidade

**[05:27]** está batendo com esta entidade aqui de cima, vou verificar aqui, vou fazer um expect, acho que passou a entidade, vou ter que verificar propriedade por propriedade, mas vamos ver, se eu simplesmente pego o nosso plano, e comparo com a entity retornada, subi, vai ver a mesma coisa, acho que não vai ser porque ele referenciou objetos diferentes, então são posições diferentes da memória, se passar, ótimo, são posições diferentes, então o que a gente pode fazer, verifico se o id retornado, id, ele bate com o id daqui, agora já passou, e eu posso verificar propriedade por propriedade, verificar se está retornando os valores válidos, retorno o name e a description, e pronto, assim a gente consegue garantir que está retornando os valores corretos, olha só, passou de forma maravilhosa, então a gente conseguiu validar que o objeto retornado também está ok, o que a gente pode fazer, e vai ter muitos lugares que vai fazer esse retorno do plano, então, é uma estratégia que é possível, eu por exemplo, criar um método dentro do nosso repositório que simplesmente retorna o plano, eu passo o objeto no meu model, e a partir do objeto no meu model, ele vai lá e retorna o plano, posso clicar aqui, private, ou protected como a gente faz,

**[07:09]** function, vou chamar aqui convert, model to entity, então aqui eu vou receber o meu model, o objeto do model, e eu vou retornar um entity, que é meu plano, vou ter chamado esse plano de entity, para ficar mais legível, enfim, agora eu faço isso aqui, ctrl x nisso, joga aqui para baixo, esse é o meu model, retorno o plano, beleza, está ok, e agora eu simplesmente chamo esse plano, eu faço return x convert model to entity, e passa no meu model, coloca aqui o meu teste novo, e vamos ver se está ok, vantagem que agora eu posso reutilizar esse plano aqui, convert model to entity, em todos os outros métodos que eu precise para se tornar justamente isso, facilita bastante a nossa vida, e bora continuar.

---

← [Corrigindo erros de migrations nos testes com pest php](../m09-camada-de-infra-de-planos/f340-m09-a04-corrigindo-erros-de-migrations-nos-testes-com.md) · [Testando exceptions do repositório com o pest php](../m09-camada-de-infra-de-planos/f340-m09-a06-testando-exceptions-do-repositorio-com-o-pest-php.md) →
