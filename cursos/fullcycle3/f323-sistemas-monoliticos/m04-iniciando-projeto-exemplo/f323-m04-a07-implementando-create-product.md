---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 7
titulo: "Implementando create product"
duracao: "07:09"
status: transcrita
conteudo_id: 8502
video_id: "33efc085-6fc1-446f-b368-c7e3a0523fdf"
temas: []
---

# Implementando create product

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Criando teste do ProductRepository](../m04-iniciando-projeto-exemplo/f323-m04-a06-criando-teste-do-productrepository.md) · [Implementando find a product](../m04-iniciando-projeto-exemplo/f323-m04-a08-implementando-find-a-product.md) →

## Transcrição

**[00:00]** Bom pessoal, agora vamos então definir esse teste, o que a gente está imaginando desse cara aqui. Seguinte, eu preciso do meu product repository, então vou clicar aqui, const product repository, legal, e esse meu product repository é igual a new product repository, aqui pra mim. Então eu não vou nem passar o sicolase injetado, vou trabalhar de forma estática mesmo e boas. Outra coisa que eu vou fazer aqui, tá galera, e assim, normalmente os testes eles tem que ser os mais, como que eu posso dizer, independentes do outro. Então o que eu vou fazer? Eu vou tentar evitar com qualquer, trabalhar com use case ou qualquer coisa desse tipo.

**[00:48]** Então a minha ideia aqui é conseguir passar os dados do meu repositório para o meu produto e daí fazer a minha inserção. Então pra isso, o que eu preciso fazer? Eu preciso pensar o que vai entrar para o meu repositório. O que vai entrar no meu repositório, no final das contas, vai ser o meu produto. No final das contas é isso que vai acabar entrando para o meu repositório na hora que eu fizer a minha edição. Então vou fazer o seguinte, vou colocar assim, const result="await productRepository.add", e aqui eu vou passar o meu produto, que vai ser product aqui pra mim.

**[01:44]** Legal? E obviamente eu vou ter que criar um product aqui pra mim, const product é igual a new product aqui, que é o nosso camarada aqui pra gente trabalhar, onde a gente tem o nosso props, né? Então vou colocar const product props, é o que que tem? O id eu vou passar como o mesmo, o productId, vou passar esses dados, e eu vou colocar o productProps aqui pra mim. O createdJet, updatedJet não tá no props, né? Vamos ver o que ele tá reclamando.

**[02:30]** O idString, o purchasedPrice, ah, ele tá falando que o id é incompatível, é mesmo? Vou ter que passar um new id, sendo que o id é 1. Beleza, aqui pra mim, a gente vai ter um problema porque a gente não tem ainda o nosso productRepository, mas depois que a gente adicionar esse nosso produto, a gente quer buscar no banco de dados pra ver se esse produto realmente existe, tá? Como que eu consigo fazer isso no final das contas? Eu vou fazer o seguinte, eu não preciso nem ter o resultado, né, esse cara vai retornar void pra mim, mas o que eu vou fazer é, eu vou fazer o seguinte, eu vou buscar um camarada aqui chamado productDB, é igual a awaitProductModel, find1, e aqui eu vou passar where, esse cara sim, tá?

**[03:49]** Então eu tô buscando no banco de dados pra ver se realmente esse cara existe no banco. Se ele existe no banco, o que que eu vou esperar? Eu vou esperar que, vou dar um expect que o product, props.id, .id seja igual ao productId, o productName seja igual ao productName, o description igual ao description, o price igual ao price e o stock igual ao stock. É isso que eu vou esperar aqui caso esse meu produto for criado. O que eu preciso fazer agora aqui é criar realmente o meu repositório pra garantir que isso realmente seja válido agora. Como que eu vou fazer?

**[04:34]** Eu vou aqui no meu product repository, vamos lá nossos amigos, então vou lá, um export, default, class product repository, implement, o nosso product gateway, ele tem que implementar minha gateway aqui. E eu já vou pedir aqui nesse nosso caso pra ele implementar as interfaces, que são os dois métodos que eu preciso, né? Eu preciso do meu product, que no final das contas é o produto que eu vou receber aqui e eu preciso, posso passar o id, então é esse cara aqui que a gente vai trabalhar.

**[05:21]** Eu vou chamar esse cara aqui galera, de apenas product, pra não ficar gerando confusão, e agora aqui eu vou implementar esse cara. Como que eu vou implementar? Primeira coisa, eu vou falar que esse método aqui é assíncrono, eu vou dar um await aqui pra mim, e eu vou falar que um product model.create, e agora aqui eu vou simplesmente mexer com os dados. Opa. Seguinte forma, id product, product id, o name, o description, o purchase price, stock, o created at, e o updated at, que eu vou passar dessa forma.

**[06:12]** Tô feliz, tô contente aqui pra mim, né? Posso até deixar, eu vou deixar inclusive esses caras como um new date aqui, focado na primeira vez, só no meu create, né? Deixa eu colocar assim. Legal? E agora, feito isso galera, deixa eu colocar aqui um product. Então feito isso meu povo, eu já tenho esse meu repositório implementado aqui pra mim. Então eu vou importar o meu repositório, e em tese, se eu rodar o teste, deveria funcionar. Se não funcionar, a gente tenta ver o que pode estar acontecendo. Passou! Então fizemos o nosso primeiro método do nosso repositório funcionar, que é o create a product.

**[07:02]** Depois a gente tem que ver o find a product aqui pra gente. Vamos fazer isso no nosso próximo vídeo. Abração!

---

← [Criando teste do ProductRepository](../m04-iniciando-projeto-exemplo/f323-m04-a06-criando-teste-do-productrepository.md) · [Implementando find a product](../m04-iniciando-projeto-exemplo/f323-m04-a08-implementando-find-a-product.md) →
