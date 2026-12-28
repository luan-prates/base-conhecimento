---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 2
titulo: "Criando nosso primeiro DTO"
duracao: "06:37"
status: transcrita
conteudo_id: 7966
video_id: "efe0de54-6ccd-48ee-836a-f4188307af26"
temas: []
---

# Criando nosso primeiro DTO

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Relembrando projeto](../m03-iniciando-com-use-cases/f322-m03-a01-relembrando-projeto.md) · [Testando criação para o primeiro usecase](../m03-iniciando-com-use-cases/f322-m03-a03-testando-criacao-para-o-primeiro-usecase.md) →

## Transcrição revisada pela plataforma

Bom pessoal, agora vamos começar a colocar a mão na massa. Então, o que acontece? Vamos adicionar mais uma camada na aplicação. Dentro dessa pasta SRC, vou criar uma camada chamada Use Case. O que essa camada de Use Case vai fazer, é nos ajudar a colocar a intenção do nosso projeto, ou seja, um usuário quer, por exemplo, buscar um cliente, portanto, eu vou ter o Use Case de find, ou seja, find customer. Por que estou dizendo isso? Porque é uma intenção do usuário, é algo realizado por alguém. Esse usuário pode ser, tanto um robô, uma API que vai chamar, como pode ser também uma pessoa que vai interagir através de um web server, que vai interagir via GRPC. Assim, não importa o meio que essa pessoa vai chegar, e o que eu quero nesse momento aqui? Eu não quero me preocupar neste momento com o Web Server, não quero me preocupar neste momento com nada disso. Eu quero me preocupar, com o que vai fazer com que tudo isso acabe funcionando.

 

Logo, eu vou criar uma pastinha chamada de Customer, e nessa minha pasta de customer é onde terei todos os dados do Use Case. Eu vou ter o meu Use Case de customer. Agora, o que o meu customer vai fazer? Vamos imaginar que eu quero buscar alguma coisa no meu customer, eu quero buscar um cliente, então, vou criar uma pasta chamada find. Se você perceber, eu vou criar uma pasta para cada Use Case, pois, não quero misturar, porque cada Use Case tem um propósito diferente. Eventualmente, eles podem ser até similares, mas a grande sacada é que eles são isolados, eles têm propósitos diferentes, mesmo que o código seja similar. Mesmo que tenhamos aquela vontade de refatorar esse código e utilizar apenas um. Lembra aquela história da duplicação acidental e a duplicação verdadeira da Clean Architecture? É isso que estamos falando aqui. Tudo o que a gente está pensando em relação a Use Case, nós vamos pensar sempre no Input e output. Ou seja, o input vai trazer informações que nós vamos receber na nossa aplicação e o nosso output vai fazer o retorno dessa informação. Tanto esse input quanto esse output navegam entre camadas da aplicação. 

 

Vamos imaginar que eu estou em um controller e quero executar um Use Case. Então, vou passar o input para esse Use Case e o Use Case vai retornar um output. Mas, acredito que a grande questão que você tem que levar em consideração é que o meu controller não tem que saber como o meu Use Case trata essas informações. O meu controller não tem que saber que o meu Use Case chama a minha entidade e o meu Use Case, não tem que saber como o controller faz a response para o usuário final. E é por conta disso, que precisamos de objetos para nos ajudar a fazer esse caminho entre essas camadas. E é nesse momento que vamos trabalhar com DTOs. Assim, o que eu vou fazer é criar um arquivo chamado find.customer.DTO.TS. Esse arquivo, no final das contas, vai definir como vamos dar entrada nos dados no nosso Use Case, e como o Use Case tem que retornar para a camada que chamou ele. Portanto, eu vou criar aqui nesse caso, uma interface, vou dar um export, interface, input, find. customer DTO, onde tenho uma string, porque eu quero buscar um cliente, e como eu busco? Vou passar um ID e aí vou ter o retorno do meu cliente. Percebam, eu não estou passando aqueles objetos com new client, com a minha entidade, nada disso, eu estou passando um objeto puro apenas para definir um contrato.

 

E a mesma coisa vou fazer com o output, interface output, customer DTO, vamos ver se o meu autopilot me ajuda, então, vou ter o name, eu vou ter o e-mail, não tem aqui, então o address, e no address eu tenho street, tem o city number, state, zip code e eu tenho na realidade aqui é um number e agora eu fecho aqui. Eu estou apenas definindo um contrato, estou falando que o meu output vai ser nesse formato, eu não vou retornar o meu objeto. Não vou retornar o meu customer para o meu controller, o meu controller não tem que saber que existe um objeto, uma entidade customer no meio da minha aplicação. Lembra que a gente fala de limites arquiteturais, então, o DTO nesse momento vai nos ajudar a navegar por esses limites sem gerar nível de responsabilidade para ninguém. Por isso que temos um objeto oco, sem comportamento, beleza? No próximo vídeo vamos criar o nosso Use Case, para que a gente consiga entender como é que as coisas vão funcionar. Então vamos nessa.

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai começar a colocar a mão na massa, legal? Então o que que acontece, o que que a gente vai fazer aqui nesse momento? A gente vai adicionar mais uma camada aqui na aplicação, tá? Então dentro dessa pasta src, eu vou criar uma camada aqui chamada de use case, legal? Essa camada de use case, no final das contas, o que que ela vai fazer no final das contas? Ela vai nos ajudar a conseguir, a colocarmos a intenção do nosso projeto, ou seja, um usuário, ele quer, por exemplo, buscar um cliente, tá? Então eu vou ter um use case de find, ou seja, find customer, por que que eu estou dizendo isso?

