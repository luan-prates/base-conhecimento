---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 13
titulo: "Implementando listagem de Customer"
duracao: "05:55"
status: transcrita
conteudo_id: 7979
video_id: "d699400d-674e-413f-bd67-076c8a070666"
temas: []
---

# Implementando listagem de Customer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Testando usecase para listagem de Customer](../m03-iniciando-com-use-cases/f322-m03-a12-testando-usecase-para-listagem-de-customer.md) · [Desafio de usecases](../m03-iniciando-com-use-cases/f322-m03-a14-desafio-de-usecases.md) →

## Transcrição revisada pela plataforma

Bom, agora chegou a hora da verdade. Vamos verificar se realmente estamos conseguindo listar com o nosso caso de uso. Então, o que eu vou fazer aqui? Eu vou dar um list.customer.usecase.ts e agora vamos fazer a listagem. Vamos lá, export default class ListCustomerUseCase, onde aqui eu tenho const CustomerRepository e aqui tenho um CustomerRepositoryInterface e aqui o meu construtor. Vamos chamar de CustomerRepository e não é const, é private customer, e agora temos o nosso async. E o nosso input, vou deixar ele receber um input, lembra que eu falei? Nesse nosso caso o input vai estar em branco, InputListCustomerDto, mas lembrando, ele poderia ter coisas, por exemplo: regras de listagem, de filtros, de busca e coisas desse tipo. Então, vou pegar um const customers = await this.customerRepository.findAll, mas agora, temos uma situação, eu tenho vários caras e tenho que converter nesse formato de DTO, agora que é listagem, não posso retornar minha entidade. Logo, farei o seguinte: vou criar uma classe com método estático, só para criarmos esse mapeamento, e depois, recomendo, inclusive, que você faça alguma coisa assim, mais genérico, para você poder utilizar em todo lugar. 

 

Portanto, olha só a ideia, posso criar uma classe chamada de OutputMapper e aqui posso criar algo como static toOutput, onde ele recebe um customer e vai retornar um customer DTO para gente. Como vamos fazer no final das contas? Ele vai receber, no fim, uma lista de customers e vai retornar o nosso output de list customer. Como que eu vou fazer aqui? Vamos ter que fazer, no final das contas, um tipo de um map, então, vou dar um return e nesse map, vamos ver se o co-pilot me ajuda ou mais me atrapalha, vamos ver o que ele faz. Eu pego customers e estou mapeando que, para cada customer, eu vou retornar o customer id, o name, o Address, e o Address aqui é com A maiúsculo. E eu retorno esse aqui, assim fica mais fácil, porque eu vou retornar esse, e aqui em cima, olha que coisa linda, simplesmente dou um return OutputMapper.toOutputcustomers. Olha só que maravilha o nosso caso de uso, o nosso Use Case, ao fim, ficou com duas linhas. Por quê? Porque esse mapper me ajuda a mapear, e se conseguirmos trabalhar de uma forma mais abstrata, podemos criar um tipo de um generic para conseguir receber qualquer tipo e trabalhar, eu acho que fica legal. Dá para pensarmos em algo depois. 

 

Agora eu vou chegar e importar esse que não existia. Temos que ter um input, esse input eu vou passar um objeto zerado no meu execute, porque não tem nada realmente. E agora vamos rodar e ver se vai funcionar, vamos ver se ele lista aqui para a gente. Beleza, funcionou! Então, finalmente terminamos o nosso input, o nosso create, update, find, e list to, criando aqui no formato de teste de unidade. Mas sim, sempre vai ser bom e importante você testar de forma integrada também, obviamente, você já sabe como se faz. Eu acho que quando fizemos o Find, onde ele tem a versão de teste integrado, onde realmente ele passa pelo repositório para conseguir fazer a nossa aplicação funcionar. Nesse caso, estamos mockeando o repositório para testar somente o comportamento da nossa unidade. Mas o teste de integração também é importante. Um abraço para você e até o nosso próximo vídeo.

## Transcrição

**[00:00]** Bom galera, agora chegou a hora da verdade, a gente vai verificar se a gente realmente está conseguindo listar esses camaradas com o nosso caso de uso. Então, o que eu vou fazer aqui, eu vou chegar agora e eu vou dar um list.customer.usecase.test e agora a gente vai fazer a listagem desse cara. Vamos lá, export default class list Customer Use Case, onde aqui eu tenho Customer Repository, onde nesse cara aqui eu tenho um Customer Repository Interface, legal?

