---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 6
titulo: "Testando exceptions do repositório com o pest php"
duracao: "08:35"
status: transcrita
conteudo_id: 13091
video_id: "e54a8c82-bdfc-40cd-865d-5cfc4a6a4f49"
temas: []
---

# Testando exceptions do repositório com o pest php

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Teste de integração do repositório validando persistência](../m09-camada-de-infra-de-planos/f340-m09-a05-teste-de-integracao-do-repositorio-validando.md) · [Testando o retorno da entidade do repositório](../m09-camada-de-infra-de-planos/f340-m09-a07-testando-o-retorno-da-entidade-do-repositorio.md) →

## Transcrição

**[00:00]** Então vamos continuar com o nosso teste de integração do repositório, a gente está testando exclusivamente o repositório, eu poderia testar o usecase aqui indiretamente testar o repositório, ok também, bom, vou vir aqui no nosso repositório e o que a gente tem? A gente já testou o nosso metainsert, tanto se ele inseriu realmente no banco de dados e se ele está retornando os dados de forma correta, beleza. Agora a gente pode testar esse cara aqui também, esse findbyid, ok, então vamos testar este carinha daqui, vamos lá no nosso plano repositório, teste, eu vou testar primeiramente o estado de falha, vamos fazer um teste, aqui na descrição, show, shows, exception, none, not found, quando não encontrar, nosso plano, certo, como é que a gente faz a nossa brincadeira, então vamos criar aqui o nosso repositório, como a gente está vendo esse cara aqui em vários lugares, a gente pode até criar aqui uns hooks, eu faço um beforeEach, eu vou passar uma função, por enquanto apenas uma arrow function, nessa arrow function eu faço isso daqui, eu faço um dis, que aí eu jogo isso de forma global dentro do nosso projeto, agora aqui onde eu

**[01:43]** tiver que fazer a referência de plano, eu não faço simplesmente plano, eu faço displano, disrepositório, repositório insert, insert, aqui eu não preciso mais de dis, então skip aqui para não dar erro, skip, skip é só para pular esse teste aqui por enquanto, daqui de novo, maravilha, continua passando da mesma forma, removo o skip, como é que eu estou no skip, eu posso utilizar o long para testar apenas este daqui, alguns recursos aí bem legais, agora eu pego o nosso repositório, vou testar o metafindbyid, aqui eu vou passar um valor fake, e o que eu espero nesse cenário aqui, eu espero que ele estoure um exception, um closeException, e aqui eu falo qual o tipo de exception, que é justamente o nosso notFoundException, a gente já tem esse notFoundException, vai dar certinho, notFoundException, aqui é int notFoundException, a gente tem essa entidade, se eu não me engano, int notFoundException, eu espero que ele estoure essa exception aqui, tem ela aqui bonitinha, int notFoundException, é closeException, é closeException, não closeException, e eu posso inclusive validar

**[03:23]** qual mensagem foi estourada, poderia, aqui eu posso passar a entidade, ou seja, a exception e a mensagem, então nesse caso eu espero que simplesmente estoure uma exception, se eu rodar aqui, vai falhar, vai falhar porque não está estourando exception, está estourando exception diferente do que deveria, agora a gente tem que fazer a implementação, então pode ser isso aqui, lembrando que eu podia estourar a exception aqui, eu podia subir isso e estourar lá no nosso useCase, mas particularmente eu vou estourar aqui no próprio repositório mesmo, então faz aí mais questões de implementação, as vezes você simplesmente retorna um NULL do seu useCase, ou seja, aqui eu posso permitir retornar um plano, um NULL, se eu retornei NULL lá no useCase, eu estouro a exception, aí eu deixo a lógica no useCase, aí fica aí o seu critério, certo ou errado a forma de implementar.

**[04:18]** Então aqui o Larvel tem o nosso model, onde diz model, e tem o findOrFail, tem que fazer esse if aqui, porque se ele não encontrou, aliás, o findOrFail estoura uma exception de not found, mas no caso a gente precisa estourar uma exception específica, porque senão não vai funcionar, então vamos refazer isso aqui, vamos fazer diz model, model, find, então vou tentar encontrar o registro pelo ID, se encontrou, se encontrou esse registro, eu vou fazer uma operação, se não encontrou, eu vou estourar a exception, então eu faço um new, não exception, mas aqui a gente vai fazer um entity not found exception, entity not found exception, plano not found, perfeito, mas se encontrou, a gente tem o nosso model, agora se eu faço simplesmente um return, diz que a gente é o nosso convert, passamos o model, perfeito, já está implementado na realidade, vamos ver se vai estourar a exception, olha só, não foi, indefinido method closeException, escrevi errado, agora meu teste está errado, closeException, closeException, nossa não, nossa,

**[06:05]** ataca aqui, espera que seja do tipo probable, mas ali a gente entendeu de exception, vamos ver se ele tem outra opção de method aqui, closeModel, exception, o problema é que esse cara aqui, entity not found exception, ele precisa ser do tipo probable, mas aqui se a gente entendeu de exception, vou dar aqui para probable, vai dar certo, vai dar certo, mesmo, show, e bom, se não, agora a gente tem que validar se isso aqui não quebrou outras coisas também, vou fazer esse teste aqui, aqui na realidade, deixa eu ver se não estou comendo bola, porque aqui não resolveu, vamos no framework de testes, close, close, e aqui tanto faz, vou voltar aqui para evitar problemas em outros lugares, deixar aqui original mesmo, você tem que entender de própria exception, vou utilizar exception, faz sentido também, só que eu deixo original,

**[07:50]** agora sim, e no close eu posso passar a exception e a mensagem, inclusive eu posso validar a mensagem, por enquanto eu vou validar apenas a exception, passou, maravilha, e eu posso validar a mensagem aqui também, se retornar a mensagem, a mensagem, mapFile, perfeito, inclusive a mensagem a gente validou aqui também, então por isso a gente tem o nosso primeiro teste do findById, quando passa o valor de um registro que não existe, agora a gente vai passar de um registro que existe, e bora continuar.

---

← [Teste de integração do repositório validando persistência](../m09-camada-de-infra-de-planos/f340-m09-a05-teste-de-integracao-do-repositorio-validando.md) · [Testando o retorno da entidade do repositório](../m09-camada-de-infra-de-planos/f340-m09-a07-testando-o-retorno-da-entidade-do-repositorio.md) →
