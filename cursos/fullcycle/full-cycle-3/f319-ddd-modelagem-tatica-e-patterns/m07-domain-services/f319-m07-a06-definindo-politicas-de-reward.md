---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Services"
aula: 6
titulo: "Definindo políticas de Reward"
duracao: "06:30"
status: transcrita
conteudo_id: 7697
video_id: "4d4a792a-5f4d-42e6-ae49-65797fe49084"
temas: []
---

# Definindo políticas de Reward

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Services](f319-m07-domain-services.md)

← [Realizando cálculo com OrderService](../m07-domain-services/f319-m07-a05-realizando-calculo-com-orderservice.md) · [Implementando programa de rewards](../m07-domain-services/f319-m07-a07-implementando-programa-de-rewards.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora, tá, pra gente acabar um pouco com essa nossa saga dos Domain Services, tá? Eu quero dar mais um exemplo aqui de situações que nós podemos trabalhar com Domain Services que vai, algo que vai afetar um outro agregado. Tudo que a gente fez agora, a gente realizou um cálculo dentro de um agregado, a gente conseguiu fazer atualizações em lote dentro do mesmo agregado, mas como que eu consigo trabalhar com agregados diferentes, tá? E nesse caso, eu quero fazer uma simulação aqui de algo bem simples, tá? Que vai ser o seguinte, dentro de order ainda, vamos imaginar que a gente tem uma seguinte situação, né?

**[00:53]** Eu quero fazer que toda vez que um cliente contratar alguma coisa no nosso sistema, ele ganhe pontos extra, né? Ele vai ganhar um reward, né? Ele vai ganhar pontos em relação a isso, né? E colocar uma lógica, de forma geral, de ganhar ponto é algo bem simples, né? Mas o grande ponto é que essa operação, ela depende da compra de um cara, num agregado que vai trabalhar com order, mas também vai depender do agregado de customer. Então perceba, eu vou ter que executar uma operação, tá? Que vai mexer com order e vai mexer com customer e baseado nesse resultado, o valor dos pontos, né? De rewards que a gente vai ter, né?

**[01:44]** Nos nossos clientes, vai acabar mudando, né? Então vamos criar aqui o nosso cartão fidelidade aqui do nosso cliente. Somente para ficar um pouco mais claro o que a gente vai fazer, eu vou fazer a seguinte forma, tá? Eu vou tentar deixar um pouco mais claro com essa definição, tá? Eu acho que vai ficar mais simples o que eu tô querendo colocar. Eu vou colocar o seguinte, ó, eu vou colocar it should place an order, legal? Então eu vou falar o seguinte, ó, eu vou criar uma nova ordem aqui pra gente e é basicamente isso que a gente vai fazer, legal? É isso que eu vou fazer. Mas na hora que eu conseguir criar essa minha order, tá? Não é if, é it, né? Quando eu for fazer isso, eu vou precisar do que aqui nesse meu caso? Eu vou precisar de um cliente e eu vou precisar dos itens que vão ser comprados e daí baseado nisso eu consigo criar uma nova ordem, legal?

**[02:44]** Então o que que eu vou fazer aqui nesse meu caso? Eu vou dar um const customer, opa tá difícil, hein? Customer é igual a new customer, legal? Eu vou precisar desse cara aqui. Esse cliente, eu vou falar que ele é meu cliente 1, tá? Eu vou falar que o nome dele é customer 1 aqui pra mim. E perfeito, tem o meu cliente. Agora, o que que eu vou fazer? Olha só que muito louco, galera. Quase. Order item 1 é igual a new order item, onde aqui eu vou ter o meu item 1, eu vou ter o nome do meu item 1, eu vou ter o preço desse cara, tá?

**[03:43]** Eu vou ter o, acho que o ID do meu produto e a quantidade de itens desse cara aqui pra mim, legal? Só pra garantir que a gente tá fazendo tudo certo, deixa eu importar o meu customer aqui pra gente, legal? Então eu tenho um cliente e eu tenho um item e agora o que que eu quero? Eu quero criar uma nova ordem de serviço com esse cara e na hora que eu criar uma nova ordem, eu vou ter a ordem de serviço criada e eu vou ter esse cliente modificado com a quantidade de pontos que a gente vai colocar. Como que eu vou colocar a quantidade de pontos aqui pra ele? Eu vou fazer o seguinte, que a quantidade de pontos dele vai ser igual a metade do valor dos preços, do que ele comprou. Então se ele comprou algo de 10 reais, ele vai ganhar 5 pontos. Basicamente é isso que a gente vai colocar, legal? Então o que que eu vou fazer agora aqui? Eu vou criar um total, order, é igual a orderService, olha só que interessante, ponto placeOrder, ou seja, eu tô criando uma nova ordem, então perceba que eu tô tentando usar uma linguagem expressiva que deixe muito claro o que a gente tá fazendo, legal? Então isso aí é um ponto importante, onde eu vou passar uma lista com os meus itens, e a gente não tem esse método ainda aqui. E agora eu vou ter um expect aqui, eu vou dar um expect aqui pra gente do seguinte, eu vou dar um expect de customer, vou falar com expect de customer, ponto, e eu vou criar uma propriedade aqui

**[05:32]** chamada de rewardPoints, tá? E eu vou falar que esse cara aqui, ele tem que ser 5, porque o valor do nosso produto que a gente comprou é 10, legal? E eu também vou falar que o total da minha ordem, ele tem que ser 10, tá? Então é basicamente isso que a gente tá definindo aqui, tá? Então eu tenho o cliente, eu tenho o item, eu vou criar uma nova ordem baseado num service, então o nosso service tá criando a nossa ordem pra gente, legal? E o mais interessante é que a gente vai sair com a ordem feita, mas com o nosso cliente, com o nosso ponto aqui de reward, legal? Então essa que é a nossa ideia aqui, galera. No nosso próximo vídeo a gente vai fazer essa implementação disso aqui. Bacana?

**[06:28]** Um grande abraço aí, tudo de bom!

---

← [Realizando cálculo com OrderService](../m07-domain-services/f319-m07-a05-realizando-calculo-com-orderservice.md) · [Implementando programa de rewards](../m07-domain-services/f319-m07-a07-implementando-programa-de-rewards.md) →
