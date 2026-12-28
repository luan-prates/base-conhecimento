---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Camada de API"
aula: 4
titulo: "Criando primeiro endpoint"
duracao: "08:06"
status: transcrita
conteudo_id: 8052
video_id: "19abb82e-2b9e-4b40-b89c-2fc58acfbecf"
temas: []
---

# Criando primeiro endpoint

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Camada de API](f322-m04-camada-de-api.md)

← [Criando primeiro teste E2E](../m04-camada-de-api/f322-m04-a03-criando-primeiro-teste-e2e.md) · [Fazendo nosso teste retornar 500](../m04-camada-de-api/f322-m04-a05-fazendo-nosso-teste-retornar-500.md) →

## Transcrição revisada pela plataforma

No vídeo anterior fizemos o nosso teste, a gente manda essa request e recebe essa response. Isso aqui para mim vai ser considerado o meu teste end to end. Como eu vou fazer com que isso, no final das contas passe? Porque se eu rodar isso aqui agora, vamos lá, falhou, eu não consegui, ele recebeu um 404. E óbvio que recebeu, porque não trabalhamos ainda com essa rota. Portanto, irei criar dentro dessa api’s uma pasta chamada routes, e nessa pasta eu vou criar o meu customer, esse meu customer aqui, eu vou até colocar routes.ts, ele vai receber essa requisição, vai chamar o nosso Use Case e vamos conseguir trabalhar. Então vamos ver como é que nós vamos trabalhar aqui. 

 

