---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 12
titulo: "Testando usecase para listagem de Customer"
duracao: "07:39"
status: transcrita
conteudo_id: 7978
video_id: "f6d7560c-cfb5-4e01-b0d7-169b30d07b19"
temas: []
---

# Testando usecase para listagem de Customer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Desenvolvendo UseCase para alterar Customer](../m03-iniciando-com-use-cases/f322-m03-a11-desenvolvendo-usecase-para-alterar-customer.md) · [Implementando listagem de Customer](../m03-iniciando-com-use-cases/f322-m03-a13-implementando-listagem-de-customer.md) →

## Transcrição revisada pela plataforma

Bom pessoal, chegou a hora de fazermos o nosso último Use Case para customer, certo? E esse aqui é o nosso list, então, vamos botar a mão na massa. Eu vou criar uma pasta para list, vou criar o nosso DTO, vou colocar list.customer.dto.ts e dar um export interface, esse nosso interface é InputListCustomerDto, esse está em branco e eu vou deixar ele em branco por enquanto. Por que eu vou deixá-lo em branco? Porque eventualmente, a gente pode fazer uma alteração onde passa dados de paginação, busca, coisas desse tipo, filtrar. Então, vale a pena a gente sempre ter um DTO, mesmo que ele esteja em branco. Minha visão também!

 

Agora, o que acontece, eu vou precisar do nosso output, não vou retornar apenas um objeto, vamos retornar vários, certo? Então, eu vou precisar desse tipo de coisa, interface OutputListCustomerDto e aqui, provavelmente, vou ter que retornar um tipo customers, onde eu vou querer retornar um customer com o formato de uma lista. Logo, nesse caso, eu vou criar esse tipo de customer para mim. Portanto, farei o seguinte, olha só: type Customer = eu vou falar que tem o id, tem o name, o address, street number, zip code e esse aqui para a gente. Agora, esse aqui eu não quero, não é o domínio, não tem nada a ver com domínio aqui. Esse aqui é o meu DTO, para eu conseguir trabalhar com a minha listagem e agora vamos fazer o nosso teste de unidade para nos ajudar. Então, vou colocar o seguinte: list.customer.unit.spec.ts, legal. E aqui, irei fazer o seguinte: eu vou criar dois customers e vamos ver se temos o resultado. Vou colocar const customer1 = CustomerFactory.createWithAddress, ok? Sendo que eu vou ter o nome, onde o nome, vou chamar, por exemplo, de John Doe e o Address aqui, vou dar um new Address, onde eu tenho street e estou feliz e contente aqui com meu customer1. E agora, eu vou criar o meu customer2, que vai ser a minha Jane. Eu vou colocar aqui street 2, number 2 4,5,6 e o city é 2, só para a gente ter duas pessoas diferentes aqui, legal?

 

E agora, o que eu vou fazer? Eu vou criar meu mock, então, vou colocar aqui const MockRepository. Eu vou dar um return e aqui eu vou dar um create: jest.function, que não vai fazer nada no final das contas. Depois, eu vou ter um find que não vai ter nada, um update e agora eu vou ter que ter o find all, então, vou colocar aqui findAll onde ele vai ter isso, mas, esse aqui eu vou ter que retornar e o retorno que eu vou ter que dar é uma lista. E essa lista aqui, nesse findAll que é importante, eu vou ter que retornar dois customers, então, eu vou dar aqui um .mockReturnValue onde vai ser uma Promise.resolve, uma lista de customer1 e customer2. Então, quando chamarmos um repositório, o repositório tem que retornar essa lista para gente. E aqui vamos fazer algo muito louco, vamos lá, vou colocar aqui describe e esse nosso describe é unit test for listing customer use case, sendo que aqui for listing customer use case. E agora, o que eu vou fazer? Vou criar o meu primeiro, it should list a customer, certo? Onde ele vai trabalhar aqui neste formato.

 

