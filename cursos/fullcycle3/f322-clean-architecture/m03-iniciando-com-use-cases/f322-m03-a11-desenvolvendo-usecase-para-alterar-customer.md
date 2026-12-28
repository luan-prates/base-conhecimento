---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 11
titulo: "Desenvolvendo UseCase para alterar Customer"
duracao: "06:17"
status: transcrita
conteudo_id: 7977
video_id: "7eb8e5a1-55c7-4ec4-8c95-932061611f8d"
temas: []
---

# Desenvolvendo UseCase para alterar Customer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Criando UseCase para alterar Customer](../m03-iniciando-com-use-cases/f322-m03-a10-criando-usecase-para-alterar-customer.md) · [Testando usecase para listagem de Customer](../m03-iniciando-com-use-cases/f322-m03-a12-testando-usecase-para-listagem-de-customer.md) →

## Transcrição revisada pela plataforma

Agora que já temos esse nosso teste, nós vamos criar o nosso Use Case. Então vamos lá, update.customer.usecase.ts e agora, o que vamos fazer? Eu vou dar um export default.class UpdateCustomerUseCase, e tem que ter um private CustomerRepository, sendo que esse customer repository corresponde à interface. E agora, tenho o meu constructor e esse constructor cria o meu repositório. Agora, eu tenho o meu execute, mas o meu co-pilot está falando para o Promise: “o meu é any, e eu não quero any, eu quero que ele retorne realmente, quero que ele receba um InputUpdateCustomerDto e aqui no output eu quero um OutputUpdateCustomerDto.”. Será que nesse Use Case a gente realmente precisava retornar um output? Precisa, eu acho que todo Use Case, por padrão, tem que retornar um output de uma forma ou de outra. Pode ter pessoas que eventualmente, possam discordar de mim, falando: “um update eu não retorno id etc”. Mas, eu acho que vale a pena, ok? Minha opinião pessoal. Porém, eu não diria que uma pessoa que não retorne, que o output seja void, estaria errado, porque o dado de input vai ser igual ao dado de output. Mas, vamos imaginar que temos um updated at, por exemplo, quando alteramos a data de alteração, então, esse output, os dados podem ser diferentes. Assim, eu recomendo que você trabalhe dessa forma. 

 

