---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 3
titulo: "Testando criação para o primeiro usecase"
duracao: "09:25"
status: transcrita
conteudo_id: 7967
video_id: "dfd670b0-0b1a-41de-b2bb-54b491b95468"
temas: []
---

# Testando criação para o primeiro usecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Criando nosso primeiro DTO](../m03-iniciando-com-use-cases/f322-m03-a02-criando-nosso-primeiro-dto.md) · [Entendendo problemas com testes de integração](../m03-iniciando-com-use-cases/f322-m03-a04-entendendo-problemas-com-testes-de-integracao.md) →

## Transcrição revisada pela plataforma

Bom pessoal, agora que já temos o nosso primeiro DTO, nós vamos, no final das contas, começar a desenvolver o nosso Use Case. A melhor forma para começarmos a desenvolver algo é com testes, os testes nos ajudam a guiar o que estamos querendo fazer. Então, eu vou criar um arquivo, esse arquivo vou chamar de find.costumer.spec.ts e esse nosso find, basicamente é o que vai nos ajudar. O que eu vou fazer aqui é criar o meu describe e eu vou colocar test find customer use case, onde aqui, terei algo que vai me ajudar muito. Como já tenho um repositório, o que eu vou fazer? Utilizarei o sequelize e etc, como já fizemos antes, porque vamos precisar do nosso repositório para a gente conseguir trabalhar. Então, o que eu vou fazer? Eu já tenho isso que nos ajuda, estou copiando de uma implementação de teste que já tem na nossa aplicação. Eu vou em sequelize, o nosso customer model é esse aqui. Já tenho essas minhas configurações e agora começarei a trabalhar com o meu Use Case.

 

Portanto, o que farei aqui? Eu vou colocar it should find a customer, essa busca é async. Agora, para fazer a busca, eu sei que vou ter que ter o meu repositório comigo. Então, o que eu vou fazer? Eu vou fazer o seguinte: const customer repository = new costumer repository, chamando direto aqui minha infraestrutura. E agora eu vou precisar, no final das contas, criar algo para eu conseguir fazer a busca, assim eu vou criar um const customer. Eu vou até fazer o seguinte para ficar um pouco mais fácil aqui, await customer repository create e esse create eu vou ter um input. Então, vou pegar um input aqui para ficar um pouco mais fácil. Eu vou colocar const input = vou colocar aqui nosso ID, e o name. Na realidade, vamos fazer o seguinte, vai ficar mais fácil. Eu vou colocar customer = new. customer. Vai ficar melhor assim, 123 John Doe. Então, eu vou criar aqui o meu address = a new e vou ter esses dados aqui, que é o number, aqui é a city e o zip code.

 

E agora eu vou ter o customer set address, que no nosso caso é change address. Change address para a gente, e agora sim, tenho o meu customer repository, e aqui eu vou dar um create, onde vou passar o meu customer. Agora, eu vou ter isso criado aqui e já sei todas as propriedades dele também, então, é isso aqui que nos importa nesse momento. Agora eu preciso ter o nosso Use Case. O que o Use Case vai fazer? Ele vai receber um input e vai retornar um output para gente, isso que é importante. Portanto, qual é o input que ele vai dar aqui para gente? Esse input vai passar o id 123, exatamente o que aprendemos aqui. E qual vai ser o nosso Use Case no final das contas? O meu Use Case vai ser um output, ele vai retornar um output e esse output vai ser o seguinte: eu vou chamar um new find customer use case, aqui eu preciso passar o meu repositório, que é o meu customer repository e eu vou dar o meu input. Somente para ficar um pouco mais fácil aqui para a gente entender, farei o seguinte: aqui em cima, eu vou definir o meu Use Case, para ficar um pouco mais fácil, eu vou colocar assim: const use case = new find customer use case e aqui eu vou colocar use case execute. Logo, esse aqui, basicamente é o que eu vou fazer, e qual é o meu resultado final, no meu ponto? O meu resultado final é que esse output seja nesse padrão, perceba que não quero retornar aqui nesse momento, nada de um objeto de cliente, a nossa entidade cliente. Eu quero retornar esse tipo de objeto aqui para mim. Então, o que eu vou fazer? Eu vou definir como vai ser o meu output, como eu quero meu output? Eu vou colocar assim: eu vou chamar de output = e o meu objeto de resultado eu vou querer 123 com nome John, com o address desse jeito, com a street, com city, com o number, com o zip code nesse formato, é basicamente isso que eu vou querer, e aqui vamos chamar de result. 

 

