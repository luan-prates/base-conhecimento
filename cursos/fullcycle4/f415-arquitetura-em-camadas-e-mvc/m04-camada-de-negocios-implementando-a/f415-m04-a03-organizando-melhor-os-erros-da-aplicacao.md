---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura em camadas e MVC"
modulo: "Camada de Negócios - Implementando a Lógica"
aula: 3
titulo: "Organizando melhor os erros da aplicação"
duracao: "06:22"
status: transcrita
conteudo_id: 16022
video_id: "e346b8c4-b87d-4a0e-a2ca-ef16b93ed504"
temas: []
---

# Organizando melhor os erros da aplicação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura em camadas e MVC](../f415-arquitetura-em-camadas-e-mvc.md) › [Camada de Negócios - Implementando a Lógica](f415-m04-camada-de-negocios-implementando-a.md)

← [Implementando o EmployeeService](../m04-camada-de-negocios-implementando-a/f415-m04-a02-implementando-o-employeeservice.md) · [Criando o CompanyService](../m04-camada-de-negocios-implementando-a/f415-m04-a04-criando-o-companyservice.md) →

## Transcrição

**[00:00]** Olá pessoal, então na última aula nós aprendemos um pouquinho sobre como criar aqui inicialmente nosso service do fluxo de employee. Só que a gente percebeu um ponto que a gente está fazendo um throw new app error e aí o método está tendo que passar por parâmetro o código de erro. Só que a gente pode melhorar isso daqui um pouquinho, basicamente colocando um funcionamento mais fácil aqui, até para ficar mais simples de entender qual erro está sendo retornado. E qual status code consequentemente seria retornado. Beleza? Então como a gente faria aqui? No nosso appError. A gente tinha criado um appError. ExtendError. Ele tem o status code. A gente vai ter o construtor. Que ele vai colocar o status code. E ele vai ter o objectSetPrototypeOf. E a gente vai colocar aqui essa tipagem, né? A gente pode melhorar aqui uns pontos colocando algumas coisas a mais aqui no nosso appError. Então, primeiramente, eu vou colocar para o statusCode padrão um default aqui, vai ser um 400, tá? Então, a gente vai colocar para se acaso não enviar, vai ser um 400 e ele vai assumir isso como valor, beleza?

**[00:58]** Só que aí a gente vai colocar alguns métodos aqui juntos. Então, a gente vai colocar agora aqui export class eu vou colocar por exemplo not found error, só que ele vai estender quem? O nosso app error e o nosso app error estende o error, tá? Então aqui eu vou facilitar pra gente o not found basicamente colocando o código certo pro método aqui beleza? Então eu vou colocar aqui um construtor, assim como a gente já fez ele vai receber uma mensagem e essa mensagem a gente vai passar por parâmetro, a gente vai passar qual status code? 404, né? E aí assim a gente vai ter um método já fácil aqui pra gente poder utilizar. A gente pode criar outros aqui, como por exemplo um validation error, tá? E aí o validation error retorna 400. Mas por enquanto, como a gente não vai precisar, eu vou manter só o not found error aqui, a gente poderia criar outros por exemplo, se você for implementar esse projeto, colocar mais coisas nele, a gente poderia criar aqui um forbidden error, tá? Um forbidden e aí o forbidden ele retornaria por exemplo um 403 aqui, tá?

**[01:57]** Um unauthorized error, então a gente poderia criar aqui por exemplo um unauthorized error tá? E ele retornar um 401, por exemplo. Só que são casos aqui que a gente pode até criar todos aqui, por exemplo, os mais importantes 400, 401, 403, bad gateway, internal server, mas a gente talvez não utilize. Então, eu vou colocar só not found e o nosso internal server error, caso aconteça alguma coisa que vai ser o 500 aqui beleza então a gente vai utilizar esse Not Found Error vindo aqui no nosso service e vou colocar Not Found Error tá eu posso tirar que essa mensagem no fim e fica bem mais mais enxuto aqui porque eu não preciso ficar colocando o código chumbado dentro do nosso aqui no nosso arquivo eu posso simplesmente utilizar o método e passar a mensagem E aí a nossa implementação vai saber qual o código Assim a gente também pode utilizar No fluxo de empresa Quando a gente for criar aqui juntos E assim fica bem mais simples A gente vai facilitando aqui a utilização do nosso projeto Beleza?

**[02:58]** Então espero que vocês tenham gostado No próximo aula a gente vai continuar aprendendo aqui juntos E partir para a parte aqui da empresa, beleza? Vejo vocês lá. you you you you you you you you you

---

← [Implementando o EmployeeService](../m04-camada-de-negocios-implementando-a/f415-m04-a02-implementando-o-employeeservice.md) · [Criando o CompanyService](../m04-camada-de-negocios-implementando-a/f415-m04-a04-criando-o-companyservice.md) →
