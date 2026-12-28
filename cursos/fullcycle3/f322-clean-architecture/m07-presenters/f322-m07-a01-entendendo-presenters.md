---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Presenters"
aula: 1
titulo: "Entendendo Presenters"
duracao: "07:51"
status: transcrita
conteudo_id: 8275
video_id: "2b0ebd8b-5a0e-4ead-9dbb-eccd2403c4de"
temas: []
---

# Entendendo Presenters

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Presenters](f322-m07-presenters.md)

← [Validando Product](../m06-validacoes-vs-acoplamento/f322-m06-a04-validando-product.md) · [Criando Presenter para listagem de customer](../m07-presenters/f322-m07-a02-criando-presenter-para-listagem-de-customer.md) →

## Transcrição revisada pela plataforma

Neste capítulo, vamos falar sobre algo que realmente é bem interessante e consegue salvar a nossa vida, principalmente a sua aplicação. Ela vai ter que devolver diversos formatos para o usuário final e às vezes o usuário final está em um command line interface, às vezes ele está em um Kafka, às vezes está em um GRPC ou ele está como uma simples api rest. E eu estou falando agora, nesse momento, dos nossos presenters. Então, o que acontece quando estamos trabalhando com Clean Arch, você vai perceber que temos exatamente esse fluxo, a gente recebeu a chamada em um controller, ta? Vamos acompanhar aqui comigo, olha só, eu vou na nossa pasta de API e aqui dentro de routes eu tenho, no final das contas, o meu controller. Assim, vamos entender o que aconteceu. Eu recebi a minha chamada, essa chamada está caindo em um controller que, no final, é esse que o express acabou roteando. Eu recebo a requisição e tenho a opção de dar a minha response, porém, quando eu caio nesse controller eu vou ter a chance de passar dados de entrada para o meu Use Case. Então, olha só que interessante, nesse caso, o meu input não é nada, ou seja, o meu input está zerado. Nesse caso aqui, o meu input é esse dto quando eu estou querendo criar um novo customer para mim. Mas, independente dessa forma, quando eu executo o meu Use Case, ele vai retornar um output que é o dto que já temos, portanto, temos esse output sendo gerado. 

 

Então, o que estamos fazendo nesse momento? Nós estamos pegando a saída do nosso output e cuspindo em um formato de JSON na nossa API e tá tudo bem. Fizemos algo de errado? Em tese, não. Porém, o que acontece? Aqui nós estamos partindo do seguinte princípio, que o retorno do dto é igual ao resultado do que eu quero disponibilizar como resposta da API. Como assim, Wesley? Vamos imaginar, eu tenho esse meu output aqui, esse output eu estou partindo do princípio que ele é idêntico ao meu dto. Logo, se eu tenho o dto que vai retornar um id com letra minúscula aqui, vai ser exatamente como o dto acaba colocando. Porém, nós podemos ter alguns casos um pouco diferentes. Vamos imaginar, vamos olhar esse nosso dto, só pra ficar um pouco mais claro. Vou pegar esse dto que é uma lista de customer que ele está trazendo para a gente, o que acontece? Vamos partir do seguinte princípio, vamos imaginar que estamos retornando o dto nesse formato, mas, no final das contas, na API, o que vai ser entregue, vai ser isso aqui, é assim que queremos que seja exibido no JSON para o client que vai consumir. Portanto, nesse caso, estamos em um impasse, porque o meu dto está dessa forma, e a minha API está exigindo que eu retorne nesse formato, ou seja, nesse caso temos essa diferença, o dto está diferente do resultado que vai sair da API. Como é que eu consigo resolver esse tipo de problema? Esse é um ponto que eu queria falar para você. Um outro ponto também é que estamos partindo do princípio que tudo é JSON, mas e se eu quiser o resultado em XML? Você consegue começar a perceber como é que essa coisa começa a ficar um pouco complexa? E aqui estamos falando que é uma API. rest, certo? Mas, e se eu tivesse que trabalhar com Kafka e no Kafka o dto ainda era diferente, aqui no name estava como first name e eu tinha que publicar no Kafka dessa forma, para conseguir cumprir o esquema que o Kafka está me colocando, por exemplo. Como é que eu consigo fazer essa transformação? Então você consegue perceber como a coisa começa a complicar.

 

Aqui só está funcionando porque eu estou partindo do princípio que o meu dto é igual a minha api, mas, se fosse diferente, agora vamos precisar começar a trabalhar com ele aí no meio, e o que vamos trabalhar aí no meio é chamado de presenter. Se você olhar aqui quando nós retornamos o nosso output, conseguimos pegar esse output e colocar em um nosso presenter. E isso significa que o presenter vai ser responsável por organizar nossa informação para que ela seja exibida para o usuário final. Muita gente aqui vai falar de view model para o retorno, como vamos trabalhar, mas esquecendo de frameworks e esquecendo qualquer outro tipo de conceito, pense que o presenter é o que vai exibir os dados da forma como eu estou querendo, independente do contexto. Se eu estiver trabalhando com Kafka, eu tenho um presenter para Kafka, se eu estiver com RabbitMQ eu tenho um presenter para RabbitMQ e se eu quiser trabalhar com rest, eu tenho um presenter para rest. Logo, olha só que legal que dá para conseguirmos trabalhar. No nosso próximo vídeo, nós vamos exatamente aprender a trabalhar com isso e deixar a nossa aplicação muito mais flexível. Maravilha! Um grande abraço e até o nosso próximo vídeo.

## Transcrição

