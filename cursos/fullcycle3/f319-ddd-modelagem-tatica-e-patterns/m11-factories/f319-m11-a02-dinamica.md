---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Factories"
aula: 2
titulo: "Dinâmica"
duracao: "06:31"
status: transcrita
conteudo_id: 7819
video_id: "d3110401-8cd8-4570-80ae-9280f2dc181b"
temas: []
---

# Dinâmica

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Factories](f319-m11-factories.md)

← [Conceituando Factories](../m11-factories/f319-m11-a01-conceituando-factories.md) · [Implementando Factory de Product](../m11-factories/f319-m11-a03-implementando-factory-de-product.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente falou um pouquinho sobre essa definição e como o Eric Evans vê essa pegada de Factory. Agora a gente vai entender um pouquinho por uma imagem como é que funciona essa dinâmica. Beleza? Então vamos lá. Seguinte pessoal, essa chamada aqui basicamente é um comportamento de como que a gente vê uma Factory. Como assim? Olha só que interessante pessoal, toda vez que a gente precisa criar um objeto complexo, no final das contas a gente consegue perceber que a gente pode delegar essa necessidade para um objeto fazer isso. Então olha só que interessante, eu tenho ali o Client, e esse Client é quem está precisando utilizar e criar esse objeto.

**[00:57]** Então esse aí é um ponto. Agora a gente tem a Factory, então basicamente o que acontece? O Client vai especificar para a Factory o que ele precisa, ou seja, ele de uma forma mais expressiva possível, inclusive ele vai falar para a Factory, Factory eu preciso de um novo produto, Factory eu preciso de uma nova ordem de serviço, Factory eu preciso de um novo cliente. E a Factory vai falar, ah meu filho, você precisa, mas como que esse produto? Fala aqui para mim. E daí o Client vai passar parâmetros para a nossa Factory, e aí o que a nossa Factory vai fazer no final das contas ainda? Ela vai pegar esses parâmetros, baseado nesses parâmetros ela pode ter regras internas para decidir qual tipo de produto, e quando eu falo produto, qualquer classe concreta ela vai criar, e baseado nessa classe concreta ela vai dar aquele new internamente, vai botar todas as dependências e vai retornar o produto criado ali para a gente. Agora um ponto importante que a gente tem que se ligar, é que a Factory ela não é uma responsável por criar apenas necessariamente para a gente uma única classe, a Factory ela cria agregados inteiros, então por exemplo, vamos imaginar que eu quero criar uma order, então eu vou falar ali para a minha Factory, olha eu quero criar uma nova order, o ID da ordem é esse, o valor total é esse, esses aqui são os produtos que eu vou criar, esses itens dos produtos não

**[02:45]** precisam ser uma outra classe, você pode especificar num array, a Factory recebe essa pegada, ela vai criar esse objeto com todas as regras para que aquele agregado seja válido o tempo todo, e aí vai retornar aquele agregado pronto para utilização, então é basicamente essa pegada aqui que a gente precisa fazer. Agora tem um ponto importante que a gente tem que se ligar, toda vez que você vai criar um objeto, a Factory ela quer criar esse objeto para você, ela precisa criar esse objeto, mas dependendo da regra que você precisa, você pode falar para ela, olha, esse objeto que alguém está querendo criar, ele tem um tipo, baseado nesse tipo, você pode criar, instanciar um objeto do tipo A, do tipo B, do tipo C, mas se você perceber, esse tipo, aí no final das contas, ele é só um detalhe, porque no final das contas, a gente não vai depender do objeto concreto, a gente vai depender de uma interface, então isso vai fazer com que nós possamos fazer a chamada e conseguir criar os maiores, os principais objetos de uma forma diferente, tendo uma interface comum, então assim, vamos imaginar que você tem um produto A, que tem uma classe, que implementa

**[04:26]** a interface de um produto, vamos imaginar que você tem um produto B, que tem uma classe específica para o produto B, que implementa essa mesma interface, então para a Factory, esses dois produtos são simplesmente uma diferença do outro, ele tem uma diferença de implementação, mas eles são o mesmo, porque eles implementam a mesma interface. Lembrando pessoal, que a gente não pode esquecer, que imagina que você tem um produto A, e o produto B, ele estende do produto A, com propriedades diferentes, vou imaginar então que você tem um produto, e aí você cria um outro produto, sei lá, são eletrônicos, e esses eletrônicos, eles tem que ter ali propriedades diferentes, ele tem que ter, sei lá, se é 110, se é 220, coisas desse tipo, coisas que esse cara aqui não necessariamente tem.

**[05:23]** Então, olha só que interessante, mas a sua Factory, ela vai ter que poder construir qualquer um desses caras, e nesse ponto, que acaba entrando um item do solid aí para a gente, que você vai ter que sempre tomar cuidado, que é o princípio de substituição de Liskov, onde ele fala que a classe que foi estendida, a classe filha, no final das contas, ela pode ser substituída completamente pela classe pai, na hora que você for fazer qualquer chamada para ela, então isso aí é um ponto importante. Então, se você tomar cuidado com esse princípio, você também não vai ter nenhum problema quando você tem um objeto base, e sai criando diversos outros tipos de objetos baseados nele, desde que você siga esse princípio de substituição de Liskov, legal?

**[06:16]** Mas o seguinte, eu sei que muita coisa pode ter ficado, inclusive, meio que nebulosa aí para você, tá? Então, vamos botar a mão na massa, e a gente ver tudo isso funcionando na prática, beleza? Então, um grande abraço aí para você, e vamos lá!

---

← [Conceituando Factories](../m11-factories/f319-m11-a01-conceituando-factories.md) · [Implementando Factory de Product](../m11-factories/f319-m11-a03-implementando-factory-de-product.md) →
