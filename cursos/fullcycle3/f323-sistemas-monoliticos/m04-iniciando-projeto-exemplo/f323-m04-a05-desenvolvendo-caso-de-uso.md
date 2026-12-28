---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 5
titulo: "Desenvolvendo caso de uso"
duracao: "08:47"
status: transcrita
conteudo_id: 8500
video_id: "09d53a7c-9cf3-475d-abee-10c1397f01cd"
temas: []
---

# Desenvolvendo caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Criando teste para nosso usecase](../m04-iniciando-projeto-exemplo/f323-m04-a04-criando-teste-para-nosso-usecase.md) · [Criando teste do ProductRepository](../m04-iniciando-projeto-exemplo/f323-m04-a06-criando-teste-do-productrepository.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior a gente deu uma ajustada aqui nos nossos testes, né? Então o que eu quero fazer agora aqui? Eu quero criar esse nosso cara, pelo menos para fazer esse cara parar de dar esses erros bizarrões aqui pra gente, tá? Então o que eu vou fazer? Eu vou criar aqui o meu export, default, class, addProduct, useCase, tá? E agora eu falei que esse nosso cara aqui, ele ia ter um método chamado execute, e esse execute aqui, ele ia ter o quê?

**[00:47]** Um input, que é um addProduct, input DTO, e ele vai ter que retornar o quê pra mim? Uma promise, tá? Aqui pra mim, e essa promise aqui eu vou fazer ele retornar o meu produto inteiro, então na realidade o meu DTO, ele precisa de um pouquinho mais de coisa, vamos pensar aqui, pera aí. Olha como é que uma coisa vai puxando a outra, né, galera? Então eu vou colocar aqui, olha só, export, interface, addProduct, output DTO, e ele vai ter que retornar pra mim agora o id, o name, o description, o purchasePrice, o stock, createdAt, e o updatedAt, aqui pra mim.

**[01:38]** Então aqui eu vou retornar um addProduct, output DTO, aqui pra mim, legal? Então olha só como é que a coisa já tá tomando o cara, aqui pra mim, legal? Então o que vai acontecer, pessoal? Deixa eu ver se ele tá importando esse cara, tá, tudo bem, ele dá um execute, tá, legal. Então o que vai acontecer aqui, pessoal? A gente, primeira coisa, a gente vai receber os dados do input e jogar esse input dentro do nosso produto, né, então vou dar aqui um const product, tá, é igual a new product, e aqui a gente vai ter o nosso props, né, então nesse nosso props aqui eu vou ter que mapear o que a gente tá recebendo do DTO pro nosso const product, pro nosso props, né, então vou colocar const props é igual ao que, no final das contas, o id que a gente pode tá recebendo, então vou dar um new id aqui pra gente, caso a gente esteja recebendo um id inicial, a gente pode passar ele, mas até então aqui tudo bem, então eu tô dando um new id, outra coisa, um name, que é igual ao input name, um description, um description, purchase price e o estoque aqui pra mim, legal?

**[03:16]** Se eu for receber um id, o meu DTO precisa de um id, e eu vou deixar ele aqui então como um opcional, tá, dessa forma, então agora aqui funcionou, e agora que eu tenho esse meu props colocado, eu deixo esse cara aqui, e trabalho dessa forma, show de bola, e agora galera, chegou a hora que a gente precisa fazer o que? Adicionar esse cara, legal? Essa adição desse cara pode ser aonde? Um banco, API, pode ser num arquivo txt, eu não quero saber, o que eu quero fazer é adicionar esse cara, porque eu tenho uma gateway, legal?

**[04:05]** Então o que eu posso fazer aqui? Aqui no meu construtor, eu vou falar que eu vou usar um repositório mesmo, eu vou falar que eu vou ter um private product repository, e esse cara aqui, ele vai estender do que? Do meu product gateway, que é aquela minha interface, e agora aqui eu vou criar meu construtor, constructor, onde ele vai receber o meu repositório, e ele vai falar nesse cara aqui pra mim, deixa eu tirar esse private aqui, legal? Então pelo fato de eu ter esse cara aqui nesse meu repositório colocado, o que simplesmente eu posso fazer? Eu posso fazer assim, diz product repository.ed, e eu passo o meu product aqui pra mim, legal?

**[05:02]** Uma vez que eu passo esse meu product, eu vou retornar os dados aqui, baseado no meu DTO, então eu vou colocar assim, return id, product.id, vamos ver, pera um pouquinho, aí a gente tem que retornar, product.name, meu copilot aqui não tá me ajudando, vamos lá, o description, product.description, o purchase and price, purchase and price, stock, created at, e updated at aqui pra mim, e esse cara aqui é id, né? Porque ele tem o tipo do id e o get id lá no meu value object, né?

**[05:52]** E agora então eu tenho aqui o meu caso de uso, legal? Tendo o meu caso de uso, as coisas aqui tem que começar a melhorar então pra mim, agora eu vou importar esse cara, tem o meu input, e agora com esse meu input eu quero fazer algumas validações aqui pra mim, quais validações eu quero? Primeira coisa que eu quero validar é se realmente esse meu método ed do repositório tá sendo executado, como que eu consigo validar? Eu consigo simplesmente colocar o seguinte, eu consigo fazer assim ó, expect, tá, prod repositor.ed, to have been called, então eu quero garantir que esse cara foi chamado, agora o que que eu quero também?

**[06:40]** Eu quero garantir que eu tenha um id, então eu vou dar um expect, tá, result.id, tá, e o por que que eu tô dando um result? Porque eu quero pegar aqui ó, const result, é igual a esse cara aqui, porque daí eu pego o digital output, né? Então eu vou colocar result.id, to be defined, tá? Então esse é o meu outro caso que eu quero colocar aqui pra mim, Wesley, por que que o meu id tá trabalhando dessa forma? Vamos devagar, vamos tentar entender o que que tá rolando. Outra coisa, expect result.name se input.name, result description, result purchase price, e esse cara ser desse cara aqui, legal?

**[07:37]** Wesley, por que que esse meu result não tá trabalhando da forma como eu tô trabalhando? Por que que ele não tá se ligando, né, no meu output aqui pra mim? Então esse é o ponto que a gente tem que pensar, porque a gente precisa colocar um await aqui. E agora sim, galera, agora nós temos esse nosso teste, então a gente tem um repositório mocado, tem os dados de input, eu chamo esse cara, e o result eu verifico se eu tenho esses dados aqui que eu tô colocando. Vamos rodar esse cara aqui, npm test, e vamos ver se esse cara vai funcionar. Passou o nosso teste, então significa que o nosso caso de uso de adicionar as coisas está funcionando bonitão aqui pra gente, legal?

**[08:29]** Então no próximo vídeo a gente continua nessa parada, porque não adianta apenas testar o nosso caso de uso mocado, a gente tem que testar também essa parada entrando no banco de dados. Maravilha? Um grande abraço pra você, tudo de bom, e até o nosso próximo vídeo.

---

← [Criando teste para nosso usecase](../m04-iniciando-projeto-exemplo/f323-m04-a04-criando-teste-para-nosso-usecase.md) · [Criando teste do ProductRepository](../m04-iniciando-projeto-exemplo/f323-m04-a06-criando-teste-do-productrepository.md) →