Olha só que interessante, estou falando que o resultado dele, recebendo esse input, tem que ser igual a esse output para mim. Portanto, o que farei no final das contas é dar um expect. O que eu preciso fazer agora é implementar isso aqui, porque é ele que vai gerar esse resultado. No próximo vídeo vamos implementar este Use Case e esse Use Case vai nos ajudar bastante, porque ele vai moldar para a gente o nosso primeiro conceito input, output, baseado em DTO. Perceba, não estamos trabalhando com objeto de cliente, uma entidade cliente, uma entidade customer, estamos recebendo um objeto. Então, o nosso DTO vai ser obrigado a retornar para a gente exatamente nesse formato, porque se esse formato retornar lá para o meu controller, o meu controller vai conseguir se virar. Então vamos nessa, até nosso próximo vídeo.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já tem o nosso primeiro DTO, a gente vai, no final das contas, começar a desenvolver o nosso use case. A melhor forma para a gente começar a desenvolver algo é com testes. Os testes nos ajudam a guiar o que a gente está querendo fazer. Então o que eu vou fazer aqui? Eu vou criar um arquivo. Meu arquivo eu vou chamar de find.customer.spec.ts e esse nosso find basicamente é o nosso camarada que vai nos ajudar. Então o que eu vou fazer aqui, galera? Eu vou criar aqui o meu describe e eu vou colocar aqui, teste find customer use case.

**[00:52]** Use case, onde aqui eu vou ter o meu camarada que vai me ajudar pra caramba. Legal? Como eu já tenho um repositório, o que eu vou fazer? Eu vou utilizar o SQLite, etc., como a gente já fez antes, para a gente, porque a gente vai precisar do nosso repositório para a gente conseguir trabalhar. Então o que eu vou fazer? Eu já tenho esse cara aqui que nos ajuda. Estou copiando de uma implementação de teste que já tem aqui na nossa aplicação. Então eu vou SQLite, o nosso customer model é esse cara aqui. Então já tenho essas minhas configurações.

**[01:38]** E agora eu vou começar a trabalhar com o meu use case. Então o que eu vou fazer aqui? Eu vou colocar aqui, it should find a customer. Sendo que essa busca aqui é async, async aqui pra gente. E agora o que eu vou precisar, galera? O que acontece? Para eu fazer a busca no cara, eu sei que eu vou ter que ter o meu repositório aqui comigo. Então o que eu vou fazer? Eu vou fazer o seguinte, const customer repository é igual a new customer repository, chamando direto aqui minha infraestrutura.

**[02:37]** Perfeito. E agora o que eu vou fazer? Eu vou precisar, no final das contas, criar um camarada para eu conseguir fazer a busca. Então eu vou fazer o seguinte, olha só que interessante. Eu vou criar um const customer, eu posso até fazer o seguinte, o customer repository, eu vou até fazer o seguinte, para ficar um pouco mais fácil aqui, await, customer repository create, e esse create aqui eu vou ter um input, né? Então eu vou pegar um input aqui pra gente, para ficar um pouco mais fácil.

**[03:23]** Eu vou colocar const, e aqui input, é igual a, vou colocar aqui nosso id, eu vou colocar a 1, o name, na realidade eu vou fazer o seguinte galera, vai ficar mais fácil, eu vou colocar aqui, customer, é igual a new customer, beleza, vai ficar melhor assim galera. 1, 2, 3, John Doe aqui pra gente. E aí eu vou criar aqui o meu address, const address é igual a new, address aqui pra gente, e eu vou ter esses dados aqui né, que é o number, e aqui é a city né, e o zip code.

