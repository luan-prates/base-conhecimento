---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Camada de API"
aula: 5
titulo: "Fazendo nosso teste retornar 500"
duracao: "03:38"
status: transcrita
conteudo_id: 8053
video_id: "845fcdda-6a0a-4278-a264-477a7951d362"
temas: []
---

# Fazendo nosso teste retornar 500

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Camada de API](f322-m04-camada-de-api.md)

← [Criando primeiro endpoint](../m04-camada-de-api/f322-m04-a04-criando-primeiro-endpoint.md) · [Testando listagem de Customers](../m04-camada-de-api/f322-m04-a06-testando-listagem-de-customers.md) →

## Transcrição revisada pela plataforma

Bom pessoal, agora você já deve ter imaginado uma coisinha. Se estivéssemos falando especificamente em TDD, de forma geral, a gente nem precisaria ter botado esse try aqui. Por quê? Porque a gente ia fazer passar, mas e se não recebermos os dados nesse formato? A gente precisa realmente de um erro e é isso que vamos fazer agora. Então, eu vou criar um outro teste e esse nosso teste vai fazer com que a gente tenha necessariamente um erro, precisamos errar, né? Vamos ver o que acontece aqui. Eu vou criar um outro teste e eu vou colocar: it should not create a customer, sendo que esse é um async para mim. E isso aqui vai me ajudar a fazer o que? Deixa só eu ver aqui por que ele está bravo comigo. Então vamos lá, o que eu quero fazer aqui? Quero passar parâmetros errados para a gente conseguir receber um erro. Portanto, vou colocar: const response = await request app.post, onde vamos acessar, /customer.send e este meu send, vai passar apenas o nome, a gente não vai passar o endereço, então, vou colocar aqui John, não vamos passar o endereço e agora eu quero que o status para mim, realmente retorne 500. Portanto, vou colocar: expect response.status.toBe500, porque se não for 500, não vale, certo? Porque estamos passando os dados errados e o nosso Use Case tem que ficar bravo com a gente, ou mesmo o próprio DTO não vai conseguir receber as informações. Ele conseguiu passar aqui essa informação, certo? Olha só aqui, que legal, já conseguimos verificar realmente se consegue trabalhar. Qual é o tipo de erro que conseguimos colocar e eu estou ficando cada vez mais feliz. Por outro lado, sabemos que nós temos um outro tipo de situação e a situação é quando eu quero listar os nossos clientes. Eu posso ter alguns outros endpoints para eu fazer esses tipos de listagem e é por conta disso, que no nosso próximo vídeo, nós vamos fazer esse processo, nós vamos criar, pelo menos, uns dois registros e depois vamos fazer o processo de listagem para realmente garantir que estamos tendo todos esses processos. Um grande abraço e até o nosso próximo vídeo.

## Transcrição

**[00:00]** Bom pessoal, agora você já deve ter imaginado uma coisinha, né? Se a gente estivesse falando aqui especificamente em TDD, de forma geral, a gente nem precisaria ter botado esse try aqui, por quê? Porque a gente ia fazer essa parada passar, mas e se a gente não receber os dados nesse formato? A gente precisa realmente de um erro, tá? E é isso que a gente vai querer fazer agora, tá? Então o que eu vou fazer? Eu vou criar um outro teste aqui, tá? E esse nosso teste, ele vai fazer com que a gente tenha necessariamente um erro, tá? A gente precisa errar, né?

**[00:45]** Vamos ver o que acontece aqui. Eu vou criar um outro teste, tá? Eu vou colocar it should not create a customer, tá? Sendo que esse cara aqui é um async, aqui pra mim, legal? E isso aqui, ele vai me ajudar a fazer o quê? Deixa eu só ver aqui, por que que ele tá bravo aqui comigo, galera? O cara tá muito bravo, ah, aqui, show de bola! Então vamos lá, o que que eu quero fazer aqui? Eu quero passar parâmetros errados aqui pra gente conseguir receber um erro.

**[01:31]** Então vou colocar aqui, ó, vou colocar const response é igual a await, tá, request app, ponto post, onde a gente vai acessar a barra customer, ponto send, e esse meu send aqui, galera, ele vai passar apenas o nome aqui pro cara, a gente não vai passar o endereço, tá? Então vou colocar aqui, ó, john, aqui pra gente, a gente não vai passar o endereço. E agora eu quero que o status aqui pra mim, ele realmente retorne 500, tá?

**[02:17]** Então vou colocar expect response.status to be 500, porque se não for 500 não vale, né? Porque a gente tá passando os dados errados e o nosso use case, ele tem que ficar bravo com a gente, né? Ou mesmo o próprio DTO não vai conseguir receber as informações, então ó, ele conseguiu passar aqui essa informação, tá? Olha só aqui, galera, que bacana, a gente já agora conseguiu verificar realmente, né, se a gente consegue trabalhar, né, qual que é o tipo de erro que a gente conseguiu colocar, e eu tô ficando cada vez mais feliz, né? Por outro lado, a gente sabe que nós temos um outro tipo de situação, tá?

**[03:07]** E a situação é quando eu quero listar os nossos clientes, né? Eu posso ter alguns outros endpoints aqui pra eu fazer esses tipos de listagem. Então é por conta disso que o nosso próximo vídeo, o que que eu vou fazer? Nós vamos fazer esse processo, nós vamos criar pelo menos uns dois revistos e depois a gente vai fazer o processo de listagem pra realmente garantir que a gente tá tendo todos esses processos, beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [Criando primeiro endpoint](../m04-camada-de-api/f322-m04-a04-criando-primeiro-endpoint.md) · [Testando listagem de Customers](../m04-camada-de-api/f322-m04-a06-testando-listagem-de-customers.md) →