Primeira coisa, eu vou dar um export const customerRoute e vou falar que esse é um express.Router. E por que estou dizendo isso? Porque para mim, nesse momento é super importante. Eu vou dar um import express, vou precisar também ter um Request, um response do express, from express e fazendo isso vai permitir com que eu crie diversos tipos de rota. Uma rota que eu vou trabalhar vai ser o meu customerRoute.post, esse meu customerRout.post vai fazer exatamente o que o co-pilot está me ajudando aqui. Basicamente, vamos receber um barra, ou seja, /customer, quando ele acessar, vamos ter uma request e uma response, mas uma coisa que vamos precisar ter nesse momento, adivinha o que é? O nosso customer, que vai ser o nosso Use Case. Então eu vou dar um const usecase = new CreateCustomerUseCase, mas esse aqui, para mim não vai dar certo, por quê? Por que eu ainda não tenho o repositório, eu preciso de um repositório de customer para conseguir trabalhar e isso é um ponto importante. Logo, eu vou criar o meu repositório, create CustomerRepository, sendo que esse repositório vai ser o nosso customer repository, onde temos a implementação para conseguirmos trabalhar. E agora eu vou fazer um teste e vou fazer o seguinte: vou dar um try e vou pedir para ele testar a execução, mas, para isso eu tenho que pegar os dados que estou recebendo, mapeá-los com o DTO e jogar para o meu execute. Então, eu vou dar um const customer.Dto e esse aqui vai ser o name, vai ser, no final das contas o meu req.body.name. É basicamente esse aqui que eu vou colocar. Agora, eu tenho o address que vai ser o nosso street req.body.address.street, o number, o city, o number a mesma coisa e o zip code a mesma coisa. Portanto, o que eu tenho no final do dia? Eu tenho o meu DTO arrumado do jeito que eu estava querendo e agora que tenho esse meu DTO, eu vou poder chamar aquele meu Use Case. Assim, eu vou colocar o seguinte: const output = await usecase.execute(customerDto. E agora que eu tenho o resultado do meu DTO, eu vou dar um res.send e eu vou dar simplesmente o meu output. 

 

Agora tem um outro ponto. Isso aqui, porque eu estou no try, e se eu não conseguir criar? E se eu mandar algum dado errado? Então, eu posso trabalhar com o catch, onde eu vou ter o meu error e esse error vai ter que dar alguma resposta para mim. Logo, eu vou retornar o status 500 para eu conseguir trabalhar dessa forma. E aqui ele está bravo comigo, porque eu não coloquei um async. No final das contas, olha só que interessante, eu chamo o meu output, caso de algum erro, eu retorno para mim. Agora que eu tenho ele dessa forma, vamos ver o que acontece com o nosso teste. Então vamos lá, eu vou dar um run e ele tem que passar. E não passou, Wesley, por que não passou? Porque eu tenho que registrar ele no meu express, se não, não vai funcionar mesmo. Portanto, eu vou chegar aqui no meu express e aqui embaixo eu vou colocar, app.use/customer e eu vou falar que ele vai receber o customer Route, que é esse aqui que acabamos colocando. Então, toda vez que eu acessar /customer, ele vai pegar essa rota de barra e vai conseguir trabalhar. Vamos rodar novamente os nossos testes, vamos rezar agora para funcionar, para garantir que está tudo funcionando. Passamos o nosso primeiro teste. Estou feliz, estou contente, está funcionando o nosso primeiro teste end to end e o mais legal de tudo, perceba, a gente tem os teste de unidade, temos os teste de integração ali no meio e a gente tem o teste end to end. Então, conseguimos ter uma bela certeza aqui, nesse nosso caso, que a nossa aplicação de forma geral está indo bem. A gente se fala no nosso próximo vídeo.

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior a gente fez o nosso teste, né? A gente manda essa request e recebe essa response, legal? Então isso aqui pra mim vai ser considerado o meu teste end-to-end, beleza? Então como que eu vou fazer com que isso, no final das contas, passe, né? Porque se eu rodar isso aqui agora, vamos lá, falhou, né? Eu não consegui, ele recebeu aqui pra mim um 404, tá? E óbvio que ele recebeu porque a gente não utilizou, a gente não trabalhou ainda com essa rota. Então o que eu vou fazer aqui no final das contas, galera? Eu vou criar aqui pra mim, dentro dessa APIs, eu vou criar uma pasta chamada de Routes, tá?

**[00:51]** Routes. Aqui pra mim. E nessa pasta aqui eu vou criar o meu customer, tá? E esse meu customer aqui, tá? Eu vou até colocar Routes.ts, o que que ele faz no final das contas, esse meu customer? Ele vai ser o cara que vai receber essa requisição, vai chamar o nosso use case e a gente vai conseguir trabalhar, legal? Então vamos ver como é que nós vamos trabalhar com esse cara aqui. Primeira coisa, eu vou dar um export const customer route e eu vou falar que esse cara aqui pra mim é um express.router.

**[01:37]** E o porquê que eu tô dizendo isso? Porque pra mim, nesse momento, é super importante. Eu vou dar aqui um import express, tá? Eu vou precisar também ter um request, um response do express, from express. E eu fazendo isso, opa, digitei errado, né? Express. E eu fazendo isso aqui, vai me permitir com que eu crie diversos tipos de rota. Uma rota, tá? Que eu vou trabalhar aqui, vai ser o meu customer route.post. Esse meu customer route.post, ele vai fazer exatamente o que o copilot, ele tá me ajudando aqui, tá?

**[02:24]** Basicamente, a gente vai receber um barra, né? Ou seja, quando o cara escrever barra customer, tá? Quando ele acessar esse cara, a gente vai ter uma request e a gente vai ter uma response. Mas uma coisa que a gente vai precisar nesse momento ter, adivinha o que que é? O nosso customer, legal? Que vai ser o nosso use case, tá? Então o que que eu vou fazer? Eu vou dar um const use case é igual a new createCustomerUseCase. Mas esse cara aqui pra mim vai dar ruim, por quê? Porque eu não tenho ainda, inclusive, tá? A createCustomerUseCase, eu não tenho aqui ainda o repositório.

**[03:11]** Eu preciso de um repositório de customer pra eu conseguir trabalhar, legal? Isso aí é um ponto importante. Então aqui, eu vou criar meu repositório, createCustomerRepository aqui pra mim, legal? Sendo que esse repositório vai ser esse cara aqui, ó, que é o nosso customer repository onde a gente tem a implementação pra gente conseguir trabalhar. E agora, o que que eu vou fazer? Eu vou fazer um teste. Eu vou fazer o seguinte, eu vou dar um try e vou pedir pra ele testar a execução desse cara. Mas pra isso, eu tenho que pegar os dados que eu tô recebendo, mapeá-los com o DTO e jogar pro meu execute, legal?

**[04:05]** Então o que que eu vou fazer? Então, const CustomerDTO, e esse cara aqui vai ser, ó, o name vai ser no final das contas o quê? O meu request.body.name, legal? É basicamente esse cara aqui, ó, que eu vou colocar, né? Agora, o que que eu vou fazer? Eu tenho o address, que vai ser o nosso street.request.body.address.street, o number, o city também, o number mesma coisa e o zip code mesma coisa, tá?

**[04:50]** Então agora, aqui comigo, o que que eu tenho no final do dia, tá? Opa. O que que eu tenho aqui? Eu tenho meu DTO arrumado, do jeito que eu tava querendo. E agora que eu tenho esse meu DTO, eu vou poder chamar aquele meu use case. Então eu vou colocar o seguinte, olha só, const output, vai ser o quê? await use case execute CustomerDTO, legal? E agora que eu tenho o resultado do meu DTO, o que que eu vou fazer? Eu vou dar um res.send, tá?

**[05:35]** Aqui pra mim, e eu vou dar simplesmente o meu output, legal? Agora tem outro ponto, isso aqui porque eu tô no try, e se eu não conseguir criar esse camarada? E se eu mandar algum dado errado? Então eu posso trabalhar com o catch, tá? Onde eu vou ter o meu error, aqui pra mim, tá? E esse meu error, ele vai ter que dar alguma resposta pra mim. Então eu vou retornar um status 500, tá? Aqui, pra eu conseguir trabalhar dessa forma. E aqui ele tá bravo comigo porque eu não coloquei um async aqui, tá? Então no final das contas, olha só que interessante.

**[06:21]** Eu chamo o meu output caso dê algum erro, eu retorno esse cara aqui pra mim, legal? Agora que eu tenho esse camarada dessa forma, vamos ver o que que acontece com o nosso teste, né? Então vamos lá, eu vou dar um run aqui pra gente, e ele tem que passar. E não passou. Ah Wesley, por que que não passou? Porque eu tenho que registrar esse cara aqui pra mim no meu express, tá? Porque senão não vai funcionar mesmo. Então eu vou chegar aqui no meu express, tá? E aqui embaixo eu vou colocar assim ó, app.use, tá? E eu vou colocar assim ó, barra customer, tá? E eu vou falar que esse cara aqui ele vai receber o customer route, que é esse cara aqui que a gente acabou colocando.

**[07:15]** Então toda vez que eu acessar barra customer, ele vai pegar essa rota de barra e ele vai conseguir trabalhar pra gente. Vamos rodar novamente os nossos testes, vamos rezar agora pra funcionar, pra garantir que tá tudo funcionando. Show de bola galera, passamos o nosso primeiro teste, tô feliz, tô contente, então tá funcionando o nosso primeiro teste end-to-end. E o mais legal de tudo galera, perceba, a gente tem os testes de unidade, a gente tem os testes de integração ali no meio e a gente tem o teste end-to-end. Então a gente consegue ter uma bela de uma certeza aqui nesse nosso caso, que a nossa aplicação de forma geral ela tá indo bem bacana, né?

**[08:01]** Então vamos que vamos galera e a gente se fala no nosso próximo vídeo.

---

← [Criando primeiro teste E2E](../m04-camada-de-api/f322-m04-a03-criando-primeiro-teste-e2e.md) · [Fazendo nosso teste retornar 500](../m04-camada-de-api/f322-m04-a05-fazendo-nosso-teste-retornar-500.md) →
