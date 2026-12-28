---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Exemplo de uso freestyle do REST"
aula: 8
titulo: "Difícil de cachear"
duracao: "06:50"
status: transcrita
conteudo_id: 14746
video_id: "20d746f8-6c85-44d6-8781-592350af2471"
temas: []
---

# Difícil de cachear

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Exemplo de uso freestyle do REST](f406-m03-exemplo-de-uso-freestyle-do-rest.md)

← [Não ser stateless](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a07-nao-ser-stateless.md) · [Não ter padrão no retorno dos dados](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a09-nao-ter-padrao-no-retorno-dos-dados.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuando essa saga aqui do nosso curso de REST, o que nós vamos falar nessa aula está relacionado também com a filosofia de ser stateless. Essa nossa API é difícil de fazer cache. Por quê? Porque ela é stateful. Só de um pedaço ser stateful já atrapalha o resto. É porque na hora que eu for lidar aqui com o carrinho, eu tenho que lidar com um cookie, que não é um cookie de autenticação, mas tem um cookie envolvido. E eu coloquei aqui também um cenário que às vezes você tem ali uma autenticação híbrida na sua API. Não, é por algum motivo que você tem que manter ali uma autenticação por cookie sessão, quando eu clicar aqui nessa rota, tem até um logged nem um JSON aqui, a gente nem sabe o que é, mas aí ele cria aqui o cookie de autenticação, então eu tenho o cookie que iria para o cliente e a sessão que fica no servidor, o que acontece na hora que eu for fazer um cache?

**[01:07]** A gente está falando aqui de cache em nível de servidor. Normalmente, uma infraestrutura para poder lidar com essa API seria ter o Nginx com o Proxy Reverso ou qualquer outra ferramenta igual ao Nginx e aí um Node Server. Tem um Node Server aqui, eu não exponho o Node diretamente. server, tem um node server aqui, eu não exponho o node diretamente. Então eu quero fazer lá o cache do meu barra products, list products. E eu posso fazer o cache diretamente no indnex. E se eu trabalho com essa autenticação híbrida, a qualquer momento, em qualquer endpoint, e até mesmo no próprio cart ali ou mesmo, às vezes um endpoint que não é eu não preciso do cookie necessariamente, mas o meu frontend ali, na hora que eu faço a chamada com o browser, ele acaba enviando então vai chegar aqui no endnext, eu vou fazer o cache desse cara.

**[02:06]** Ele faz o cache em relação à rota que está sendo acessada, cacheando também o header. Então você teria que tirar o cookie, porque senão se você fizesse o cache também com todos os headers, incluindo o cookie, quando outro usuário acessasse, o Nginx iria retornar o cache retornando o cookie do carrinho ou de autenticação de outra pessoa se estaria expondo totalmente a sua aplicação então quando você mantém estado também é difícil fazer cache, quando também você não tem um padrão nas suas ur, acontece muitas vezes de numa URL, por qualquer motivo, a gente chega lá e coloca assim userID é igual a alguma coisa, você está querendo rastrear o usuário que está usando alguma coisa assim, inocentemente você vai lá e acrescenta isso aqui.

**[03:00]** E na hora que vai fazer o cache você vai fazer o cache, você vai fazer o cache contendo essa informação, então outro usuário que acessar vai ter acesso a essa informação aqui. Você tem um baita exposição de segurança da sua API. Tem como remover isso? Sim. Tem como remover o cookie? Sim. Mas a questão é que aí, está vendo? A gente está fazendo uma arquitetura aqui que é sempre uma costura, uma camisa que você está sempre colocando retalhos ali. A gente não tem uma arquitetura, de fato, independente. E fora que a sua API vai crescendo, você depois perde o controle.

**[03:50]** Na hora que você está fazendo aqui a remoção do cookie, você testou? Você tem testes para poder garantir que o cookie não está sendo armazenado corretamente, que essas informações aqui não estão sendo armazenadas? É melhor você não armazenar essas informações e permitir que a sua aplicação cresça mais facilmente você não tem que fazer essas verificações, então se eu tenho que rastrear usuário, não é aqui não é na URL sayStatus vai dificultar esse tipo de cache aqui claro que eu poderia fazer um cache em nível do node server lá um cache local, que a gente chama, usando o Redis, banco de dados, memória, enfim. Sim, eu poderia fazer um cache nesse nível. Mas um cache no seu servidor web, às vezes eu posso ter aqui nessa arquitetura um intermediário no meio.

**[04:41]** Lembre-se que eu posso ter vários componentes se comunicando uma malha complexa para que eu exponha os serviços isso está tudo dentro da web a web foi criada com esse pensamento então esses componentes tem que ser independentes quando eles não guardam estado quando eles são stateless, não são stateful, eu permito também que se faça cache de uma forma eficiente. Se você tem aqui, no caso, o IndieNext já fazendo cache, você vai ter uma velocidade para poder retornar essas informações, nem na sua aplicação vai acabar batendo. Então, já vamos ficar ligados nisso também. Outra coisa, já que é um aviso.

**[05:32]** Quando eu estou consultando algo, a gente tende a usar em 99% das vezes o verbo GET. Se você está consultando alguma coisa com post, é possível fazer cache de um verbo HTTP post? sim, mas aí vai dificultar também porque você vai ter que lidar ali com o BOR e às vezes no BOR dessa consulta que você está fazendo com o post pode ter alguma outra informação e fica estranho você pensar poxa, estou fazendo cache de um post, post não é um método que altera o estado do servidor, quando eu estou consultando eu não faço nenhuma alteração lá, então essa separação dos verbos que já está aqui pelo menos, já ajuda, mas a gente vai encontrar APIs que você faz as consultas todas com post, e aí vai complicar muito mais, porque você não tem essa separação e acaba saindo do controle, né?

**[06:33]** Porque você pode esperar qualquer coisa, sua API vira aquela roleta russa, você aposta para ver o que vai acontecer, e tudo vai se degradando. Show de bola, pessoal? Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Não ser stateless](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a07-nao-ser-stateless.md) · [Não ter padrão no retorno dos dados](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a09-nao-ter-padrao-no-retorno-dos-dados.md) →
