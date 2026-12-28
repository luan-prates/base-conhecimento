---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 8
titulo: "Criando UseCase para criar customer"
duracao: "07:35"
status: transcrita
conteudo_id: 7974
video_id: "282da3e4-c256-44a0-b728-ff93d27557b3"
temas: []
---

# Criando UseCase para criar customer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Preparando teste de criação de Customer](../m03-iniciando-com-use-cases/f322-m03-a07-preparando-teste-de-criacao-de-customer.md) · [Implementando testes de criar customer quando temos dados inválidos](../m03-iniciando-com-use-cases/f322-m03-a09-implementando-testes-de-criar-customer-quando.md) →

## Transcrição revisada pela plataforma

Agora, nós vamos precisar criar esse Use Case. Eu vou criar um novo arquivo que vai ser um create.customer.usecase.ts, eu poderia até colocar um ponto use case como eu criei no find.usecase.ts. Agora que eu tenho esse aqui, vou fazer o seguinte: vou dar um export default class CreateCustomerUsecase e agora vamos ter um private CustomerRepository = do tipo CustomerRepositoryInterface. Lembrando que vamos trabalhar com interface, porque nós podemos trabalhar com qualquer repositório, e agora eu vou dar um constructor, onde ele recebe um repositório para a gente. Agora, eu vou dar um async execute para trabalhar exatamente com os DTO’s que eu quero. Então, vou importar esse meu DTO para a gente trabalhar. No final das contas, o que vamos querer fazer? A gente vai ter que fazer a criação desse aqui. Portanto, como aqui no meu DTO eu vou receber essa informação, eu tenho que pegar essa informação e converter para minha entidade. 

 

Eu vou colocar const customerid = uuid, para ele importar lá em cima e aqui eu vou colocar uuid. E agora, vou fazer o seguinte: const customer = new customer, então, tenho que criar minha entidade toda bonitinha aqui ou eu poderia até utilizar uma factory, olha só CustomerFactory, onde eu posso passar o CustomerID, onde eu tenho CustomerID, e aqui eu tenho um input.name e um input, e aqui eu poderia importar o nosso CustomerFactory, eu acredito. Vamos ver como é que está esse CustomerFactory. Vamos lá, porque o CustomerFactory, é porque meu autopilot está miss guiding me, né? Vamos lá no domínio, domain, customer factory, olha só. Ele é um método estático e eu posso criar com address, olha só que interessante. E aqui ele já gera o uuid para mim. Assim, no final das contas, acho que fica até mais fácil, ao invés de eu usar o uuid, eu vou fazer o seguinte: const customer = Customerfactory.createWithAddressInput.name. Depois, ele vai pedir o meu endereço e o meu endereço aqui, eu posso simplesmente colocar new address e nesse meu new address, eu posso passar assim para ele, só pra ficar um pouco melhor, o que eu tenho que passar no Address, que é: input.addressstreet, id number, etc.

 

Então, aqui eu já tenho o meu customer comigo. E agora que eu tenho o meu customer, eu quero falar, eventualmente, ele já vai estar ativo. Portanto, simplesmente o que eu vou fazer é o seguinte: eu vou dar um await this.customerRepository.createcustomer, e agora o que eu vou fazer? Eu vou retornar para mim, posso fazer isso aqui. Agora, o que temos de ponto, vai ser o seguinte: eu vou dar um return e nesse meu return, eu vou ter aqui um id, que é o customer.id, o name que é o customer.name, o address nesse formato, sendo que o address eu deixei com A maiúsculo, certo? Portanto, olha só que legal, eu cheguei aqui, usei minha factory para criar meu cliente e ele já gera o uuid para mim. Agora que eu dou um customerRepositorycreate e aqui eu retorno ele no padrão, exatamente no padrão do DTO que eu estava precisando. Isso aqui é um ponto importante que estamos trabalhando, e agora, vamos no nosso teste e vamos ver se vai passar. O que eu vou fazer? Primeiramente, precisamos importar. customerUseCase, customercreate. Vamos ver como é que a gente criou o nome, create.customer.UseCase. Vamos lá. CreateCustomerUseCase e eu vou passar o meu repositório para cá. Maravilha! Está aqui o nosso teste. Vamos rodar e ver se vai funcionar. Vamos lá, vou rodar. E passou! Olha só que maravilha, passou de primeira, certo? Agora eu estou tranquilo. Eu sei que toda vez que eu criar um cliente, ele vai criar o cliente no banco de dados ou em qualquer lugar e vai retornar para nós aqui, inclusive o que tem uuid. Então, estamos felizes e contentes. No próximo vídeo, vamos terminar esse processo de criar um cliente. Nós vamos ver quando dá erro, quando não conseguimos criar. Vamos nessa galera!

## Transcrição

**[00:00]** Vamos lá então meu povo, seguinte, agora a gente vai precisar criar esse use case aqui pra gente. Então vamos lá, eu vou criar um novo arquivo, que vai ser um create.customer, eu poderia até colocar um .usecase, como que eu criei no find, .usecase.ts, show de bola galerinha, maravilha. Agora que eu tenho esse cara aqui, eu vou fazer o seguinte pra mim, eu vou dar um export, deixa eu fechar aqui pra ficar melhor, export default class, create customer use case, e agora esse cara aqui a gente vai ter um private customer repository, que é igual do tipo customer repository interface, lembrando né, a gente vai trabalhar com interface aqui, não, porque daí a gente pode trabalhar com qualquer repositório, show.