E agora, eu vou ter que criar um mock repository, vou ter que criar o use case e ter que pegar o result e o meu result não vai ser igual aqui, isso aqui o meu co-pilot errou, por quê? Porque ele, no final das contas, vou querer validar outras coisas, eu vou querer validar, por exemplo, algo do tipo, eu vou até chamar esse aqui de output, para não ficar como result, output, eu vou chamar de output. Eu vou poder validar um monte de coisa aqui para nós. Eu vou, por exemplo, validar output.customers.lenght.toBe(2, eu vou querer validar, se o customer zero é igual ao customer1.id. Eu vou querer verificar se o nome é o mesmo, vou verificar se a street é a mesma e depois eu vou querer fazer a mesma coisa com o customer2. Vamos lá, customer2 id, name e o address, aqui eu acho que já consigo viver com isso. Então, é basicamente isso que eu quero para a gente, garantir que estamos listando corretamente. Eu quero garantir que essa minha lista tenha dois caras e que a gente os tenha aqui. No próximo vídeo, vamos implementar esse caso de uso. Abraços!

## Transcrição

**[00:00]** Bom pessoal, o seguinte chegou agora de a gente fazer o nosso último use case pra Customer, certo? E esse camarada é o nosso List, então vamos botar a mão na massa, eu vou criar uma pasta aqui pra List, vou criar o nosso DTO, tá? Então vou colocar list.customer.dto.ts, vou dar aqui um export interface e esse nosso interface é o input list customer dto, e esse cara aqui ó, ele está em branco e eu vou deixar ele em branco por enquanto, tá? Por que que eu vou deixar ele em branco? Porque eventualmente a gente pode fazer uma alteração onde passar dados de paginação, busca, coisas desse tipo, filtrar, então vale a pena a gente sempre ter um DTO nele mesmo que ele seja em branco, tá?

**[01:03]** Minha visão também. Agora, o que acontece? Eu vou precisar no nosso output, eu não vou retornar apenas um objeto, a gente vai retornar vários, né? Então eu vou precisar de algo desse tipo de coisa, interface, output, list.customer.dto e aqui provavelmente eu vou ter que retornar um tipo customers, onde eu vou querer retornar um customer, né? Com um formato de uma lista. Então nesse caso eu vou criar esse tipo de customer aqui pra mim. Então eu vou fazer o seguinte, olha só, type customer é igual, eu vou falar que tem o id, tem o name, tem o address, street number, zip code e esse cara aqui pra gente, legal?

**[02:00]** Então agora esse cara aqui, eu não quero, não é o domínio, não tem nada a ver com domínio aqui, então esse aqui é o meu DTO pra eu conseguir trabalhar com a minha listagem. E agora a gente vai fazer o nosso teste de unidades para nos ajudar, então vou colocar a seguinte, list.customer.unit.spec.ts legal? E aqui eu vou fazer o seguinte, eu vou criar dois customers e vamos ver se a gente tem o resultado desse cara. Então vou colocar, const customer1 é igual a customer.factory.createWiFiAddress, tá? Sendo que eu vou ter o nome do cara, onde o nome do cara eu vou se chamar, por exemplo, de John, Joe Doe, e o address aqui eu vou dar um new address aqui pra esse cara, onde eu tenho street e tô beleza, feliz e contente aqui com o meu customer1, legal? E agora eu vou criar o meu customer2, que vai ser a minha gene, tá? E eu vou colocar aqui, street2, number2, 456 e o city é 2, só pra gente ter duas pessoas diferentes aqui pra gente, legal? E agora o que eu vou fazer, eu vou criar meu mock, então

**[03:44]** vou colocar aqui, const, mockRepository, aqui pra gente, e agora o que eu vou fazer, eu vou dar um return, e aqui eu vou dar um create, dois pontos gest, ponto function aqui, que não vai fazer nada no final das contas, depois eu vou ter um find, que não vai ter nada, um update, e agora eu vou ter que ter o findAll, né? Então eu vou colocar aqui, findAll, onde ele vai ter esse cara, mas esse cara aqui eu vou ter que retornar, e o retorno que eu vou ter que dar é uma lista, tá? E essa lista aqui nesse findAll que é importante, eu vou ter que retornar dois customers, então eu vou dar aqui, um ponto mockReturnValue, onde vai ser uma promise, ponto resolve, uma lista de customer1 e customer2, show? Então quando a gente chamar o repositório, o repositório tem que retornar essa lista pra gente, legal? E agora aqui, a gente vai fazer uma parada muito louca, mas vamos lá, eu vou colocar aqui, Describe, tá? E esse nosso Describe aqui é, UnityTestForListCustomerUseCase, legal? Sendo que aqui, forListing, customer use case. E agora, o que eu vou

**[05:34]** fazer, eu vou criar o meu primeiro cara aqui, it should list a customer, legal? Onde ele vai trabalhar, aqui nesse formato. E agora galera, eu vou ter que criar um mockRepository, vou ter que criar o use case, vou ter que pegar o result, e o meu result aqui, ele não vai ser igual aqui, isso aqui o meu copilot errou, por quê? Porque ele, no final das contas, eu vou querer validar outras coisas, tá? Eu vou querer validar, por exemplo, algo do tipo, eu vou até chamar esse cara aqui de Output, para não ficar como result, Output, tá? E eu vou chamar esse cara aqui de Output, então, Output. Eu vou poder validar um monte de coisa aqui para a gente, tá?

**[06:38]** Eu vou, por exemplo, validar Output.Customers, Customers.Length, por exemplo, ToBe2, eu vou querer validar se o Customer0 é igual ao Customer1.id, eu vou querer verificar se o nome do cara é o mesmo, eu vou verificar se a street do cara é a mesma, tá? Depois eu vou querer fazer a mesma coisa com o Customer2, tá? Vamos lá, Customer2.id, name e o address, só que eu acho que eu já consigo viver com isso, beleza? Então, é basicamente isso que eu quero para a gente garantir que a gente está listando corretamente. Eu quero garantir que essa minha lista tenha dois caras e que a gente tenha esses caras aqui. No próximo vídeo a gente vai implementar esse caso de uso.

**[07:38]** Braços!

---

← [Desenvolvendo UseCase para alterar Customer](../m03-iniciando-com-use-cases/f322-m03-a11-desenvolvendo-usecase-para-alterar-customer.md) · [Implementando listagem de Customer](../m03-iniciando-com-use-cases/f322-m03-a13-implementando-listagem-de-customer.md) →
