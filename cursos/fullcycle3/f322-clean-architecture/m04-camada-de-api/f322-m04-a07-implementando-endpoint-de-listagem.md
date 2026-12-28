---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Camada de API"
aula: 7
titulo: "Implementando endpoint de listagem"
duracao: "03:28"
status: transcrita
conteudo_id: 8055
video_id: "ff17ac61-a1ae-44c3-b9ef-7f17360702c5"
temas: []
---

# Implementando endpoint de listagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Camada de API](f322-m04-camada-de-api.md)

← [Testando listagem de Customers](../m04-camada-de-api/f322-m04-a06-testando-listagem-de-customers.md) · [Endpoint para Products](../m04-camada-de-api/f322-m04-a08-endpoint-para-products.md) →

## Transcrição revisada pela plataforma

Bom pessoal, no último vídeo nós criamos os nossos testes para garantir que está tudo funcionando na nossa listagem. Agora, o que teremos que fazer? Nós vamos ter que criar mais uma rota para que nós possamos fazer a listagem. Isso aqui, de forma geral, tem que ser algo bem simples para a gente fazer. Eu vou colocar o customerRoute.get/asyn, onde eu vou receber o request e o meu response. E agora o que vou fazer no final das contas? Eu preciso ter acesso ao meu Use Case novamente, e olha só que interessante, o meu autopilot já está querendo me ajudar aqui um pouquinho com isso, certo? Esse meu execute, o meu DTO, ele recebe, acho que, tudo em branco. Vamos lá, create customer use case, não é create customer use case, nós sabemos que o nosso Use Case, neste caso aqui, é Use Case, e a gente tem o nosso list customer use case, então, é list customer use case, e nesse nosso caso aqui, vamos receber um output com a listagem, e caso dê algum erro, retornamos este erro para gente. Então, é basicamente isso que tínhamos que fazer para botar para rodar.

 

Portanto, percebam a simplicidade que acaba ficando aqui nessas minhas rotas, que no final das contas, são os meus controllers. Fica algo extremamente fácil e extremamente simples de conseguirmos trabalhar. Vamos ver se esse cara agora vai funcionar com a gente, deixa eu dar um run em todos os testes para ver se não quebramos nada, inclusive, vamos ver se ele vai funcionar. E passou should list all customer. E para garantir também, eu vou dar um npm test aqui para rodar todos os testes do nosso programa até agora, somente para garantir que está tudo funcionando, todos os Use Cases, está tudo rolando, tudo bonitinho. Já rodamos aqui mais de 18 suites, mais de 50 testes que desenvolvemos. Logo, eu estou nesse momento ficando cada vez mais confortável em trabalhar, a cobertura de testes obviamente, ela me deixa muito mais seguro nesse momento. E daqui para frente, a gente vai ter alguns novos desafios. Não pense que as coisas acabaram por aí, tem novos desafios que você vai encontrar no dia a dia, quando você trabalha com clean arch e não necessariamente com clean arch, com qualquer coisa que acaba envolvendo, de forma geral, o seu domínio. Então, a gente vai falar mais nos nossos próximos vídeos. Um grande abraço e até a próxima!

## Transcrição

**[00:00]** Bom pessoal, no último vídeo nós criamos os nossos testes aqui para garantir que está tudo funcionando a nossa listagem. Agora o que a gente vai ter que fazer? Nós vamos ter que criar mais uma rota aqui para que nós possamos fazer a listagem. Isso aqui de forma geral tem que ser algo bem simples para a gente fazer. Então vamos lá. Eu vou colocar assim, CustomerRoute.get e aqui eu vou colocar a barra onde eu vou receber o request e o meu response aqui para mim. E agora aqui, o que vai fazer no final das contas? Eu preciso ter acesso ao meu use case novamente e olha só que interessante, o meu cara aqui já está querendo me ajudar aqui um pouquinho com isso.

**[01:01]** Esse meu Execute, o meu DTO, ele recebe, eu acho que tudo em branco, vamos lá. CreateCustomerUseCase não é CreateCustomerUseCase. A gente sabe que o nosso use case, nesse nosso caso aqui, e a gente tem o nosso ListCustomerUseCase. Então é ListCustomerUseCase. E nesse nosso caso aqui, a gente vai receber um output com a listagem dos caras e caso dê algum erro, a gente retorna esse erro aqui para a gente. Legal?

**[01:47]** Então é basicamente isso que a gente tinha que fazer para botar esse cara para rodar. Então perceba, galera, a simplicidade que acaba ficando aqui nessas minhas rotas, que no final das contas são os meus controllers. Fica algo extremamente fácil, extremamente simples e a gente conseguiu trabalhar, legal? Então vamos ver se esse cara agora vai funcionar aqui com a gente. Deixa eu dar um run em todos os testes para a gente ver se a gente não quebrou nada inclusive e vamos ver se ele vai funcionar. E passou! Should list all customer. E para garantir também, eu vou dar um npm test aqui para rodar todos os testes do nosso programa até agora, somente para garantir que está tudo funcionando, todos os use cases, está tudo rolando, tudo bonitinho.

**[02:40]** Show de bola! Já rodamos aqui mais de 18 suites, mais de 50 testes aqui que a gente desenvolveu. Então eu estou, nesse momento, ficando cada vez mais confortável em trabalhar. A cobertura de testes, obviamente, me deixa muito mais seguro nesse momento. Maravilha? E daqui para frente a gente vai ter alguns novos desafios. Não pense que as coisas acabaram por aí. Tem novos desafios que você vai encontrar no dia a dia quando você trabalha com o CleanArc e não necessariamente com o CleanArc, com qualquer coisa que acaba envolvendo de forma geral o seu domínio. Então a gente vai falar nos nossos próximos vídeos.

**[03:25]** Um grande abraço e até a próxima!

---

← [Testando listagem de Customers](../m04-camada-de-api/f322-m04-a06-testando-listagem-de-customers.md) · [Endpoint para Products](../m04-camada-de-api/f322-m04-a08-endpoint-para-products.md) →
