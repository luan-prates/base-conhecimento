---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 6
titulo: "Retornando erro em teste de unidade"
duracao: "05:48"
status: transcrita
conteudo_id: 7972
video_id: "3c4db3b1-39af-402a-9c08-fcc9e39b2601"
temas: []
---

# Retornando erro em teste de unidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Criando primeiro teste de Unidade](../m03-iniciando-com-use-cases/f322-m03-a05-criando-primeiro-teste-de-unidade.md) · [Preparando teste de criação de Customer](../m03-iniciando-com-use-cases/f322-m03-a07-preparando-teste-de-criacao-de-customer.md) →

## Transcrição revisada pela plataforma

E agora, somente para gente complementar esse nosso caso de uso com testes, o que eu também quero fazer, é o seguinte: eventualmente, quando eu fizer uma busca em um Use Case, para fazer a busca e etc, pode ser que eu não ache nenhum resultado. E na hora em que eu não acho esse resultado, o que acontece? Eu quero retornar uma exception falando que ele não foi encontrado, mas eu sei que se a gente for olhar a nossa exception aqui no nosso repositório, eu tenho um customer not found aqui. Então, o que eu quero que aconteça, no final das contas? Quero simular esse customer not found acontecendo nos meus testes de unidade, para que nós possamos verificar se o caso de uso está retornando realmente esse tipo de exception para nós. Portanto, nesse caso, o que eu vou fazer? Em tese, não tenho que mexer em nada no nosso Use Case. Por outro lado, nós temos que, realmente, conseguir verificar se isso funciona. Então, eu vou adicionar It should not find a customer e esse not find a customer, no final das contas, vai fazer o seguinte: ele vai trabalhar com esse nosso repositório. 

 

Eu vou fazer tudo isso, vou copiar essa parte para a gente e está tudo bem com isso. Então, estou copiando, mas o que eu quero é testar e fingir que esse 123 não existe. É basicamente isso que eu quero fazer. Portanto, para fazer com que esse meu repositório não ache esse 123, ele não simule esse 123, eu vou fazer o seguinte: vou chegar no meu customerRepository e vou falar assim: customerRepository.find.mockimplementation e nesse mock implementation eu vou retornar exatamente um throw Error not found. Logo, o que vai acontecer no final das contas, quando esse repositório passar pelo Use Case e o Use Case executar o find? Temos que dar um throw nesse error, para que nós possamos conseguir simular esse tipo de resultado. Fazendo isso, agora, o que eu vou esperar no final das contas? Vou dar um expect e esse meu expect eu vou fazer da seguinte forma: Vou dar um return FindCustomerUseCase.execute input, e esse resultado aqui, eu vou dar um rejects.tothrow customer not found. É basicamente isso que eu tenho que fazer. Eu só estou tentando entender porque ele não está dando um execute aqui para mim. Posso até usar essa variável aqui, Use Case, claro. Eu vou fazer o seguinte: UseCase.execute recebendo input e aqui temos que dar um customer not found. É basicamente isso que temos que esperar dele. Portanto, se a gente conseguir receber esse resultado, é isso que precisamos. Logo, o mock vai me ajudar muito com isso, vamos dar um run aqui, vamos lá, e passou. Então, só para garantir que os nossos testes de unidades estão passando, eu vou dar um run aqui e vou dar um npm test também, para garantir que tudo está passando, que não quebramos nada aqui na nossa aplicação. Maravilha! Os nossos testes agora estão funcionando e a gente consegue trabalhar dessa forma. 

 

Percebam como trabalhar com teste de unidade é muito importante. Você realmente consegue isolar, se você já estava bem acostumado com testes, tem gente que ainda acha que trabalhar apenas com testes de integração já resolve tudo, mas sempre vai valer a pena fazer testes de unidade, principalmente pela velocidade. Teste de unidade é muito barato para trabalharmos. Então, vamos continuar com a nossa saga.

## Transcrição

