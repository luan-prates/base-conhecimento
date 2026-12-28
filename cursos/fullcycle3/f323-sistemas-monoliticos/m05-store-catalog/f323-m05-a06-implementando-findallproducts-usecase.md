---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 6
titulo: "Implementando FindAllProducts UseCase"
duracao: "03:26"
status: transcrita
conteudo_id: 8618
video_id: "d823a362-ecc8-49ef-9b57-9aa9c7f48c06"
temas: []
---

# Implementando FindAllProducts UseCase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Implementando teste do FindAllProducts Usecase](../m05-store-catalog/f323-m05-a05-implementando-teste-do-findallproducts-usecase.md) · [Criando Model de Product](../m05-store-catalog/f323-m05-a07-criando-model-de-product.md) →

## Transcrição

**[00:00]** Meu povo, no nosso vídeo anterior o que que a gente fez? Nós conseguimos gerar o nosso teste do use case. A gente espera esse comportamento. Então o que eu vou fazer? Eu vou criar o nosso use case agora. Então vou colocar find all products.usecase.test E aqui onde que a gente vai trabalhar? export default class find all products use case aqui pra mim. Inclusive isso aqui vai ter que ter implement use case interface, que é esse cara aqui.

**[00:51]** Maravilha! E uma vez que ele implementa use case interface, ele vai ter que ter o nosso método execute. Show de bola, galera! Agora eu vou ficar realmente muito feliz. Por quê? Porque o nosso use case, de forma geral, aqui a gente não precisa receber nada. Outra coisa que a gente precisa fazer agora é ter um repositório. Então o que eu vou fazer aqui pra mim? No meu próprio construtor, eu posso fazer assim. Talvez fique até fácil de a gente trabalhar. constructor private product repository E aqui eu vou colocar product gateway aqui pra mim.

**[01:39]** Legal? E daí acaba ficando tudo muito fácil pra eu conseguir trabalhar. Porque eu já tenho o meu repositório que já vai ser injetado automaticamente aqui pra gente. E agora que a gente tem esse cara, a gente vai ter que implementar esse cara. Primeiro ponto, vou colocar const products é igual a await dis.product repository find all Como que eu tenho certeza que ele tem find all? Porque o meu product gateway tem o meu find all. E aqui eu vou precisar de um async pra ele conseguir funcionar. Recebeu? Eu vou ter que retornar agora no formato daquele Ditio.

**[02:25]** Então product.mapproduct Então product.id e aqui é .id O name, o description, o sales price aqui pra mim. Legal? Então estou feliz e contente, consegui fazer um map, consegui retornar esse cara aqui. Então em tese, estamos funcionando. Então vamos aqui no nosso teste. Vou importar o nosso use case. E agora em tese, se a gente rodar os nossos testes tem que funcionar. Vou dar um npm test. E vamos ver, aproveitar e ver se está tudo rodando. Maravilha galera!

**[03:11]** Então conseguimos terminar e fizemos o nosso use case bonitão. Legal? Nosso próximo passo, nós vamos ter que implementar o repositório também desse cara pra garantir que ele vai persistir os dados. Outra coisa, a gente tem um outro método, um outro use case que é apenas o find. Então vamos nessa que a gente tem bastante trabalho.

---

← [Implementando teste do FindAllProducts Usecase](../m05-store-catalog/f323-m05-a05-implementando-teste-do-findallproducts-usecase.md) · [Criando Model de Product](../m05-store-catalog/f323-m05-a07-criando-model-de-product.md) →
