---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Validações vs Acoplamento"
aula: 3
titulo: "Criando factory para validação"
duracao: "06:07"
status: transcrita
conteudo_id: 8095
video_id: "9382c972-1539-40c8-a56a-c4385fd6143c"
temas: []
---

# Criando factory para validação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Validações vs Acoplamento](f322-m06-validacoes-vs-acoplamento.md)

← [Implementando validação](../m06-validacoes-vs-acoplamento/f322-m06-a02-implementando-validacao.md) · [Validando Product](../m06-validacoes-vs-acoplamento/f322-m06-a04-validando-product.md) →

## Transcrição revisada pela plataforma

Eu falei para você que eu não quero que o meu customer fique sabendo do meu yup, e eu estou certo na minha opinião, porque ele não precisa saber, ele precisa saber que eu estou validando, utilizando uma determinada interface. Mas, eu também não quero ter o trabalho de ficar injetando mais coisas aqui. Então, irei fazer algo bem simples, mas que pode ser uma ideia que pode te ajudar. Eu vou chegar no meu customer e eu tenho aqui, uma pasta chamada de factory, nessa factory, eu vou criar um customer.validator.factory.ts. E agora, nessa factory, vou fazer assim: export default class CustomerValidatorFactory e aqui eu vou dar um static creator, mas esse static creator eu vou dar um validator Interface que vai receber um. customer aqui dentro. E o por que eu estou dizendo isso? Porque agora eu recebendo esse aqui e podendo retornar essa interface, eu consigo implementar um monte de outros tipos de validators com outra biblioteca e para eu retornar vai ficar muito mais fácil. Agora, eu vou retornar um CustomerYupValidator e estou feliz e contente. 

 

Então, olha só que interessante que acabou ficando, estou criando uma factory e essa factory vai ser responsável por retornar um validator para mim. Para ela retornar um validator, ela tem que retornar um validator interface que tenha o T da minha generic e o nosso yup pode fazer isso. Vamos imaginar que amanhã eu quero trocar o yup por um outro validator, eu posso, eu só troco esse aqui e eu estou mais feliz, conforme eu tenho isso, o que posso fazer agora nessa situação? Eu posso chegar no meu customer agora e matar esse validate, porque eu não vou precisar mais dele. Então, eu vou fazer o seguinte: CustomerValidateFactory.create.validate this, ou seja, eu estou passando this porque é a minha entidade, é o meu customer que eu estou passando e ele vai pegar os cantos e vai fazer aquela validação. Assim, no final das contas, troquei completamente a minha validação que estava aqui, estou retornando uma factory e que está tudo bem, não tem problema eu passar uma factory direto porque está dentro do meu domínio e há o acoplamento que eu tenho agora, ele está reduzido a minha factory, então, essa é uma forma de que aqui nesse momento, o meu customer não tem nem ideia que quem está validando para mim é o yup. O que ele sabe na realidade, é que tem algo que vai validar para a gente e eu não mudo nada no restante, porque o yup está adicionando as coisas no meu notification. 

 

E agora para garantir que não está dando errado, eu vou no teste do meu customer e vou rodar os testes para ver se eu não quebrei nada, se eu quebrei, a gente tenta ver o que eu fiz. Mas, tudo passou e estou validando perfeitamente, como eu estava validando antes, mas de uma forma, vamos dizer, mais elegante, de uma forma agora aqui mais contida, através da minha factory que gera esse meu yup validator. Se eu precisar mudar ou fazer qualquer coisa, eu trabalho aqui, se eu quiser criar, usar, trocar de validator, amanhã eu troco, crio um outro e mudo na minha factory. Se eu quiser fazer uma intercambiação de validators eu consigo trabalhar. E uma coisa que você deve estar pensando também é o seguinte: a Wesley, e o endereço, você não está validando endereço? Como é que funciona essa história? Se eu chegar aqui no endereço, como é que eu valido? O mesmo esquema, eu posso aplicar a minha validação do meu endereço e vai estar tudo certo, não tem problema. Mas, o meu próprio value object é responsável por se auto validar, então, eu não tenho problema nenhum. Eu posso criar uma factory aqui para validar o meu endereço. Vou estar feliz e contente e está tudo bem. Maravilha? Demos mais um passo que, na minha opinião, é extremamente importante, porque gera na realidade essa dificuldade do pessoal entender como conseguimos trabalhar. Um grande abraço para você, tudo de bom e até o nosso próximo vídeo.

## Transcrição