**[00:00]** Bom meu povo, e agora é o seguinte, somente para a gente complementar esse nosso caso de uso com testes, o que eu quero fazer também é o seguinte, eventualmente, quando eu fizer uma busca em um use case, pode ser que eu não ache nenhum resultado, e na hora que eu não acho esse resultado, o que acontece? Eu quero retornar uma exception falando que o camarada não foi encontrado, mas eu sei que se a gente for olhar a nossa exception aqui no nosso repositório, eu tenho um customer not found aqui, então o que eu quero que aconteça no final das contas?

**[00:58]** Eu quero simular esse customer not found acontecendo, meus testes de unidade, para que nós possamos verificar se o caso de uso está retornando realmente esse tipo de exception para a gente. Então nesse nosso caso, o que eu vou fazer? Em tese, eu não tenho que mexer nada no nosso use case, por outro lado, nós temos que realmente conseguir verificar se essa pegada funciona. Então o que eu vou fazer? Eu vou adicionar, it should not find a customer, e esse not found a customer aqui no final das contas, o que ele faz?

**[01:49]** Ele vai fazer o seguinte aqui para a gente, ele vai trabalhar com esse nosso repositório, então o que eu vou fazer? Eu vou fazer tudo isso aqui para a gente, opa, estou muito louco, vamos lá, eu vou copiar essa parte aqui para a gente, e está tudo bem com isso, então estou copiando, mas o que eu quero? Eu quero testar esse cara e fingir que esse 123 não existe, é basicamente isso que eu quero fazer. Então, para eu fazer com que esse meu repositório não ache esse 123, ele não simule esse 123, eu vou fazer o seguinte, eu vou chegar aqui no meu customer repository, eu vou falar assim ó, customer repository.find, e eu vou colocar assim ó, .mocimplementation, e nesse mocimplementation, o que eu vou fazer, adivinha só galera, tá?

**[02:52]** Nesse mocimplementation, eu vou retornar exatamente isso, um throwErrorNotFound, então o que vai acontecer no final das contas? Quando esse repositório passar pelo useCase, e useCase executar o find, a gente tem que dar um throw nesse error, para que nós possamos conseguir simular esse tipo de resultado, legal? Então fazendo isso agora, o que eu vou esperar no final das contas? Eu vou dar um expect, e esse meu expect aqui no final das contas, eu vou fazer o seguinte, eu vou fazer esse expect da seguinte forma, eu vou dar um return, find customer useCase.executeInput, e esse resultado aqui ó, eu vou dar um rejectToThrowCustomerNotFound, então eu vou dar aqui um rejectToThrow, e aqui eu vou dar um CustomerNotFound, tá?

**[03:58]** É basicamente isso que eu tenho que fazer, eu só estou tentando entender por que ele não está dando um execute aqui para mim. Ah, eu posso até usar essa variável aqui useCase né, claro, eu vou fazer o seguinte ó, useCase.execute recebendo input, e aqui a gente tem que dar um CustomerNotFound, é basicamente isso que a gente tem que esperar desse cara, tá? Então se a gente conseguir receber esse resultado, é isso que a gente precisa, então o mock aqui vai me ajudar pra caramba com isso. Então vamos dar um run aqui, vamos lá, e passou galera, então só para garantir que os nossos testes de unidades estão passando, eu vou dar um run aqui, maravilha, eu vou dar um npm test também para garantir que tudo está passando, que a gente não quebrou nada aqui na nossa aplicação.

**[05:04]** Maravilha, então os nossos testes agora estão funcionando e a gente consegue trabalhar dessa forma. Galera, perceba como trabalhar com teste de unidade é muito importante, você realmente consegue isolar, se você já estava bem acostumado com testes, tem gente que ainda acha que trabalhar apenas com teste de integração já resolve tudo, mas sempre vai valer a pena fazer teste de unidade, principalmente pela velocidade, teste de unidade é muito barato pra gente trabalhar. Então bora aí continuar com a nossa saga.

---

← [Criando primeiro teste de Unidade](../m03-iniciando-com-use-cases/f322-m03-a05-criando-primeiro-teste-de-unidade.md) · [Preparando teste de criação de Customer](../m03-iniciando-com-use-cases/f322-m03-a07-preparando-teste-de-criacao-de-customer.md) →