**[01:08]** E agora eu vou dar um constructor, onde ele recebe um repositório aqui pra gente, e agora eu vou dar um async, execute, pra trabalhar exatamente com os DTOs que eu quero. Então eu vou importar esse cara, e eu vou importar esse meu DTO aqui pra gente trabalhar. Maravilha galera, então agora, no final das contas, o que que a gente vai querer fazer? A gente vai ter que fazer a criação aqui desse cara, então como aqui no meu DTO eu vou receber essa informação, eu tenho que pegar essa informação e converter esse cara pra minha entidade, tá?

**[01:57]** Então vamos nessa galera, então eu vou colocar assim, const customerId é igual a UUID, pra importar lá em cima, e aqui eu vou colocar assim melhor, UUID. E agora eu vou fazer o seguinte ó, customer, const, customer é igual a new customer, tá? Então eu tenho que criar minha entidade, toda bonitinha aqui ó, ou eu poderia até utilizar uma Factory, olha só, CustomerFactory, onde eu posso passar o customerId, e aqui eu tenho um inputName e um input cara aqui ó, e aqui eu poderia importar o nosso CustomerFactory, eu acredito né?

**[02:58]** Vamos ver como é que tá esse CustomerFactory aqui, nossa, vamos lá, por que que esse camarada aqui, CustomerFactory, é que o meu Autopilot galera, ele tá misguiding me, né? Vamos lá no domínio, Domain, CustomerFactory, CustomerFactory, ahhh, olha só galera, ele é um método estático, e eu posso criar com o address, olha só que interessante, e aqui ele já gera o UUID pra mim, então no final das contas eu acho que fica até mais fácil, ao invés de eu usar o UUID, eu fazer o seguinte, olha só, const, customer, igual a CustomerFactory, ponto, e aqui eu tenho createWithAddress, e aqui eu posso passar o nome do camarada, que é o input, ponto name, legal, depois ele vai pedir pra mim o meu endereço, e o meu endereço aqui, eu posso simplesmente colocar new address, e nesse meu new address aqui, eu posso passar pra ele, só pra ficar um pouco melhor, o que que eu tenho que passar no address, que é input.address.treat, number, id, etc, legal?

**[04:42]** Então aqui eu já tenho o meu customer aqui comigo, e agora que eu tenho o meu customer aqui também, eu quero falar eventualmente, ele já vai estar ativo, ele já vai estar todo bonitinho aqui pra mim, então agora simplesmente o que eu vou fazer, vai ser o seguinte, eu vou dar um await, this customer repository, createCustomer, e agora, o que que eu vou fazer, eu vou retornar esse camarada agora aqui pra mim, eu posso fazer isso aqui, agora o que a gente tem de ponto aqui, vai ser o seguinte, olha só, eu vou dar um return, e nesse meu return, eu vou ter aqui, id, que é o customer.id, o name, que é o customer.name, o address, nesse formato, aqui pra mim, sendo que o bendito desse address né galera, eu deixei com a maiúscula né, nem vou falar nada pra vocês, show de bola, então olha só que legal galera, eu cheguei aqui, usei a minha factory pra criar meu cliente, ele já gera o UUID bonitinho pra mim, agora aqui eu dou um customer repository, create, e aqui eu retorno esse cara no padrão, exatamente no padrão do DTO que eu tava precisando, então isso aqui que é o ponto importante que a gente tá trabalhando, fechadíssimo galera, e agora a gente vai no nosso teste, e vai ver se essa parada vai passar né, então

**[06:22]** o que que eu vou fazer, primeiramente a gente precisa importar esse cara, customer use case, vamos ver, customer create, vamos ver como é que a gente criou o nome do cara, create customer use case né, então vamos lá, create customer use case, e eu vou passar o meu repositório aqui pra esse cara, maravilha? Então tá aqui o nosso teste galera, tá aqui o nosso teste, vamos rodar e ver se vai funcionar, vamos lá, vou rodar, e passou, olha só que maravilha galera, passou de primeira, então agora eu tô tranquilo, eu sei que toda vez que eu criar um cliente, ele vai criar o cliente num banco de dados ou em qualquer lugar, e vai retornar pra gente aqui inclusive o camarada com o UUID, legal?

**[07:22]** Então galera, estamos felizes e contentes, próximo vídeo a gente vai terminar esse processo de criar um cliente e a gente vai ver quando dá erro né, quando a gente não consegue criar, então vamos nessa galera!

---

← [Preparando teste de criação de Customer](../m03-iniciando-com-use-cases/f322-m03-a07-preparando-teste-de-criacao-de-customer.md) · [Implementando testes de criar customer quando temos dados inválidos](../m03-iniciando-com-use-cases/f322-m03-a09-implementando-testes-de-criar-customer-quando.md) →
