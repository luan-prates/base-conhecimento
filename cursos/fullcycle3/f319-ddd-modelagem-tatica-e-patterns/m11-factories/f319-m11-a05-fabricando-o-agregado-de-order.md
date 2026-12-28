---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Factories"
aula: 5
titulo: "Fabricando o agregado de Order"
duracao: "13:55"
status: transcrita
conteudo_id: 7822
video_id: "21bd3380-3afb-417c-b48a-885a5baa9d2e"
temas: []
---

# Fabricando o agregado de Order

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Factories](f319-m11-factories.md)

← [Criando Factory de Customer](../m11-factories/f319-m11-a04-criando-factory-de-customer.md) · [Palavras finais](../m12-consideracoes-finais/f319-m12-a01-palavras-finais.md) →

## Transcrição

**[00:00]** Olá pessoal, nesse vídeo agora a gente vai fazer a criação da nossa Factory de Order. Essa Factory ela vai ser bem bacana porque para a gente criar uma nova ordem no final das contas a gente precisa também dos dados do item. Então vamos ver como é que a gente pode fazer esse cara aqui. O que eu estou pensando aqui, vamos lá, eu vou chegar aqui no meu domínio, Product aqui, a minha nova ordem, então vou aqui no meu Checkout, vou chamar isso aqui de Factory. E aqui eu vou criar um order.factory.spec.ts E aqui eu vou dar um describe a order.factory.unit.tests Onde aqui eu tenho esse cara aqui para me ajudar, legal?

**[01:10]** Nesse cara aqui, nessa ordem que eu quero criar, como que eu quero definir esse cara aqui? Eu quero poder criar uma nova ordem. E essa ordem aqui ela vai ter uma estrutura para eu passar o processo de criação. E daí eu não dependo da implementação do order, mas sim de como que eu vou passar essas informações. Então eu vou colocar algo desse tipo, it should create an order. Legal? Esse cara aqui, ele tem que criar uma nova ordem, mas eu vou fazer o seguinte, eu vou criar uma interface chamado de Order Props.

**[01:56]** E nessa interface, o que eu vou fazer? Eu vou definir como que eu vou criar uma nova ordem. Então eu vou chamar assim, de Order Props. Sendo que essa Order Props ela vai ser um objeto aqui para mim. E esse objeto eu vou passar o id da ordem, caso eu queira trabalhar. Então eu vou passar esse id. Não é esse cara aqui, uid, é esse cara aqui, que eu quero no final das contas. Depois eu quero o Customer ID. Aqui galera, eu vou passar qualquer id do Customer ID. A gente não precisa. E agora aqui eu vou passar quais os itens que eu vou precisar.

**[02:43]** Então eu vou colocar assim, itens. E aqui eu vou passar um array desses meus itens que eu estou querendo. Então eu vou passar, por exemplo, o id do meu item, que eu vou chamar de uid. O nome do meu item, eu vou chamar esse nome de, pode ser Product1. Eu vou passar o Product ID, que vai ser um id normal. Eu vou passar a quantidade e vou passar o price aqui para mim. Então com isso aqui galera, eu estou definindo a estrutura do dado que eu quero passar na hora de eu criar a minha Factory. Então isso aí é um ponto importante.

**[03:29]** Agora o que eu vou fazer? Olha só que interessante, const order, orderFactory, create, orderProps. E agora o que eu vou expectar? Eu vou expectar que order.id seja orderProps.id. Que Customer ID seja orderProps.id. E que eu tenha, eu vou fazer o seguinte, que o itens.length to be 1. Legal? Ou seja, eu consigo garantir que eu tenho um item aqui nessa minha order. Então agora eu vou implementar esse cara aqui.

**[04:15]** Como que eu vou implementar? Eu vou criar aqui um order.factory.ts. Vou chegar aqui, vou dar um export, default, orderFactory. Vamos ver se esse cara, o Autopilot, ele vai me ajudar. Obviamente que ele não vai conseguir me ajudar como eu estava querendo. Porque ele vai precisar ter um orderProps ali pra gente. Então primeira coisa, ele vai ter que poder retornar uma order. E esse nosso orderProps, eu vou fazer o seguinte. Eu vou definir ele aqui como uma interface. Então eu vou fazer assim, interface orderFactoryProps.

**[05:06]** E esse orderFactoryProps eu vou falar, ele vai ter um id que é uma string. Ele vai ter que ter um Customer ID que é uma string. Ele vai ter que ter um item. E esse item aqui eu não vou chamar de orderId. Eu vou fazer que esse item, ele seja um objeto. Onde ele tem um id. Onde ele tem um name. Onde ele tem um productId. Onde ele tem um quantity. Onde ele tem um price. E que isso aqui seja uma lista aqui pra mim. Legal? Se eu conseguir fazer isso no final das contas. O que que isso significa? Significa o seguinte. Eu agora, eu vou poder, vou chamar de orderFactoryProps. Acho que fica mais claro aqui pra gente conseguir trabalhar.

**[05:55]** Então vai ficar export default class orderFactory. Public static order. Eu vou chamar isso aqui só de props, pra ficar mais fácil. Props. E aqui eu vou colocar o orderFactoryProps. Retornando uma order aqui pra gente. E esse cara aqui. Então o que que eu vou fazer agora aqui? Eu vou definir esse cara aqui. Por que que ele tá reclamando galera? orderFactoryProps. Era a minha cagada no meu Visual Studio Code. Perdoe pela cagada, tá galera? Então o que que eu vou fazer? Eu vou fazer o seguinte. Eu vou fazer assim.