**[04:24]** Show de bola galera. E agora eu vou ter aqui, customer set address, que no nosso caso é change address né, change address aqui pra gente, e agora sim galera, eu tenho o meu customer repository, e aqui eu vou dar um create, onde eu vou passar o meu customer aqui, customer, onde eu vou passar esse cara aqui, e tá beleza. Show de bola, agora eu vou ter esse cara criado aqui, e eu já sei todas as propriedades desse cara aqui também, legal?

**[05:09]** Então isso aqui que pra gente importa nesse momento. Agora que eu já tenho um cara, eu preciso ter o nosso use case, tá? O que o use case ele vai fazer? Ele vai receber um input, e ele vai retornar um output pra gente, tá? Então isso que é o importante. Então qual que é o input que esse cara vai dar aqui pra gente? Esse input ele vai passar o id 123, exatamente o que a gente aprendeu aqui, legal? E qual que vai ser o nosso use case no final das contas? O meu use case, ele vai ser um output, ele vai retornar um output, e esse output vai ser o seguinte, eu vou chamar new find customer use case, onde aqui eu preciso passar o meu repositório, que é o meu customer repository, e eu vou dar o meu input, tá?

**[06:15]** Mas pra ficar um pouco mais fácil aqui pra gente entender, eu vou fazer o seguinte, aqui em cima eu vou definir o meu use case, tá? Então vou colocar o seguinte, olha só, só pra ficar um pouco mais fácil aqui pra gente, eu vou colocar assim, const use case é igual a new find customer use case, e aqui eu vou colocar use case execute, legal? Então galera, esse aqui basicamente é o que eu vou fazer, e qual que é o meu resultado final aqui no meu ponto, tá? O meu resultado final é que esse output aqui seja esse cara nesse padrão, tá?

**[07:09]** Eu não quero retornar aqui nesse momento um objeto, um objeto de cliente, o nossa entidade cliente, eu quero retornar esse tipo de objeto aqui pra mim, tá? Então o que eu vou fazer? Eu vou definir aqui pra mim como que vai ser o meu output, como que eu quero o meu output, tá? Então eu vou colocar assim, eu vou chamar de output, é igual, tá? E o meu objeto de resultado, o que que eu vou querer? Eu vou querer esse cara aqui, com o nome John, com o address, desse jeito, com a street, com city, com number, com zip code, tá?

**[07:59]** Nesse formato aqui pra gente, é basicamente, é isso que eu vou querer, e aqui eu vou chamar de result, tá? Então galera, olha só que interessante, eu tô falando que o resultado desse cara recebendo esse input, tem que ser igual a esse output aqui pra mim. Então o que que eu vou fazer no final das contas? Eu vou dar um expect aqui pra mim, tá? Então olha só que interessante galera, tá? O que eu preciso fazer agora é implementar esse cara aqui pra mim, porque esse cara é o que vai gerar esse resultado, legal?

**[08:44]** No próximo vídeo a gente vai implementar esse use case, e esse use case vai nos ajudar bastante, porque ele vai moldar aqui pra gente o nosso primeiro conceito, input, output baseado em DTO, tá? Perceba, a gente não tá trabalhando com um objeto de cliente, uma entidade cliente, uma entidade customer, a gente tá recebendo um objeto, então o nosso DTO vai ser obrigado a retornar pra gente exatamente nesse formato, porque se esse formato eu retornar lá pro meu controller, meu controller ele vai conseguir se virar, maravilha? Então vamos nessa no nosso próximo vídeo.

---

← [Criando nosso primeiro DTO](../m03-iniciando-com-use-cases/f322-m03-a02-criando-nosso-primeiro-dto.md) · [Entendendo problemas com testes de integração](../m03-iniciando-com-use-cases/f322-m03-a04-entendendo-problemas-com-testes-de-integracao.md) →
