---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 11
titulo: "Finalizando FindProductUseCase"
duracao: "03:02"
status: transcrita
conteudo_id: 8623
video_id: "bdfca891-2908-4b79-a2d5-db12b0d7a65d"
temas: []
---

# Finalizando FindProductUseCase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Testando UseCase FindProduct](../m05-store-catalog/f323-m05-a10-testando-usecase-findproduct.md) · [Finalizando repositório](../m05-store-catalog/f323-m05-a12-finalizando-repositorio.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já tem esse nosso use case criado, não, teste do nosso use case. Então, o que a gente vai fazer agora é criar o nosso findProduct.useCase.ts e é esse cara aqui que vai ser o responsável por nos ajudar. Então, vamos lá. Export default class findProduct.useCase. E aqui eu vou precisar, olha só galera, será que o Copilot me ajudou perfeito agora aqui? Vamos ver. O productRepository aqui, eu vou chamar ele aqui de productGateway, tá?

**[00:51]** E agora que ele recebeu no construtor, eu tenho o execute, tá? Esse execute é async e ele tem um input, findProduct.input.gto que vamos importar, findProduct.output.gto que vamos importar e agora o que eu vou fazer, eu vou falar que o meu product é igual a thisProductRepository.find onde eu vou passar o meu input, o meu ID e agora a gente tem que retornar. E aqui não é value, é id.id por conta que esse id aí é o nosso value object aqui pra gente. Então, id, name, description, salesPrice, tá feito aqui o meu caso de uso, tá?

**[01:41]** Eu fiquei assustado com o Copilot aqui no meu VSCode ter me ajudado dessa forma, né? Só tivemos que fazer alguns ajustes. Agora eu vou importar esse cara aqui e ele não achou. Vamos lá, findProductUseCase. Vamos ver se vai funcionar, será que a gente acerta de primeira? NPM test, vou dar um enter aqui e vamos ver o que vai acontecer. Vamos lá, passou meu povo! Então temos o nosso use case bonitão aqui funcionando. Como a gente acabou fazendo isso muito rápido, mais rápido do que eu imaginei, eu acho que a gente já pode fazer o seguinte, se a gente for aqui no nosso repositório, você vai ver que eu já tenho o meu findAll, esse cara aqui eu tenho o findAll, mas eu tenho que fazer um teste com find apenas um produto, tá?

**[02:41]** Vamos pelo menos implementar esse teste aqui? Então a gente faz isso no próximo vídeo, a gente implementa e depois já faz o que? Implementa o repositório mesmo para garantir que está tudo funcionando, fechou? Grande abraço e vamos nessa!

---

← [Testando UseCase FindProduct](../m05-store-catalog/f323-m05-a10-testando-usecase-findproduct.md) · [Finalizando repositório](../m05-store-catalog/f323-m05-a12-finalizando-repositorio.md) →