**[00:00]** Bom pessoal, o seguinte, eu falei pra você que eu não quero que o meu customer fique sabendo do meu IAP aqui, tá? E eu tô certo na minha opinião, por quê? Porque ele não precisa saber, ele precisa saber que eu tô validando um cara utilizando uma determinada interface, mas eu também não quero ter o trabalho de ficar injetando mais coisas aqui. Então o que eu vou fazer, galera? Eu vou fazer uma parada bem simples, mas que pode ser uma ideia que pode te ajudar. Então olha só que interessante. Eu vou chegar aqui no meu customer e eu tenho aqui uma pasta chamada de factories, né? Então nessa factory eu vou criar um customer.validator.factory.ts, legal?

**[00:55]** E agora, nessa factory, o que que eu vou fazer? Eu vou fazer assim ó, export default class customer.validator.factory, e aqui, adivinha o que eu vou fazer? Eu vou fazer isso aqui, olha, um copilot é demais. Eu vou dar um static creator, mas aqui, esse static creator aqui, eu vou dar um validator interface, que vai receber um customer aqui dentro. Cadê o nosso customer, customer aqui dentro. E o porquê que eu tô dizendo isso, tá? Porque agora, eu recebendo esse cara aqui, eu podendo retornar essa interface, eu consigo implementar um monte de outros tipos de validators com outra biblioteca e pra eu retornar, aqui vai ficar muito mais fácil.

**[01:54]** Agora eu vou retornar um customer.validator, customer, como que eu chamei, customer.validator aqui pra mim, e eu tô feliz e contente. Então olha só, galera, que interessante que acabou ficando essa parada. Eu agora tô criando uma factory, e essa factory, ela vai ser responsável por retornar um validator pra mim. Pra ela retornar um validator, ela tem que retornar um validator interface, que tenha aqui na UT, na minha generic. E o nosso IAP é um cara que pode fazer isso. Vamos imaginar que amanhã eu quero trocar o IAP pra um outro cara de validator. Eu posso. Então eu troco esse cara aqui e eu tô mais feliz.

**[02:42]** Conforme eu tenho isso, o que eu posso fazer agora nessa situação? Eu posso chegar no meu customer agora aqui, matar esse validate, porque eu não vou precisar mais dele, e agora o que eu vou fazer? Eu vou fazer o seguinte, customer.validateFactory.create.validatedis, ou seja, eu tô passando o dis por quê? Por que que eu tô passando o dis? Porque o dis é a minha entidade, é o meu customer que eu tô passando, e ele vai pegar os campos daí e vai fazer aquela validação. Então o que eu fiz no final das contas?

**[03:28]** Eu troquei completamente a minha validação que estava aqui, tô retornando aqui uma factory e tá tudo bem, não tem problema eu passar uma factory direto, porque tá dentro do meu domínio, e o acoplamento que eu tenho agora, ele está reduzido à minha factory. Então essa é uma forma de que aqui nesse momento agora, o meu customer não tem nem ideia que quem tá validando pra mim é o IAP, o que ele sabe na realidade é que tem um cara que vai validar os nossos caras aqui pra gente. E eu não mudo nada no restante, porque o IAP ele tá adicionando as coisas no meu notification aqui pra mim. E agora, pra garantir que a parada não tá dando ruim, eu vou no meu teste do meu customer, e eu vou rodar os testes pra ver se eu não quebrei nada.

**[04:24]** Se eu quebrei, a gente tenta ver o que eu fiz. Mas tudo passou, e eu estou validando perfeitamente, que nem eu estava validando antes, mas de uma forma, vamos dizer, mais elegante, de uma forma agora mais contida, através da minha factory, que gera esse meu IAP validator. Se eu precisar mudar ou fazer qualquer coisa, eu trabalho aqui. Se eu quiser trocar de validator amanhã, eu troco, crio um outro e mudo na minha factory. Se eu quiser fazer uma intercambiação de validators, eu consigo trabalhar. E uma coisa que você deve estar pensando também aqui, é o seguinte, Wesley, e o endereço?

**[05:11]** Você não tá validando endereço, né safadinho? Como é que funciona essa história? Se eu chegar aqui no endereço, como é que eu valido? Mesmo esquema, eu posso aplicar a minha validação do meu endereço aqui, e vai estar tudo certo. Não tem problema. Mas, o que que acontece? O meu próprio velho object, ele é responsável por se auto-validar, então eu não tenho problema nenhum. Eu posso criar uma factory aqui pra validar o meu endereço, vou estar feliz e contente, e tá tudo bem. Maravilha, galera! Então, demos mais um passo, que na minha opinião, ele é extremamente importante, porque ele gera, na realidade, essa dificuldade do pessoal sacar como que a gente consegue trabalhar.

**[06:01]** Maravilha! Um grande abraço pra você, tudo de bom, e até o nosso próximo vídeo.

---

← [Implementando validação](../m06-validacoes-vs-acoplamento/f322-m06-a02-implementando-validacao.md) · [Validando Product](../m06-validacoes-vs-acoplamento/f322-m06-a04-validando-product.md) →