**[00:47]** Porque é uma intenção do usuário, é algo realizado por alguém. Esse usuário pode ser tanto um robô, uma API que vai chamar, ou como pode ser uma pessoa que vai interagir através de um webserver, que vai interagir via gRPC, né? Então não importa o meio que essa pessoa vai chegar, o que eu quero nesse momento aqui, eu não quero me preocupar nesse momento com webserver, eu não quero me preocupar nesse momento com nada disso, eu quero me preocupar com o que vai fazer com que tudo isso acabe funcionando, legal? Então aqui o que que eu vou fazer? Eu vou criar uma pastinha aqui chamada de customer, legal? E nessa minha pasta de customer é onde eu vou ter todos os dados do use case.

**[01:33]** Então o que que acontece? Aqui eu vou ter o meu use case de customer, agora o que que o meu customer vai fazer? Vou imaginar que eu quero buscar alguma coisa no meu customer, eu quero buscar um cliente, então eu vou criar aqui uma pasta chamada find, então se você perceber, eu vou criar uma pasta para cada use case. Eu não quero misturar, porque cada use case tem um propósito diferente, eventualmente eles podem ser até similares, mas a grande sacada aqui é que eles são isolados, eles têm propósitos diferentes, mesmo que o código seja similar, mesmo que a gente tenha aquela vontade de refatorar esse código e utilizar apenas um, lembra aquela história da duplicação acidental e a duplicação verdadeira da Clean Architecture?

**[02:27]** É isso que a gente está falando aqui, legal? Então o que que acontece galera? Tudo que a gente está pensando em relação a use case, a gente vai pensar sempre no que? Input, output, ou seja, a input vai trazer informações que nós vamos receber na nossa aplicação e o nosso output, o que que ele vai fazer? É o retorno dessa informação. Agora o que que acontece, tanto esse input quanto esse output, eles navegam entre camadas da aplicação, então vamos imaginar que eu estou num controller e eu quero executar um use case, então eu vou passar um input para esse use case e o use case vai retornar um output, mas eu acho que a grande questão aqui que você tem que levar em consideração é que o meu controller não tem que saber como que o meu use case trata essas informações, o meu controller não tem que saber que o meu use case chama a minha entidade, o meu use case não tem que saber como que o controller faz a response para o usuário final, e é por contar disso que a gente precisa de objetos para nos ajudar a fazer esse caminho entre essas camadas, e é nesse momento que a gente vai trabalhar com o que?

**[03:48]** Com DTOs, então o que que eu vou fazer aqui? Eu vou criar um arquivo chamado aqui pra gente, olha só, find.customer.dto.ts, esse arquivo aqui no final das contas ele vai definir como que a gente vai dar entrada nos dados no nosso use case e como que o use case tem que retornar para a camada que chamou ele. Então o que que eu vou fazer? Eu vou criar aqui nesse caso uma interface, então eu vou dar aqui um export interface input find.customer.dto, onde eu tenho uma string, por que?

**[04:40]** Porque eu quero buscar um cliente, como que eu busco? Eu vou passar um id, e aí eu vou ter o retorno do meu cliente, perceba galera, eu não tô passando objeto, aqueles objetos com new client, com a minha entidade, nada disso, eu tô passando um objeto puro apenas para definir um contrato aqui, e a mesma coisa eu vou fazer com o output interface output customer.dto, vamos ver se o meu autopilot me ajuda, então eu vou ter o name, eu vou ter o e-mail, não tem aqui, então é o address, e no address eu tenho street, eu tenho city, number, state e zip code, e eu tenho na realidade aqui é um number, do tipo number aqui pra gente, legal?

**[05:29]** E agora esse cara eu fecho aqui, então galera no final das contas, opa, então galera no final das contas, o que que eu tô fazendo aqui? Eu estou apenas definindo um contrato, eu tô falando o que? Que o meu output vai ser nesse formato, eu não vou retornar o meu objeto, eu não vou retornar o meu customer para o meu controller, o meu controller ele não tem que saber que existe um objeto, uma entidade customer no meio da minha aplicação, lembra que a gente fala de limites arquiteturais? Então o DTO nesse momento ele vai nos ajudar a gente navegar por esses limites, sem gerar nível de responsabilidade para ninguém, por isso que a gente tem um objeto sem comportamento aqui pra gente, beleza?

**[06:24]** No próximo vídeo o que que a gente vai fazer? A gente vai criar o nosso use case para que a gente consiga entender como é que as coisas vão funcionar, beleza? Então vamos nessa!

---

← [Relembrando projeto](../m03-iniciando-com-use-cases/f322-m03-a01-relembrando-projeto.md) · [Testando criação para o primeiro usecase](../m03-iniciando-com-use-cases/f322-m03-a03-testando-criacao-para-o-primeiro-usecase.md) →
