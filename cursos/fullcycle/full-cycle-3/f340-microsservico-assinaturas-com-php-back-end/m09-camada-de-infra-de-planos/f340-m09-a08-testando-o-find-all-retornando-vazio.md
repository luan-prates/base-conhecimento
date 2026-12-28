---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 8
titulo: "Testando o find all retornando vazio"
duracao: "05:33"
status: transcrita
conteudo_id: 13093
video_id: "cdb4a62e-fc40-410a-b365-c7d9b7677d14"
temas: []
---

# Testando o find all retornando vazio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Testando o retorno da entidade do repositório](../m09-camada-de-infra-de-planos/f340-m09-a07-testando-o-retorno-da-entidade-do-repositorio.md) · [Testando o find all retornando vários registros](../m09-camada-de-infra-de-planos/f340-m09-a09-testando-o-find-all-retornando-varios-registros.md) →

## Transcrição

**[00:00]** Continuando agora, o que a gente pode testar do repositório? Vou abri-lo aqui no nosso repositor. Eu posso já fazer esse find-all. Esse find-all tem uma infinidade de possibilidades. Veja que vai retornar um array de entidades. Beleza? Então vamos implementar este carinha. Inclusive, aqui no teste eu garanto que está retornando realmente um array de entidades. Algo super legal. A gente tem que validar os filtros, veja que tem questão de ordem, a gente pode testar ordem, pode testar m coisas aqui. Então vamos começar essa brincadeira. Vamos lá no nosso teste, repositor, teste. Vamos colocar um novo teste. Vou testar primeiramente. É importante isso, você testar um cenário onde você não tem registros. Então show, return, empty, array, not found plans, not exists. Beleza? Primeiramente, não vou persistir nenhum plano no banco de dados, é importante isso. Então, repositor, find-all. Por enquanto eu não vou passar nenhum parâmetro, depois a gente pode testar com parâmetros ou algo importante. Aqui eu pego entities, que é nosso array de entidades, que retorna pra mim. Beleza?

**[01:32]** Basicamente isso. E aqui eu vou verificar se expect, que faz com nossos entities, to be empty, array. Eu posso verificar também, expect-empty. Eu não sei se vai funcionar nesse caso aqui, vamos ver se está retornando um array. O array em si já vai retornar, porque o próprio método retorna um array, então não faz tanto sentido validar se ele é array. Eu vou ficar aqui diretamente se ele é vazio, retorna um array vazio pra mim. Então, se eu rodo aqui agora, tem que falhar. Se eu rodei um composer-check só pra dar um pinch, ó, falhou. Beleza, expectorou um exception de notas implementadas. Então, agora no nosso find-all, eu vou retornar este array. Então, pra isso, a gente pega o nosso record, recebe this model, e aqui eu utilizo o método get, por enquanto. Agora que eu tenho nossos records, eu posso simplesmente, eu podia chamar aqui direto, ontoArray. Ele converte esses valores para array, mas ele converteria pra um array puro. No caso, a gente quer que converte esses dados, ou seja, esses registros, para um tipo de entity, ou seja, de plano. Vamos fazer isso aqui, ó. Por ora, eu vou simplesmente fazer passar.

**[03:04]** Então, eu não vou me preocupar com isso não. Eu vou simplesmente retornar aqui, ó. Opa. Return parts to array. Não exatamente o que a gente quer, mas pra fazer o teste passar. Esse já passa. Ó, passou. Não quer dizer que tá certo, mas passou. Beleza. Então, pra esse primeiro teste aqui, tá atendendo. Pelo menos passou. O que a gente espera. Espera que o retorno é um array vazio. O retorno é um array vazio porque não tem nenhum registro. Num segundo cenário, a gente tem que verificar se os itens retornados são do tipo entity. É importantíssimo isso, porque a gente garante o tipo de retorno. Porque no PHP não é igual o TypeScript ali, que a gente conseguiria definir que o retorno é um array de entidades. A gente vai fazer um teste pra validar esse retorno. Validar o tipo retornado. Beleza. Ok, já tá ok, mas eu já vou deixar esse cara aqui certo.

**[04:02]** Pelo menos eu acho que vai ficar certo. Então, o que eu vou fazer? ArrayMap. Lembrando também que tem o próprio map do Eloquent. Como é que retorna uma collection, eu posso ter o próprio map do Eloquent. Aqui eu pego o model, cada registro é um record do model e retorna uma entity. Olha só que coisa linda. Eu faço o record all e vou aqui direto. Aqui vai dar certo. A recepção ali é porque eu espero que vai dar certo.

**[04:52]** Porque aqui, deixa eu deixar ele mais... Vou ter que escrever um array. Porque eu espero um array, ele tá passando uma collection. E agora sim. E agora sim, ele tá convertendo cada item para um objeto da nossa entity. Perfeito, é isso que a gente precisa. Então, já implementou aqui com sucesso, com louvor por enquanto. Lembrando, obviamente, depois a gente vai infiltrar esse cara aqui pra aplicar os filtros. Mas, a ideia aqui de retornar vazio já atendeu. E bora continuar.

---

← [Testando o retorno da entidade do repositório](../m09-camada-de-infra-de-planos/f340-m09-a07-testando-o-retorno-da-entidade-do-repositorio.md) · [Testando o find all retornando vários registros](../m09-camada-de-infra-de-planos/f340-m09-a09-testando-o-find-all-retornando-varios-registros.md) →
