---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 11
titulo: "Implementando o comportamento de adicionar e remover uma categoria"
duracao: "04:59"
status: transcrita
conteudo_id: 8647
video_id: "56faf6c6-abaa-444f-b7ad-7075f26e8285"
temas: []
---

# Implementando o comportamento de adicionar e remover uma categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Testes do comportamento de adicionar e remover uma categoria](../m10-entidade-genre/f330-m10-a10-testes-do-comportamento-de-adicionar-e-remover.md) · [Criar a interface do gateway de genre](../m10-entidade-genre/f330-m10-a12-criar-a-interface-do-gateway-de-genre.md) →

## Transcrição

**[00:00]** Sejam bem-vindos a mais uma aula e na aula de hoje a gente vai implementar os métodos de adicionar e remover categoria, esse comportamento novo no nosso agregado. Então bora pra lá né, deixa eu abrir esse cara aqui, vamos usar esse cara aqui mesmo pra createMethod dentro de genera, vamos devolver o genera mesmo, então ele vai ser um método que segue interface fluente, ele recebe aqui, unatecategoryid, beleza, e aí o que a gente vai fazer, então if categoryid ponto diferente de nulo, a gente vai fazer alguma coisa, se não a gente vai retornar dis mesmo no final porque ele faz isso, dessa mesma forma poderíamos fazer diferente né, se for nulo retorna dis direto, do contrário a gente faz o código aqui, então é como se fosse um if guard, existe esse conceito também, é um if guard, pra garantir que ele não vai seguir essa instrução, aí a gente não precisa ficar colocando o nosso método inteiro dentro de um if, fica um pouquinho mais clear, então o que a gente vai colocar aqui, primeiro de tudo dis.categories é igual a new, ou melhor é igual a add e category, legal, então a gente tá adicionando essa categoria que tá

**[01:44]** vindo nas categorias que a gente já existe, dis.updatedAt é igual a instantutils.now, então a gente agora atualiza a data, a nossa querida data aqui, beleza, esse é muito simples, e o, a gente até pode tirar esse cara aqui desse nosso teste, e agora a gente vai fazer o remove, vamos fazer da mesma maneira, createMethod no gênero, interfaceFluent devolvendo o gênero, categoryId, beleza, retornando dis, final, vamos fazer o mesmo if guard, então se for igual ou igual a nulo, retorna dis, do contrário, a gente vai fazer a mesma coisa, mas ao invés de ser add é remove, show de bola, vamos executar aqui os nossos testes, então, vamos executar todos os testes de uma vez, e, opa, alguns testes quebraram, ah tá, não, show de bola, por que esses testes quebraram? Porque a gente não tá chamando o método update, então vamos lá, esse é o primeiro cara aqui que a gente fez, a gente não passou, é só alterar isso aqui né, a gente tem que passar o expectedName na hora de criar porque a gente não tá chamando o update mais, e aí passou despercebido, então atualizar o expectedName aqui, expectedName

**[03:24]** aqui, esse aqui até tem o update, mas a gente já passa o expectedName direto, aqui é a mesma coisa, agora sim, vamos executar todos os testes, dois falharam, então, vamos ver, o assertTrue, vamos ver cadê, onde é que tem esse assertTrue aqui, assertTrue, updatedJet, ah, perfeito, por que que é isso? Porque a gente não alterou de fato, então o updatedJet tem que se manter o mesmo valor, porque a gente fez o ifguard, lembra? O guard garante que a gente não entrou pra atualizar a informação de fato, então a gente, ele não se manteve a mesma coisa e por isso a gente tem que manter um equals. Ficou de bola, agora o teste passou, então fizemos uns ajustezinhos aqui que passou despercebido na hora que a gente fez o TDD, então é por isso que é importante a gente ter os testes com os asserts completos, por mais que não tenha sido um bug na implementação, acabou sendo um desatento no TDD, mas mesmo assim a gente viu que ele tá sendo testado, então se alguém vier aqui e comentar isso aqui eventualmente, sei lá, em algum refactor, os nossos testes vão quebrar, porque a data deveria ter sido alterada, então é muito importante. Ficou de bola, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes do comportamento de adicionar e remover uma categoria](../m10-entidade-genre/f330-m10-a10-testes-do-comportamento-de-adicionar-e-remover.md) · [Criar a interface do gateway de genre](../m10-entidade-genre/f330-m10-a12-criar-a-interface-do-gateway-de-genre.md) →
