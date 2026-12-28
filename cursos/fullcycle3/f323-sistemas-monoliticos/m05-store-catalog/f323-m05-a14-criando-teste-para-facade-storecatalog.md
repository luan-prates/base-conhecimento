---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 14
titulo: "Criando teste para Facade StoreCatalog"
duracao: "06:59"
status: transcrita
conteudo_id: 8626
video_id: "7a5a751e-8e5f-4492-b47f-d4d9a6ad4358"
temas: []
---

# Criando teste para Facade StoreCatalog

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Criando Interface da StoreCatalogFacade](../m05-store-catalog/f323-m05-a13-criando-interface-da-storecatalogfacade.md) · [Finalizando StoreCagalogFacade](../m05-store-catalog/f323-m05-a15-finalizando-storecagalogfacade.md) →

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora né, a gente tem a nossa façade bonitinha aqui, então vamos aqui criar o nosso teste, então vou fazer o seguinte, store catalog.façade.spec.ts e agora aqui a gente vai fazer uma parada muito louca galera, o que é essa parada? Eu vou copiar isso aqui, e eu só estou copiando isso aqui porque faz todo sentido, que no final das contas é o nosso SQLite, para a gente não ficar repetindo essa parada o tempo inteiro, então vamos lá, somente para a gente saber que a gente tem que copiar esse cara aqui, se não a gente fica digitando e gastando muito tempo, porque a gente vai falar com o banco de dados, então não tem problema.

**[00:59]** Agora com a façade, o que eu vou fazer aqui no final das contas? Eu vou criar um teste chamado it should find a product, e esse should find a product a gente vai ter que fazer o seguinte, primeiro para achar um produto a gente tem que criar, para criar o que a gente vai fazer, vamos criar ele aqui, mas esses caras aqui, tá zoado né, o nosso copilot está querendo ajudar, eu sei, mas não foi dessa vez, então vou criar um produto id1 product1 description1 e ele vai criar esse cara no nosso banco de dados.

**[01:45]** Agora, o que eu quero fazer? Eu quero criar essa nossa façade, e essa nossa façade ela vai ser, no final das contas, ela pode ser inclusive uma espécie de uma factory aqui, para nos ajudar no meio de toda essa história, e isso aí que eu acho o mais legal. Então vamos fazer o seguinte, vamos aproveitar já esse momento e vamos já criar essa factory para nos ajudar, então olha só, vou criar uma pasta aqui chamada de factory, e eu vou chamar esse cara aqui de façade.factory.ts, e essa minha factory, o que ela vai ter que ter? Ela vai ter que ter um sport, default, class, store, catalog, façade, factory, aqui pra gente.

**[02:43]** E esse cara aqui, a gente vai trabalhar com um método estático chamado create, legal, e esse método create aqui no final das contas, o que ele vai fazer? Ele vai retornar pra gente um store catalog interface, um store catalog, um store catalog aqui pra gente, store catalog façade, que é o cara que a gente vai criar e a gente não criou ainda aqui. Como é que vai funcionar pra gente trabalhar com esse cara? A gente vai precisar de um repositório, a gente vai precisar do nosso use case, dos nossos dois use cases, pra gente conseguir gerar esses caras aqui pra gente. Então o que eu vou fazer vai ser o seguinte, const product repository é igual a new product repository, isso aqui tá ok.

**[03:38]** Agora a gente vai precisar do nosso use case, que é const find use case é igual a new find store catalog use case, que é esse cara aqui, ah não, é find store catalog, é isso mesmo no final das contas né. Como que é o nome do nosso use case? Find product use case, onde aqui eu recebo o product repository e eu tenho o outro, que é o find all use case, que é igual a new find all product use case, que é esse camarada aqui pra gente.

**[04:36]** Ele não tá querendo me ajudar no autocomplete, não tem problema, onde eu tenho o meu product use case. Agora que eu tenho esses caras, o que que eu vou retornar? Eu vou dar um const facade é igual a new store catalog facade, que eu vou ter que criar esse objeto, e esse cara aqui eu vou ter um find use case, que vai ser o meu find use case. E aqui ele vai ter que ter o find all use case, que é o meu find all use case, e aqui eu vou dar um return facade aqui pra gente.

**[05:22]** Novamente galera, só uma coisa pra vocês saberem, esse cara aqui, que ele vai retornar no final das contas, não existe ainda, porque que ele não existe? Porque a gente não criou essa façade, inclusive é essa façade que a gente vai testar, mas eu já deixei a factory dela pronta aqui pra gente, então vamos voltar lá no teste pra facilitar a nossa vida, e se tiver alguma coisa errada, daí a gente volta lá no nosso repositório, nosso repositório não, no nosso facade, então eu vou colocar const facade é igual a store catalog facade factory.create, é basicamente isso que a gente tá querendo fazer. Show de bola?

**[06:08]** E agora galera, como é que vai ser o nosso result? O nosso result vai ser assim, const result vai ser igual a await facade find, onde o id é igual a 1, e depois a gente tem o expect, result, vou colocar aqui .id to be 1, o name, o description e o sales price, legal? Então com isso aqui galera, a gente já consegue ter o nosso primeiro teste, obviamente que vai dar pau, porque a nossa façade nem existe, então olha só o que vai acontecer, esse cara aqui nem existe, então no nosso próximo vídeo a gente vai criar e esse nosso teste ele vai ter que passar, beleza?

**[06:58]** Então vamos que vamos!

---

← [Criando Interface da StoreCatalogFacade](../m05-store-catalog/f323-m05-a13-criando-interface-da-storecatalogfacade.md) · [Finalizando StoreCagalogFacade](../m05-store-catalog/f323-m05-a15-finalizando-storecagalogfacade.md) →