**[00:48]** E aqui eu tenho o meu construtor, que tem esse cara aqui. E aqui eu vou chamar de Customer Repository, e não é const né, é private, customer. Belezura galera, e agora a gente tem o nosso async, tá? E o nosso input aqui, eu vou deixar esse cara receber um input. Lembra que eu falei, input, nesse nosso caso, o nosso input vai estar em branco, tá? Input listCustomer de tio, mas lembrando, ele poderia ter coisas, por exemplo, para dizer se o, ter regras de listagem, de validação não, de filtros, de busca e coisas desse tipo, legal?

**[01:50]** E agora, o que a gente vai fazer? Eu vou pegar um const customers agora, é igual a await.await this Customer Repository find all. Mas agora galera, a gente tem uma situação, eu tenho vários caras, e eu tenho que converter o cara nesse formato de DTO agora né, que é a listagem, eu não posso retornar a minha entidade lá, tá? Então eu vou fazer o seguinte, eu vou criar uma classezinha, com método estático, só pra gente criar esse mapeamento. E depois eu recomendo inclusive, que você faça alguma coisa desse tipo, inclusive mais genérico, pra você poder utilizar em todo lugar, tá? Então olha só a ideia, eu posso criar uma classe, chamada de OutputMapper, tá?

**[02:42]** E aqui eu posso criar algo do tipo, ó, StaticToOutput, legal? Onde ele recebe um Customer, e vai retornar um CustomerDTO aqui pra gente. Como que a gente vai fazer no final das contas aqui, tá? Ele vai receber no final das contas uma lista de Customers, e vai retornar o nosso Output aqui pra gente, de listCustomer aqui. Como que eu vou fazer aqui no final das contas? A gente vai ter que fazer no final das contas um tipo de um Map, tá? Então eu vou dar um return, e nesse Map aqui, vamos ver se o Copilot me ajuda ou mais me atrapalha. Vamos ver o que que ele faz, ó.

**[03:31]** Eu pego o Customers, e eu tô mapeando aqui pra cada Customer, eu vou retornar o CustomerID, o Name, o Address, tá? E o Address aqui é com A maiúscula, meu Deus, toda vez que eu vejo isso. E eu retorno esse cara aqui, legal? Daí fica mais fácil, porque eu vou retornar esse cara, e aqui em cima, galera, olha que coisa linda. Eu simplesmente dou um return, tá? OutputMapper.to, OutputCustomers. Olha só que maravilha, galera. O nosso caso de uso, o nosso useCase, no final das contas, ele ficou com duas linhas. Por quê? Porque esse Mapper aqui, ele me ajuda a mapear, e se a gente conseguir trabalhar de uma forma mais abstrata, a gente pode criar um tipo de um Generic pra conseguir receber qualquer tipo e trabalhar, eu acho que fica legal.

**[04:30]** Dá pra gente pensar em algo depois, legal? E agora, eu vou chegar, importar esse cara que não existia, a gente tem que ter um Input, esse Input eu vou passar um objeto zerado no meu Execute, né? Porque não tem nada, realmente. E agora a gente vai rodar e ver se vai funcionar. Vamos ver se ele lista aqui pra gente. Beleza, funcionou, galera. Então finalmente, a gente terminou aí o nosso Input, o nosso Create, Update, Find e List. Tô criando aqui no formato de teste de unidade, mas sim, tá? Sempre vai ser bom e importante você testar de forma integrada também, né?

**[05:17]** Obviamente você já tem essa pegada de como se faz, eu acho que quando a gente fez o Find, onde ele tem a versão de teste integrado, onde realmente ele passa pelo repositório pra conseguir fazer a nossa aplicação funcionar. Nesse caso, a gente tá moqueando o repositório pra testar somente o comportamento da nossa unidade, mas o teste de integração também é importante. Legal? Então, essa que é a pegada aqui, galera. Um abraço pra você e até o nosso próximo vídeo.

---

← [Testando usecase para listagem de Customer](../m03-iniciando-com-use-cases/f322-m03-a12-testando-usecase-para-listagem-de-customer.md) · [Desafio de usecases](../m03-iniciando-com-use-cases/f322-m03-a14-desafio-de-usecases.md) →