E agora, o que vamos fazer? Vamos dar um const customer = await CustomerRepository.find(input.id ou seja, tenho que buscar o cliente. Portanto, nós vamos ter que fazer algumas diferenças aqui. Isto é, eu vou dar um customer.changename, eu vou precisar mudar o nome e esse meu change name vai ser input.name e vou dar um customer.changeAddress para o nosso new Address, porque é um value object. Portanto, Input.address aqui para a gente, legal? Então, agora eu já alterei a minha entidade, ela está no estado correto e agora eu tenho que executar o update no meu repositório. Assim, é await this.CustomerRepository.update e agora eu tenho que retornar o meu output. Logo, vou dar um return, e o id customer.id, customer.name, o Address aqui para gente, sendo que o meu Address é com A maiúsculo. Depois a gente refatora isso uma hora. Mas, olha só que interessante, perceba que eu estou retornando os mesmos dados para bater com essa assinatura. E se você perceber, os dados, eles estão pegando os dados da minha entidade que foi alterada, mas lembrando sempre, se eu tivesse algum outro dado que por consequência dessa alteração, como um updated at, esse dado deveria estar alterado, por isso é importante a gente ter essa alteração, nesse caso, pode parecer algo mais complexo do que deveria ser, mas eu acho que para vocês entenderem a ideia, é importante frisar isso. E agora vamos aqui, importar e em tese esse teste deveria rodar. Vamos lá. Passou o nosso teste! Estou feliz e estou contente para eu conseguir trabalhar. Maravilha galera! Então matamos mais um caso de uso e provavelmente teríamos o mesmo problema se a gente desse um throw no caso, e onde o endereço estivesse inválido ou qualquer coisa desse tipo. Vou recomendar que você faça as outras implementações só para não ficar também tão repetitivo. Abraços!

## Transcrição

**[00:00]** Bom galera, agora que a gente já tem esse nosso teste aqui, o que a gente vai fazer? Nós vamos criar o nosso use case. Então vamos lá nesse momento. Vamos lá, update.customer.usecase.ts E agora, esse camarada aqui, esse nosso camarada, o que a gente vai fazer? Eu vou dar um export default-class-update-customer-usecase aqui pra gente. E esse camarada aqui, ele tem que ter um private-customer-repository, sendo que esse customer repository, ele corresponde a interface.

**[00:53]** Legal? E agora, eu tenho o meu constructor. E esse meu constructor, ele cria aqui o meu repositório. E agora, eu tenho aqui o meu execute. Mas aí que tá, galera. Ele tá, o meu copilot tá falando pro promise meu, é N. E eu não quero N, eu quero que ele retorne realmente, eu quero que ele receba um input-update-customer-dto. E aqui o output, eu quero um output.

**[01:43]** Cadê? Update-customer-dto. Output-update-customer-dto, é isso aí. Galera, será que nesse use-case a gente realmente precisava retornar um output? Galera, na real, precisa, tá? Eu acho que todo use-case, por padrão, ele tem que retornar um output, de uma forma ou de outra. Pode ter pessoas que, eventualmente, possam discordar de mim falando, poxa, um update, eu não retorno ID, etc. Mas, eu acho que vale a pena, tá? Minha opinião pessoal. Mas eu não diria que uma pessoa que não retorna, que o output seja void, estaria errado. Porque o dado de input vai ser igual ao dado de output.

**[02:33]** Mas, vamos imaginar que a gente tem um updated yet, por exemplo. Quando a gente altera a data de alteração. Então, esse output, os dados, eles podem ser diferentes. Então, eu recomendo que você trabalhe dessa forma, tá? E agora, o que a gente vai fazer? A gente vai dar um const Customer-await-customer-repository-find-input Ou seja, eu tenho que buscar o cliente. E agora, a gente vai ter que fazer algumas diferenças aqui, né? Ou seja, eu vou dar aqui um Customer Um Customer.ChangeName Eu vou precisar mudar o nome do cara, tá?

**[03:21]** E esse meu ChangeName, ele vai ser Input.Name Tô viajando, galera. ChangeName, ChangeName Input.Name E eu vou dar um Customer.ChangeAddress Para o nosso New Address Porque é um velho object aqui pra gente, né? Então, Input.Address Show de bola aqui pra gente. Legal? Então, agora, eu já alterei a minha entidade. Ela tá no estado correto agora. E agora, eu tenho que executar o Update do camarada no meu repositório.

**[04:12]** Então, await this CustomerRepositoryUpdate E agora, eu tenho que retornar o quê? O meu Output. Então, eu vou dar aqui um Return, tá? E o id CustomerID, o CustomerName, o Address Aqui pra gente. Beleza? Sendo que o meu Address é com A maiúsculo. Elaiá! Depois a gente refatora isso uma hora. Mas, olha só que interessante, galera. Perceba que eu tô retornando os mesmos dados pra bater com essa assinatura.

**[04:57]** E se você perceber, os dados, eles tão pegando os dados da minha entidade que foi alterada. Mas, lembrando sempre, tá? Sempre, sempre lembrando. Se eu tivesse algum outro dado que, por consequência dessa alteração, como um UpdatedAt, esse dado ia tá alterado. Por isso que é importante a gente ter essa alteração. Nesse caso, pode parecer uma parada mais complexa do que deveria ser. Mas, eu acho que, pra vocês entenderem a ideia, eu acho que é importante frisar essa parada. Beleza? E agora, a gente vai aqui. Vai importar esse cara. E, em tese, esse teste deveria rodar.

**[05:43]** Vamos lá. Passou o nosso teste. Tô feliz, tô contente. Aqui pra eu conseguir trabalhar. Maravilha, galera! Então, matamos mais um aqui. Caso de uso, né? Realmente, tá? A gente iria ter o mesmo problema se a gente desse um Troll aí no caso, e onde o endereço estivesse inválido, ou qualquer coisa desse tipo. Vou recomendar que você faça as outras implementações, só pra pegada aqui não ficar também tão repetitiva. Fechou? Abraços!

---

← [Criando UseCase para alterar Customer](../m03-iniciando-com-use-cases/f322-m03-a10-criando-usecase-para-alterar-customer.md) · [Testando usecase para listagem de Customer](../m03-iniciando-com-use-cases/f322-m03-a12-testando-usecase-para-listagem-de-customer.md) →
