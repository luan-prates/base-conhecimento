---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 2
titulo: "Implementando CheckStockUseCase"
duracao: "06:06"
status: transcrita
conteudo_id: 8614
video_id: "f084d406-cc97-4158-a02a-ef20db54bee4"
temas: []
---

# Implementando CheckStockUseCase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Criando teste para checar estoque](../m05-store-catalog/f323-m05-a01-criando-teste-para-checar-estoque.md) · [Testando facade para verificação de stock](../m05-store-catalog/f323-m05-a03-testando-facade-para-verificacao-de-stock.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente já tem o nosso teste, é importante para garantir que o nosso programa vai funcionar, legal? Então o que eu vou fazer? Eu vou criar o nosso check stock.usecase.ts e agora a gente vai começar a brincar com esse nosso cara. Então o que eu vou fazer? Eu vou dar um export default class check stock use case aqui para mim e esse cara aqui de cara ele vai ter que ter o nosso repositório, legal?

**[00:45]** Então eu vou colocar aqui private product repository e esse cara aqui ele vai chamar na realidade o nosso product gateway, que é a nossa implementação, product gateway aqui para a gente e vamos importar, ué por que não está chamando a nossa gateway? Chama product gateway, por que que o meu VS Code não está chamando o meu product gateway aqui? A gente já ajusta isso aqui, o construtor é product repository recebendo um product gateway e colocando esse cara aqui para a gente, legal? E agora export default class, eu estou meio cismado galera, que esse nosso product gateway não está sendo chamado, eu vou até tentar importar esse cara aqui logo somente para garantir.

**[01:39]** Import product gateway, import product gateway from gateway barra product gateway, é era erro de autocomplete mesmo aqui do nosso VS Code, show de bola, agora eu tenho aqui um async, vamos lá, async execute, então ele tem o checkstock input de show, tá? E um promise retornando um checkstock output de show, a gente vai fazer a chamada do repositório dando um find, retornar o product id e o stock aqui para a gente.

**[02:35]** Galera, olha só, o meu copilot resolveu bonitão aqui o problema, o meu maior problema aqui está sendo o autocomplete, então eu vou fazer o seguinte, import checkstock input de show, checkstock output de show, checkstock de show aqui para mim. E esse output aqui, product id, deixa eu ver como é que esse nosso output está, product id, retorno uma string, product id é uma string aqui galera, é .id .id, porque esse id aqui, ele é o nosso id bonitão, é o nosso id velho object que a gente tem por aqui.

**[03:29]** Então com isso aqui galera, em tese, nós já temos o nosso caso de uso, tá bem simples, bem tranquilo, a gente passa o produto, retorna o estoque ali para a gente. Vamos ver se o nosso teste funciona agora, então eu vou ter que importar esse cara aqui, checkstock use case, novamente os meus autocompletes aqui, eles não estão a melhor coisa do mundo, meu VSCode depois eu vou até reiniciar esse cara aqui, deixa eu ver se eu consigo dar até um refresh nesse cara aqui para ver se ele dá uma melhorada, mas vamos nessa. Então o que eu vou fazer, eu vou dar um import, checkstock use case, from checkstock use case aqui para mim, e aqui eu não preciso esse cara porque ele está como export default aqui para mim.

**[04:25]** Então aparentemente o meu teste teria que passar agora galera, então vamos ver o que vai acontecer. Então vamos lá, eu vou dar um npm test e vamos ver o que vai rolar agora aqui para a gente, para ver se a gente consegue passar, os nossos testes passaram, estou feliz e contente agora aqui, legal? Por outro lado meu povo, o que acontece aqui, a nossa factory, olha só o que está acontecendo, ela está botando um undefined aqui, para o nosso stock use case, e no final das contas a gente não vai trabalhar com um undefined aqui, então eu vou colocar um const, checkstock use case, é igual a new checkstock use case aqui para a gente, e esse cara vai passar para cá, maravilha?

**[05:27]** Então agora meu povo, eu estou feliz realmente, porque a minha factory ela está trabalhando da forma como eu estava esperando, e eu tenho a minha façade agora trabalhando também, então o que eu vou fazer? No meu próximo vídeo, aqui a gente está conseguindo criar o nosso produto, no nosso próximo vídeo, utilizando a façade, nós vamos fazer o que? Nós vamos adicionar, a gente vai verificar o estoque de um produto, juntando tudo que a gente fez até agora, para matar esse nosso modo, beleza? Então é isso aí, a gente fala no próximo vídeo.

---

← [Criando teste para checar estoque](../m05-store-catalog/f323-m05-a01-criando-teste-para-checar-estoque.md) · [Testando facade para verificação de stock](../m05-store-catalog/f323-m05-a03-testando-facade-para-verificacao-de-stock.md) →
