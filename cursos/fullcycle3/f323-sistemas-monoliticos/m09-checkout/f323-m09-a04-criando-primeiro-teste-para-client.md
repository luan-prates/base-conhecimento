---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 4
titulo: "Criando primeiro teste para client"
duracao: "12:34"
status: transcrita
conteudo_id: 9105
video_id: "4145a502-45c1-4713-82d3-1887dd8412bb"
temas: []
---

# Criando primeiro teste para client

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Preparando UseCase](../m09-checkout/f323-m09-a03-preparando-usecase.md) · [Testando validação dos produtos](../m09-checkout/f323-m09-a05-testando-validacao-dos-produtos.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai começar a testar essa parada para garantir que cada etapa disso aqui funcione, legal? Então o que que eu vou fazer? Eu vou criar um arquivo aqui chamado de place, opa, eu vou chamar esse cara de placeorder.usecase.spec.ts. É isso aí. E nesse cara aqui, simplesmente o que que a gente vai fazer? Nós vamos iniciar esse camarada da seguinte forma, eu vou dar um describe, e nesse describe eu vou colocar placeorderusecaseunittest, e esse cara aqui.

**[00:56]** Como esse cara aqui vai ser muito grande, basicamente porque a gente vai ter bastante ações e provavelmente a gente vai extrair alguns métodos também, o que que simplesmente a gente pode fazer? A gente pode criar um describe dentro do outro para facilitar aí a nossa vida, tá? Então eu vou colocar aqui um describe, aqui eu vou chamar executeMethod, legal? Porque daí fica mais organizadinho na hora que a gente for ver os resultados. E agora, o que que acontece? A gente vai precisar fazer a nossa primeira coisa aqui, que é buscar o cliente caso encontre da cliente not found, tá?

**[01:46]** Então o que que eu vou fazer? Eu vou criar um mock aqui para a gente conseguir trabalhar dessa forma. Então a primeira coisa que a gente vai fazer aqui, eu vou colocar it should throw an error when client not found, aqui para a gente é assíncrono, tá? E agora o que que eu vou fazer? A gente vai criar aqui um mock cara, então eu vou colocar aqui const mock client façade, que a gente vai ter que ter esse cara, legal?

**[02:31]** E esse cara aqui, eu vou colocar assim, find, dois pontos, jest.fn.mockResolvedValue e ele vai retornar NULL. Então quando esse cara fazer isso, a gente consegue ter esse camarada. Agora, somente para facilitar um pouco a minha vida, o que que eu vou fazer? Eu vou fazer o seguinte, eu vou criar um objeto do PlaceOrderUseCase, então eu vou colocar const PlaceOrderUseCase é igual a new PlaceOrderUseCase.

**[03:19]** Aí o que que acontece? Você deve estar pensando aqui, new PlaceOrderUseCase, const PlaceOrderUseCase, deixa eu colocar com minúscula, é igual a new PlaceOrderUseCase, tá? Agora o grande ponto é que em muitos momentos aqui, a gente vai começar a passar parâmetros, para que ele não dê erro na hora que eu for passar esses parâmetros, eu vou colocar um arroba tsexpectedError e eu vou colocar assim, noParamsInConstructor, legal? Ou seja, para ele ignorar quando der esse erro.

**[04:07]** E outra coisa que eu vou fazer aqui também, eu quero forçar a minha façade como setter aqui. Então o que que eu vou fazer? Eu vou também colocar assim, tsexpectedError, eu vou colocar assim, forceSetClientFaçade, e uma vez que eu faço isso, eu vou poder fazer o seguinte, olha só as gambes, PlaceOrderUseCase, e aqui eu vou colocar assim, ClientFaçade é igual a MockClientFaçade, legal?

**[04:52]** É basicamente isso que a gente acaba colocando, PlaceOrderUseCase, abre-se camarada, ClientFaçade é igual a MockClientFaçade. Isso aqui galera, já vai ajudar a gente pra caramba, obviamente a gente está trabalhando com o TypeScript aqui para nos ajudar aqui com esse underline. Uma outra coisa aqui importante para a gente conseguir trabalhar, é que ele está falando que o ClientFaçade, ele não existe ou qualquer coisa desse tipo, a gente vai criar um MockClientFaçade para ajudar a gente no meio dessa história, então vamos ficar tranquilos em relação a isso.

**[05:47]** E agora, o que que vai acontecer? Aqui, vamos nessa, eu vou fazer o seguinte, eu vou criar um input chamado const input, é igual ao PlaceOrderInputDto, que vai ter aqui um ClientId, que vai ser zero, e o nosso product, que vai ser esse cara aqui também, e esse tipo aqui, no final das contas, a gente vai importar também, para ele não dar erro. Show de bola? E agora, eu vou dar um await, expect, expect não, await, expect, eu acho que a gente vai ter que dar um execute, input, reject, eu acho que a gente pode fazer isso aqui então, toTrollNewError, ClientNotFound, aqui para a gente, dessa forma aqui, e a gente já tem aqui o nosso primeiro teste.

**[07:02]** Então significa que quando a gente dá um execute, nesse camarada, ele vai ter que dar um ClientNotFound aqui, a única coisa que eu vou precisar, de uma forma ou de outra, vai ser o nosso MockClientFaçade, que a gente já resolveu aqui, onde ele tem aquele find, porque que a gente está usando? Porque a gente vai ter que buscar o cliente, então a gente vai ter que ter esse find, para a gente conseguir trabalhar, beleza? Então esse aí é um dos pontos assim, que mais a gente, como se diz, a gente tem que conseguir trabalhar. Maravilha galera, outra coisa importantíssima que a gente tem que conseguir se ligar, vai ser o seguinte, toda vez que nós formos trabalhar com testes, e esses testes eles caírem numa complexidade que nem está tendo a gente executar alguma coisa, ter outros métodos auxiliares para nos ajudarem, sempre vale a pena você conseguir cair nessa, como que eu posso dizer, nessa escadinha, porque daí isso me permite conseguir criar vários degraus na hora que eu estou trabalhando aqui com os nossos testes.

**[08:34]** Então isso aí galera, é super importante para a gente conseguir colocar. Outra coisa, obviamente, se você está trabalhando com TypeScript, eu coloquei force set clientFaçade, esse clientFaçade está aqui. Como que eu consigo testar agora essa parada? Eu vou dar um run aqui para a gente, e ele falhou esse teste, por quê? Porque ele estava esperando o client not found, e ele não conseguiu receber o bendito do client not found. Então é por isso que na hora que a gente chegar aqui, a gente vai ter que fazer essa parada funcionar, e como que eu consigo fazer?

**[09:20]** Vamos aqui, a gente vai buscar o cliente, então vamos lá, olha só, eu vou chegar e colocar assim, const client é igual a await dis.underline clientFaçade find input clientId, e esse input aqui é assim, id, dois pontos, input, clientId, basicamente essa pegada aqui. Obviamente ele está dando erro aqui no nosso clientFaçade, a gente já vai ajustar esse cara aqui. E aí a gente vai fazer o seguinte, if not client, throw client not found.

**[10:06]** Então esse é o nosso primeiro ponto aqui que a gente tem que conseguir acontecer. E agora aqui, o que que simplesmente, eu vou fazer o seguinte, olha só, eu vou colocar e nós vamos precisar ter o nosso clientFaçade ali em cima no nosso construtor. Então vou colocar private clientFaçade, dois pontos, clientAdmFaçade interface, lembrando sempre a interface galera, porque daí a gente pode substituir por qualquer cara. Lembrando que essa minha classe, ela não tem ideia quem ela está chamando, para ela é só uma interface, essa interface pode ser uma API, pode ser outro módulo, pode ser qualquer outra coisa, legal?

**[11:00]** E aqui no nosso construtor, simplesmente eu posso colocar dessa forma aqui, vamos ver se ele resolve a nossa vida, clientFaçade é igual a this clientFaçade aqui pra gente, legal? Então vamos rodar agora aqui novamente os nossos testes, para ver se essa parada passa. E passou, ele deu o nosso erro. E olha só que interessante, se você olhar, ele deu PlaceOrderUseCaseUnitTest, aí ele deu um espaço, ExecuteMethod, e daí sim ele deu o negócio, então um describe dentro do outro, faz a gente ter esse espacinho aqui que a gente conseguiu trabalhar, maravilha?

**[11:49]** Então o primeiro teste está funcionando, a gente está conseguindo realmente conseguir botar esse camarada para rodar. Isso aí é um dos pontos mais importantes para a gente conseguir trabalhar, tá? NoParentsInConstructor, é isso aqui, porque para ele ignorar o nosso, o testError, ele faz com que a gente ignore os erros de TypeScript, ou seja, eu sei que eu estou errando, mas isso aqui facilita pra caramba na hora que a gente for trabalhar com testes, beleza? Até o nosso próximo vídeo.

---

← [Preparando UseCase](../m09-checkout/f323-m09-a03-preparando-usecase.md) · [Testando validação dos produtos](../m09-checkout/f323-m09-a05-testando-validacao-dos-produtos.md) →