**[06:41]** Já que ele tá recebendo um orderFactoryProps. O meu negócio vai ser o seguinte. Eu tenho que conseguir criar uma nova ordem. E nessa ordem que eu criar. Eu tenho que poder criar os itens aqui nesse meu caso. Pra ele retornar a minha ordem com os itens prontos. Então nesse caso aqui eu vou fazer assim. Eu vou criar um map. Pra criar os meus itens. Mapeando pela quantidade de itens que eu tenho aqui. Aí uma vez que eu tenho esse monte de item. No final das contas eu só vou passar esse item pra minha ordem. Então eu vou fazer o seguinte. Eu vou colocar const. Itens é igual a props.items. O próprio Copilot adivinhou que eu tô querendo fazer isso aqui.

**[07:26]** Então eu vou fazer nesse meu caso. Eu vou retornar um newOrderItem aqui pra mim. Nesse orderItem aqui que ele vai retornar aqui pra mim. Eu preciso ter o itemId. Ter o item.name. O productId. A quantidade. E o price. Legal? Item.productId. Tá certo. Por que ele tá me reclamando aqui? Vamos lá galera. const.items.props.items.map Tem o item retornando um newOrderItem.

**[08:21]** Onde eu tenho o id, o nome, o productId. Galera, qual que é a ordem do meu item aqui? id, name, price, productId e quantity. id, name, price, productId. id, name. O price. O product. E o quantity. Agora sim. Esse cara aqui. E esse cara aqui que eu vou retornar. E esse cara aqui que eu vou ter aqui no final das contas.

**[09:07]** Então é esse new aqui que eu preciso trabalhar galera. Agora um outro ponto importante aqui é que esse map. Aqui onde ele recebe item. É o item dessa forma aqui. O meu copilot tá me atrapalhando galera. Então agora eu tenho os meus itens. Então os meus itens vão criar vários itens aqui pra mim e vai deixar aqui dentro. E agora eu vou dar um return order. Onde eu vou ter props.id, customerId e os meus itens aqui pra mim. E eu vou retornar aqui o order.

**[09:57]** É isso aí. Por que que o meu VS Code agora tá me reclamando? Vamos lá. Props, não é propos. Ah galera, deixa eu só deixar isso aqui como props. Props. Aqui bonitinho. Aqui é props. Aqui é customerId e o item. Então esse cara aqui no props.id, no final das contas, ele vai tá recebendo esse id daqui. Vamos ver agora porque que ele tá cheando aqui pra gente galera. O order. Aqui que ele vai trabalhar. Em tese tá certo meu povo.

**[10:46]** Id. Aqui que ele tem que receber na nossa order. Vamos ver a order da nossa aqui. É id, customerId e itens mesmo galera. Então vamos ver. Id, customerId e itens. Por que que o meu VS Code tá pentelhando dessa forma? Eu tô achando, por incrível que pareça galera, que seja erro do VS Code. Tá. Eu tô achando que é erro do VS Code, porque eu consigo até navegar pelo meu tipo de order. Vamos ver esse cara aqui. OrderFactory. Aquele meu lente eu escrevi errado né.

**[11:36]** Aqui pra mim. E esse cara aqui, que ele tá me chamando. Oh meu Deus Wesley. Que que tá acontecendo com você meu filho? Então vamos ver agora se esse cara aqui tá funcionando. Vamos lá. Eu vou dar um run. E tem que passar. Então eu tenho que receber uma ordem prontinha aqui pra mim pra dar certo. Então vamos lá. Aí passou o nosso cara. Então perceba galera. Então perceba. Esse meu cara aqui não tá preocupado com a complexidade da criação de objetos. Ele tá preocupado com o que eu quero fazer. Perceba.

**[12:33]** Esse meu cara aqui não tá preocupado com a complexidade da criação de objetos. Se vai criar um ordem. Se vai criar um novo item. Se vai ter que atribuir pro item. Botar o item na ordem. Isso não é o nosso papel. É o papel da Factory. Aqui eu simplesmente falo o que eu quero. E ele vai retornar pra mim bonitão dessa forma. Beleza? Pessoal. Era isso que eu queria passar em relação de Factory pra você. Uma vez que a gente entende esse cara. Fica muito mais simples. E eu acho que a grande sacada da utilização da Factory no final das contas. É o que? É você tirar a complexidade do usuário na hora de você criar o objeto. Mas o mais importante.

**[13:19]** Retornar agregados prontos bonitões. Por que? Porque o usuário final pode querer se complicar. O nosso cliente pode se complicar na hora de tentar fazer a montagem desses agregados. A gente vai ter em algum momento. Agregados que são muito complexos de a gente sair criando. E aí nesse momento. A grande sacada. É você utilizar uma Factory. Que abstrai todo esse processo de criação pra gente. Beleza? Então é isso aí galera. Um grande abraço pra você. Tudo de bom. E até mais.

---

← [Criando Factory de Customer](../m11-factories/f319-m11-a04-criando-factory-de-customer.md) · [Palavras finais](../m12-consideracoes-finais/f319-m12-a01-palavras-finais.md) →
