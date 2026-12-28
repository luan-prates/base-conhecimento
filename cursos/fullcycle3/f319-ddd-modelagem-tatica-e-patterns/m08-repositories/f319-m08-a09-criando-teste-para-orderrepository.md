---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Repositories"
aula: 9
titulo: "Criando teste para OrderRepository"
duracao: "11:35"
status: transcrita
conteudo_id: 7802
video_id: "5b61e489-36ba-4ddf-8a80-35ba9aa821dc"
temas: []
---

# Criando teste para OrderRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Repositories](f319-m08-repositories.md)

← [Modelando Order e Items](../m08-repositories/f319-m08-a08-modelando-order-e-items.md) · [Implementando OrderRepository](../m08-repositories/f319-m08-a10-implementando-orderrepository.md) →

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora de a gente começar a escrever o nosso teste para que a gente consiga fazer a nossa brincadeira aqui. O meu objetivo desse repositório vai ser a gente criar apenas uma ordem, depois eu vou deixar o restante pra vocês. Agora a grande pegada aqui vai ser o seguinte, eu não sei se você percebeu, mas quando a gente está falando de ordem, a gente está falando de ordem, de customer, de item e de product. Então nesse caso aqui eu não vou poder trabalhar apenas com o Customer Model, eu vou ter que trabalhar também com o Order Model. Então vamos lá, cadê o nosso Order Model? Eu vou estar trabalhando também com o Order Item Model e também com o meu Product Model aqui também, porque senão ele vai dar ruim aqui no meu SQLite. E agora que a gente já tem esse camarada aqui, o meu Copilot falando o seguinte, should create a new order.

**[01:08]** Então olha só que bacana aqui pra mim. Eu vou fazer o seguinte agora aqui, a gente vai começar a definir essa nossa nova ordem aqui, de acordo com o que a gente criou. O nosso ponto principal aqui é o seguinte, eu vou ter que ter um repositório, então vou colocar Customer Repository, que a gente não criou ainda, mas tudo bem, é igual a New Customer Repository. Repository aqui pra mim. Aí o que eu vou precisar? Eu vou precisar criar um novo cliente. Então vou colocar aqui, const Customer é igual a New Customer. E esse New Customer aqui, eu acho que ele já tem mapeado aqui pra gente.

**[02:06]** Deixa eu só ver se ele está importando esse camarada. Customer é a nossa entidade, é isso mesmo. Só ver se ele importou aqui, bonitão. Customer Model Entity, está importado aqui galera. Então o meu Customer inicial aqui pra mim, vai ser o ID dele, que é 123. E eu vou colocar o nome dele, que é Customer1, aqui pra mim. Legal? Agora que eu tenho isso, o que eu vou fazer? Eu vou criar um endereço para esse cara. Const Address é igual a New Address, aqui pra mim. E esse New Address aqui, ele vai ter ali Street e etc, que nem a gente já fez. Aqui o número é 1. E beleza, agora o que a gente vai fazer? A gente vai adicionar o endereço pro Customer. E a gente chamou esse método de Change Address. Change Address aqui pra gente. E agora o que eu vou pedir pra ele fazer? Eu vou pedir pra ele criar um novo Customer. No meu repositório. Obviamente galera, a gente não tem esse repositório criado aqui, né? Ah não, esse aqui a gente já tem criado, tá tudo certo.

**[03:38]** Então eu consegui criar o meu Customer. Agora que eu já tenho o meu Customer criado, agora sim eu vou criar meu Product, né? Então eu vou criar, const Product Repository é igual a New Product Repository. Beleza, aqui eu vou criar um novo Product, tá? Deixa eu importar esse cara aqui pra mim, tá? E agora eu vou persistir esse cara aqui. E agora vamos lá, agora é a hora galera, porque a gente vai criar o nosso Item, depois a gente vai criar a nossa Ordem. Então eu vou colocar const Ordem Item é igual a New Ordem Order Item, aqui pra gente, que é esse cara aqui. Nesse Order Item aqui, eu vou até colocar aqui embaixo, eu tenho o ID que é, eu vou colocar o item 1, eu vou colocar aqui o nome do produto aqui, né?