**[00:00]** Bom pessoal, o seguinte, agora aqui nesse capítulo, a gente vai falar sobre um cara que realmente é bem interessante e ele consegue salvar a nossa vida, principalmente a sua aplicação, ela vai ter que devolver diversos formatos para o usuário final. E às vezes o usuário final, ele está no Command Line Interface, às vezes ele está num Kafka, às vezes ele está num gRPC, às vezes ele está como uma simples API REST. E eu estou falando agora, nesse momento, de quem? Dos nossos Presenters. Então o que acontece? Quando a gente está trabalhando aqui com o CleanArc, você vai perceber que a gente tem exatamente esse fluxo.

**[00:50]** A gente recebeu a chamada num controller, o controller, vamos acompanhar aqui comigo galera. Olha só, eu vou aqui na nossa pasta de API, e aqui dentro de Routes, eu tenho no final das contas o meu controller. Então vamos entender o que aconteceu. Eu recebi a minha chamada, essa minha chamada está caindo aqui num controller, que no final das contas é esse cara aqui que a nossa express acabou roteando. Eu recebo a minha requisição, eu recebo aqui, e tenho a opção de dar a minha response, inclusive. Legal? Porém, o que acontece? Quando eu caio aqui nesse controller, eu vou ter o que?

**[01:35]** A chance de passar dados de entrada para o meu use case. Então olha só que interessante, nesse caso o meu input não é nada, ou seja, o meu input está zerado aqui. Nesse caso aqui, o meu input é esse DTO, quando eu estou querendo criar um novo customer aqui para mim. Mas independente dessa forma, o que vai acontecer? Quando eu executo aqui o meu use case, o meu use case vai retornar o que para mim? Um output, que é o DTO que a gente já tem aqui para a gente. Então a gente tem esse output sendo gerado aqui bonitinho. E aí o que a gente está fazendo nesse momento, meu povo?

**[02:21]** Nós estamos pegando a saída do nosso output e cuspindo aqui no formato de JSON aqui na nossa API. E está tudo bem, tá? A gente fez algo de errado? Em tese, não. Porém, o que acontece? Aqui nós estamos partindo do seguinte princípio, que o retorno do DTO é igual ao resultado do que eu quero disponibilizar como resposta da API, legal?

**[03:15]** Então como assim Wesley? Vamos imaginar, eu tenho esse meu output aqui, esse meu output eu estou partindo do princípio que ele é idêntico ao meu DTO. Então se eu tenho o meu DTO que vai retornar um id com letra minúscula, aqui vai ser exatamente como o DTO acaba colocando. Porém nós podemos ter alguns casos um pouco diferentes, tá? Vamos imaginar aqui, vamos olhar esse nosso DTO aqui, galera, só para ficar um pouco mais claro. Eu vou pegar esse DTO aqui, que é uma lista de customer que ele está trazendo aqui para a gente, legal? Então o que acontece? Vamos partir do seguinte princípio, vamos imaginar que a gente está retornando o DTO nesse formato, mas no final das contas, na API, o que vai ser entregue vai ser isso aqui.

**[04:11]** É assim que a gente quer que seja exibido o JSON para o client que vai consumir. Então nesse caso a gente está em um impasse, por quê? Porque o meu DTO está dessa forma e a minha API está exigindo que eu retorne nesse formato. Ou seja, nesse caso aqui, a gente tem essa diferença, o DTO está diferente do resultado que vai sair da API. Como que eu consigo resolver esse tipo de problema? Então esse aqui é um ponto que eu queria falar para você.

**[04:57]** Um outro ponto aqui também é que aqui a gente está partindo do princípio que tudo é JSON. Eu estou partindo do princípio que tudo é JSON. Mas e se eu quiser o resultado em XML? Você consegue começar a perceber como é que essa coisa começa a ficar um pouco complexa? E aqui a gente está falando que é uma PIREST, mas e se eu tivesse tendo que trabalhar com Kafka e no Kafka o DTO ainda era diferente, aqui no NAME estava como FIRSTNAME e eu tinha que publicar no Kafka dessa forma para conseguir cumprir o esquema que o Kafka está me colocando, por exemplo.

**[06:01]** Como que eu consigo fazer essa transformação? Então você consegue perceber como a coisa começa a complicar? Aqui só está funcionando porque eu estou partindo do princípio que o meu DTO é igual a minha PIREST, mas se fosse diferente agora a gente vai precisar começar a trabalhar com o cara aí no meio. E o cara que a gente vai trabalhar aí no meio é um camarada chamado de PRESENTER, é isso mesmo. Se você olhar aqui, quando nós retornamos o nosso OUTPUT, a gente consegue pegar esse OUTPUT e colocar esse cara em um nosso PRESENTER, e o que isso significa nesse momento?

**[06:49]** Significa que o PRESENTER vai ser responsável por organizar essa nossa informação para que ela seja exibida para o usuário final. Muita gente aqui vai falar de VIEW MODEL para o retorno, como a gente vai trabalhar, mas esquecendo de FRAMEWORKS, esquecendo de qualquer outro tipo de conceito. Pense que o PRESENTER é o cara que vai exibir os dados da forma como eu estou querendo independente do contexto. Se eu estiver trabalhando com Kafka, eu tenho um PRESENTER para Kafka, se eu estiver com RabbitMQ eu tenho um PRESENTER para RabbitMQ, se eu quiser trabalhar com REST eu tenho um PRESENTER para REST. Então olha só que bacana que dá para a gente conseguir trabalhar.

**[07:35]** Então o que a gente vai fazer agora no nosso próximo vídeo? Nós vamos exatamente aprender a trabalhar com esse cara e deixar a nossa aplicação muito mais flexível. Maravilha? Um grande abraço e até o nosso próximo vídeo.

---

← [Validando Product](../m06-validacoes-vs-acoplamento/f322-m06-a04-validando-product.md) · [Criando Presenter para listagem de customer](../m07-presenters/f322-m07-a02-criando-presenter-para-listagem-de-customer.md) →
