---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 8
titulo: "Implementando find a product"
duracao: "04:58"
status: transcrita
conteudo_id: 8503
video_id: "6ffd9c4d-03a0-4d9e-88a2-dd5a9944338a"
temas: []
---

# Implementando find a product

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Implementando create product](../m04-iniciando-projeto-exemplo/f323-m04-a07-implementando-create-product.md) · [Criando interface da nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a09-criando-interface-da-nossa-facade.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente já tem o nosso primeiro método aqui, para a gente criar um novo produto, nós vamos fazer exatamente a mesma coisa para o nosso find a new product aqui para a gente. Então vamos implementar esse teste só para garantir que a gente está trabalhando igualzinho aqui. It should find a product, async, e agora o que eu vou querer? Isso aqui ficou fácil agora, né? Eu vou ter um product repository, já vou até sair copiando, product repository, agora o que eu vou fazer, galera? Eu não vou fazer o teste anterior depender, esse teste depender do anterior, eu vou criar na mão mesmo o meu produto, então eu vou fazer o seguinte, productmodel.create, e eu vou colocar nome, description, price, aqui para mim, e esse cara, então perceba que eu mesmo estou criando o cara aqui, tá?

**[01:24]** Para ficar melhor no final das contas, deixa assim mesmo, e agora o que eu quero fazer? Eu quero find, né? Então vou fazer o seguinte, const product await product repository find id1, então com isso eu vou esperar o que? Que o id seja 1, que o name seja 1, que o description seja 1, que o price seja 1, que o stock seja 1 aqui para mim, legal? E agora eu vou ter que fazer a implementação desse cara aqui, legal? Então o que eu vou implementar, simples assim, eu vou no meu repositório e vou fazer a minha implementação aqui do find, então eu vou tirar essa método não implementado, e agora eu vou fazer o seguinte, eu vou dar um const product é igual a await productmodel find 1, where id é igual a id, e agora eu vou verificar if not product, se eu não recebi nada no meu produto, eu vou retornar um erro que o meu product, vou colocar assim product with id, dessa forma aqui, opa, with id not found, legal?

**[02:51]** Vou deixar obviamente esse carinha assim, esse carinha assim, caso ele não consiga encontrar aqui para a gente, show de bola? Então esse é o nosso primeiro ponto. E depois, caso ele tenha achado, eu vou dar um new product, e agora simplesmente eu retorno esse cara para cá, legal? Sendo que esse new product eu tenho que trabalhar, mas deixa eu ver uma coisa, agora eu entendi porque ele estava chamando de product diferente esse cara aqui, ele tem que retornar um product, eu estou criando o meu product, onde eu recebo o meu props, onde está meu erro Jesus?

**[03:59]** O que está errado, espera um pouquinho, async aqui, e esse cara aqui, maravilha galera, então agora eu acho que deu para a gente testar, vamos ver se essa parada funciona aqui nos nossos testes, vou dar um npm test, vamos ver se vai passar o nosso find, passou, então agora a gente tem um use case, e a gente tem um repositório, a gente tem o gate implementado, o gate implementado que eu digo, esses dois repositórios, nós temos a nossa entidade, então a gente está quase lá, no final das contas para a gente brincar, então no próximo vídeo a gente vai falar, vamos dizer do objetivo de tudo que a gente fez até agora, para a gente poder falar na façada, então vamos nessa galera.

---

← [Implementando create product](../m04-iniciando-projeto-exemplo/f323-m04-a07-implementando-create-product.md) · [Criando interface da nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a09-criando-interface-da-nossa-facade.md) →