**[04:44]** Eu vou colocar Product.name, Product.price, o Product.id aqui pra mim, e a quantidade desse produto que eu vou colocar 2, quantidade 2 aqui pra mim. Legal? Agora que eu tenho o meu Item, eu vou criar a minha Ordem, tá? Então eu vou criar const Order, deixa eu ver qual que é a melhor forma, a gente tem que criar a nossa Ordem, né? Então eu vou colocar aqui const Order Repository é igual a New Order Repository. Esse arquivo aqui a gente não tem ainda, tá? E aqui eu vou colocar await, né? await OrderRepository.create, e aqui eu vou passar a minha Order, que eu vou ter que criar ela ainda, né? Então a minha Order eu vou criar aqui, const Order é igual a New Order, aqui pra mim, e essa Ordem aqui que é eu vou colocar Ordem123, o CustomerId 123, e os itens, né? Que eu vou colocar o nosso Order Item aqui dentro, legal? E aqui o meu Order Repository, ele cria a minha

**[06:30]** Order, legal? Agora, o que que vai acontecer aqui pra mim, meu povo? Eu vou querer, já que eu criei, eu quero recuperar esse camarada e verificar se esse dado realmente ele foi criado, tá? Então agora sim eu vou chamar o meu Order Model, então eu vou criar aqui, const Order Model, que esse cara aqui eu tenho certeza que ele vai trazer pra mim, porque esse cara aqui eu tô chamando o modelo do RM direto, né? Então eu vou colocar OrderModel.find1, o ErrorId é igual a OrdemId, né? E o meu OrdemId é o 123, e aqui eu vou ter que criar um relacionamento, tá? O meu Order dele não tá trazendo, provavelmente porque eu não tenho um GetId, né? Então eu vou colocar aqui, um GetId, ReturnId, beleza? Vamos lá, e aqui, o que que eu preciso fazer no final das contas é falar que eu quero que também ele traga todos os itens da ordem de uma vez, tá? Que eu não preciso fazer uma consulta. Lembra que a gente tem nesse Order aqui, a gente tem itens, eu quero que esses itens já venham preenchidos.

**[07:57]** Então nesse caso aqui, eu vou ter que passar um Include, tá? E aqui eu vou falar que o Include de Items aqui pra mim, legal? Então basicamente é isso aqui, tudo bonitão. Então agora, o que que eu quero trazer? Eu quero pegar todos os dados do meu OrderModel, e bater item a item com o que eu criei do meu repositório, legal? Então eu vou dar um expect ordermodel.tojson.toStrictEqual E agora, o que vai vir é brincadeira, galera. A gente vai ter que colocar todos os caras.

**[08:54]** Então o id é 1, 2, 3, o CustomerId é 1, 2, 3, o total é 20, mas eu vou colocar aqui order.total, vou colocar também agora os itens. E os itens aqui, vamos ver, eu tenho o id, que é o order.item.id, e se ele não tem o id, é porque ele não tem o set. Ah, na realidade eu tô colocando errado, order item, né? Cadê meu order item aqui? Meu order item, ele provavelmente não tem o id, né? Então, getId, show de bola.

**[09:48]** Então vamos lá. orderItem, como que é o nome da minha variável? orderItem.id Depois do orderItem.id, eu tenho o name desse cara, que é orderItem.name, eu tenho o price, orderItem.price, eu tenho o quantity, orderItem.quantity, e eu tenho o orderId, que vai ser 1, 2, 3, que é o do order.id. E esse meu orderItem também não tem name, então vamos criar um name aqui pra ele.

**[10:36]** Galera, não sei se vocês perceberam, mas eu só vou disponibilizando os gets aqui pra mim, conforme eu vou precisando, perceba, não vou criando um monte de método à toa aqui pra mim. Então, orderId é 1, 2, 3, depois eu fecho esse cara, fecho os meus itens, e tá feito. Então agora galera, nesse momento aqui, eu tenho o meu teste. Ficou um teste grande, mas galera, dá trabalho fazer? Dá. Mas uma vez que tá feito, você tem tranquilidade que todas as outras vezes que você for rodar o seu programa, tudo vai funcionar.

**[11:24]** Então, no nosso próximo vídeo, a gente vai criar esse nosso orderRepository e botar tudo isso pra funcionar. Show de bola? Então, até o nosso próximo vídeo.

---

← [Modelando Order e Items](../m08-repositories/f319-m08-a08-modelando-order-e-items.md) · [Implementando OrderRepository](../m08-repositories/f319-m08-a10-implementando-orderrepository.md) →
