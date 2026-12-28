---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Factories"
aula: 4
titulo: "Criando Factory de Customer"
duracao: "10:20"
status: transcrita
conteudo_id: 7821
video_id: "564808f0-f3be-4a13-8bad-005147c6c25a"
temas: []
---

# Criando Factory de Customer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Factories](f319-m11-factories.md)

← [Implementando Factory de Product](../m11-factories/f319-m11-a03-implementando-factory-de-product.md) · [Fabricando o agregado de Order](../m11-factories/f319-m11-a05-fabricando-o-agregado-de-order.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior nós criamos a nossa Factory de produtos, tá? Agora a gente vai criar a Factory de Customer, legal? E essa Factory, ela vai ser um pouquinho diferente em alguns aspectos, tá? Então eu já vou criar aqui um folder chamado de Factory, tá? Nesse folder Factory eu vou criar um arquivo aqui pra mim de customer.factory.spec.ts, tá? Nesse cara aqui eu vou dar um describe, tá? E nesse describe eu vou colocar CustomerFactoryUnityTest, e esse cara aqui pra gente.

**[01:04]** E agora a gente vai ter que fazer o seguinte, tá? A gente vai pedir pra ele criar um novo cliente aqui pra gente, tá? Agora como que a gente cria um cliente novo aqui pra gente? Basicamente a gente só passa o nome, né? Se a gente olhar a assinatura de um Customer nosso, é basicamente o nome. Vamos dar uma olhada na entidade de Customer? Vamos lá, Entity, o Customer, e a gente vai perceber aqui que o nosso Customer, ele tem que ter um id e um nome, né? Então basicamente a gente tem que passar um id e um nome. Eu não quero ficar responsável por criar o id de um novo cara quando eu tô criando um novo objeto, tá?

**[01:53]** Então o que que eu posso fazer aqui nesse meu caso? Eu posso fazer o seguinte, eu posso aqui na minha Factory passar apenas o nome do cara aqui pra mim, legal? E depois eu vou simplesmente esperar que o id do Customer seja defined, que o nome seja John, e que o address desse cara ele seja undefined, porque no final das contas a gente não passou o endereço desse cara, legal? Então basicamente é isso aqui que a gente precisa em relação a essa nossa Factory, tá? Um grande ponto aqui que a gente tem que se ligar é que a gente não criou o arquivo ainda. Então vamos criar aqui o nosso arquivo da nossa Factory. Então vamos lá, Customer.Factory.ts, export default class CustomerFactory, e aqui ele já tá me trazendo como que eu posso trabalhar com a minha implementação, legal?

**[03:02]** Então galera, com isso aqui a gente já tá retornando. Nesse caso aqui, eu não tô retornando a interface de Customer, corretamente, de forma correta eu deveria retornar, mas eu só tenho um Customer aqui, a gente tá seguindo o exemplo, então eu não tô querendo retornar o cara concreto aqui, beleza? A interface aqui eu poderia criar uma interface de Customer, legal? Agora, o que que acontece? Esse cara aqui, ele tem que funcionar pra mim, legal? E o Customer.address aqui no final das contas, deixa eu só dar uma olhada, o address ele não tá sendo chamado, né?

**[03:53]** Então eu vou fazer o seguinte, eu vou colocar aqui, get address, retorna o address aqui pra gente, que é o nosso value object, legal? Então esse cara aqui, ele devia tá chamando aqui pra gente, get address, retorna um address aqui pra gente, Customer.address aqui, tá bom, deixa dessa forma, deixa eu voltar desse outro jeito, galera, só pra não dar ruim aqui pra gente, tá? Então isso aqui agora tem que passar, então eu vou rodar, tem que passar, ele tem que retornar um client aqui pra mim, passou, beleza.

**[04:47]** Agora, o que que eu quero fazer, galera? Eu quero fazer o teste de criar um cliente, mas que a gente já possa passar o endereço desse cara, tá? Eu quero um cliente mais completo, então o que que eu posso fazer assim, ó? Eu posso querer criar um cliente com um endereço, então vamos ver se o Autopilot me ajuda. Olha só, it should create a Customer with an address, vamos ver como é que ele me ajuda. Vamos ver como é que o Copilot, ele me ajuda nesse ponto aqui, então vamos lá, quando eu quiser criar um cliente, o Copilot ele vai mais me atrapalhar dessa vez do que me ajudar, então vamos lá, galera, o que que eu quero fazer?

**[05:35]** Quando eu quiser criar um novo cliente, e que esse cliente, ele venha com endereço, eu vou fazer algo um pouco diferente, eu vou assim, eu vou fazer o seguinte, create with address, legal? Sendo que esse address que eu quero passar aqui nesse momento pra mim, seja o endereço que a gente tá trabalhando, legal? E eu só vou fazer uma melhoradinha aqui, dar uma de clean code, galera, que eu vou chamar esse cara aqui só de create, tá? Porque é óbvio que é pra ele criar, é óbvio que é um Customer, né? Então vamos lá. Agora, já que eu tô trabalhando dessa forma, eu quero criar esse cara passando um address, tá?

**[06:26]** Então eu vou criar um address aqui, eu vou colocar aqui, const address aqui pra mim, que é igual a new address aqui pra gente, legal? Basicamente é isso aqui, porque ele tá reclamando, vamos lá, então, o nosso address aqui, ele precisa ter o quê? Qual que é o padrão do nosso endereço, meu povo? Tem uma hora que o Copilot mais atrapalha do que ajuda, né? Aqui ó, street, number, zip code e cidade.

**[07:11]** Então eu vou colocar aqui ó, street, o número 1, o zip code, 13330, 250, e a cidade São Paulo. Então a gente não tem estado, beleza. E agora, aqui, nesse create with Customer, eu vou passar esse address aqui, tá? E esse create with address, ele vai ter que, no final das contas, o seguinte, ele vai ter que retornar um ID, ele vai ter que retornar um nome, e o address tem que ser do tipo address, e ele tem que ser esse address aqui pra gente, legal?

**[07:59]** Obviamente que aqui ele vai falhar, né? Então vamos criar agora esse método aqui, vamos ver se o Autopilot me ajuda. Public static create with address, vai retornar um Customer, e ele vai retornar um novo Customer, tá certo? Sendo que o meu address que ele tem que importar, aqui pra gente, legal? Mas o que eu vou fazer? Eu vou fazer diferente, né? Eu vou colocar aqui ó, const Customer é igual a New Customer, e aqui eu vou colocar Customer Change Address pra esse cara aqui, legal?

**[08:47]** E esse Customer, eu não sei porque ele tá reclamando, public static, ah, eu não tô retornando, né? Return Customer aqui pra mim, legal? Então esse cara aqui tem que funcionar, então se eu olhar aqui ó, eu tenho um create with address, então eu vou dar um run aqui agora pra mim, ele tem que passar total. Show de bola, galera! Então olha só que interessante, galera! Uma coisa aqui pra gente que é extremamente importante, olha só, eu consigo criar, utilizar minha Factory com métodos expressivos pra criar variações de um mesmo objeto, tá?

**[09:37]** Então eu poderia, por exemplo, trabalhar pra criar um Customer onde eu escolho o ID, tá? Esse Customer with ID, né? Create with ID and Address, então eu passo o ID e daí ele não vai criar o ID automaticamente. Então perceba que quem vai utilizar essa Factory não tem que ficar preocupado com detalhes de implementação, tá? Então isso aqui é um ponto super, mas super importante pra gente, legal? No nosso próximo vídeo aqui que a gente vai fazer, a gente vai criar uma outra Factory, mas essa Factory é mais complexa, porque ela tá criando um agregado de order, onde tem order, tem item, tá? Então vamos ver como é que isso aí funciona no próximo vídeo.

---

← [Implementando Factory de Product](../m11-factories/f319-m11-a03-implementando-factory-de-product.md) · [Fabricando o agregado de Order](../m11-factories/f319-m11-a05-fabricando-o-agregado-de-order.md) →
