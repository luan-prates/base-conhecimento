---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 8
titulo: "Criando testes para ProductRepository"
duracao: "03:44"
status: transcrita
conteudo_id: 8620
video_id: "62208433-15fa-4ade-a917-ad5fa25c1c37"
temas: []
---

# Criando testes para ProductRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Criando Model de Product](../m05-store-catalog/f323-m05-a07-criando-model-de-product.md) · [Implementando FindAll no ProductRepository](../m05-store-catalog/f323-m05-a09-implementando-findall-no-productrepository.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior nós criamos esse nosso model aqui, e eu não sei porque toda vez que eu vou trabalhar com string o UP aparece aqui. Então vamos lá galera, seguinte, agora primeira coisa que a gente vai fazer, a gente vai começar com testes. Então eu vou fazer o seguinte, eu vou dar um product.repository.spec.ts, vamos pensar em como que vai ser esse cara que a gente vai trabalhar. Primeira coisa que eu vou fazer aqui galera, e a gente não tem que perder muito tempo, é colocar assim, describe, product repository test, e aqui a gente vai trabalhar com aqueles caras.

**[00:53]** O grande ponto é que tem algumas coisas que a gente vai fazer meio que copy paste, e eu já tenho aqui, você vai entender porque eu vou fazer copy paste, porque esses caras são muito comuns e você já está cansado de vê-los, que é referente aos cicolais. Então vou importar esse cara aqui, e esse cara aqui eu também vou importar. Eu não quero que a gente gaste muito tempo criando testes, desenvolvendo isso do zero, fazendo o que a gente já está acostumado a fazer. Então agora, o que eu quero fazer? Eu quero buscar todos os meus produtos, e para eu buscar os meus produtos, eu vou fazer o seguinte, eu vou fazer o seguinte, it should find all products, e agora eu preciso criar um produto, primeira coisa que eu vou fazer, e eu vou criar usando os cicolais mesmo.

**[01:53]** Então eu vou colocar await, product model create, e deu um, product1, description, sales price, temos mais alguma coisa não, então terminamos por aqui, vou criar um segundo produto aqui, await product model create, produto2, description2, sales price, fechamos isso aqui também. E agora a gente vai ter que fazer a nossa busca, como é que vai funcionar a nossa busca? Eu vou instanciar um repositório, vou executar o find all, vou guardar essa variável de produtos aqui, e depois a gente vai fazer o inspect para ver se está tudo certinho.

**[02:40]** Então vamos lá, const product repository é igual a new product repository, que nós não temos, eu não quero importar esse cara aqui, porque esse é do productadm, vou até tirar esse cara daqui, não vamos nos enganar, porque é outro product repository, tá lembrado? E aqui eu vou dar um const product, product repository, find all, e agora a gente vai fazer o inspect, então inspect product select, id to build, sales price, maravilha, é isso que eu estava querendo, então eu estou garantindo que ele tem dois produtos, e eu estou garantindo o valor de cada um dos produtos de acordo com a minha chave.

**[03:33]** Próximo vídeo galera, o que a gente vai fazer? A gente vai implementar esse cara aqui para garantir que vai estar tudo funcionando, maravilha? Até o próximo vídeo.

---

← [Criando Model de Product](../m05-store-catalog/f323-m05-a07-criando-model-de-product.md) · [Implementando FindAll no ProductRepository](../m05-store-catalog/f323-m05-a09-implementando-findall-no-productrepository.md) →
