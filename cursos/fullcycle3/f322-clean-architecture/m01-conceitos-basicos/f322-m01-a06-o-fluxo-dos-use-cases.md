---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Conceitos básicos"
aula: 6
titulo: "O fluxo dos Use Cases"
duracao: "06:13"
status: transcrita
conteudo_id: 7894
video_id: "0629e54c-bea3-47aa-9249-b81b36a302ba"
temas: []
---

# O fluxo dos Use Cases

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Conceitos básicos](f322-m01-conceitos-basicos.md)

← [Use Cases](../m01-conceitos-basicos/f322-m01-a05-use-cases.md) · [Limites arquiteturais](../m01-conceitos-basicos/f322-m01-a07-limites-arquiteturais.md) →

## Transcrição revisada pela plataforma

Bom pessoal, ainda falando sobre use cases, uma das formas mais claras de resumi-lo no final do dia é que o Use Case representa uma intenção, mas uma intenção muitas vezes pode soar algo um pouco estranho. Por exemplo: criar uma categoria pode parecer algo muito simples, é pegar um dado e gravar em um banco de dados. Mas, sabe aquelas operações que muitas vezes queremos ver automatizadas? Porque no final do dia, o software é uma forma de automatizarmos tarefas para facilitar a nossa vida. Então, o que acontece? O Use Case é exatamente a concretização dessa automatização. 

Obviamente, para que essa automação aconteça, precisamos ter regras de negócio estabelecidas, porque ela vai precisar utilizar regras de negócio. Mas o fluxo, a orquestração, a ordem em que as coisas vão acontecer, sempre serão representadas através de um caso de uso. Eu peguei até uma imagem do próprio livro do Clean Architecture e nessa imagem ele dá um exemplo. O que eu preciso fazer, quais as informações que a gente precisa para conseguir fazer o empréstimo? 

Portanto, a primeira coisa que eu tenho que fazer é o seguinte: Eu preciso validar, aceitar e validar o nome, tenho que validar o endereço, tenho que pegar o credit score da pessoa, se o credit score for menor que 500, eu vou negar, entendeu? Se não, eu vou criar o cliente e ativar. No final das contas é o processo de uma estimativa do empréstimo para uma pessoa. Assim, olha só que interessante, perceba que eu estou fazendo aqui nesse momento um fluxo de operação. 

Por exemplo: lá no meu domínio, nas minhas regras de negócio, eu vou ter a operação de validar o nome, na minha regra de negócio eu vou ter a opção de validar os endereços de social, etc. Porém, o que acontece? Lá eu tenho o componente, a chamada isolada; aqui eu faço múltiplas chamadas, múltiplos passos para fazer algum sentido, para representar uma intenção do software. O orquestrador do fluxo do que vai acontecer na aplicação, no final das contas, é o nosso caso de uso. Então, verificar se o credit score é 500 ativo, o que significa? Provavelmente eu vou fazer o seguinte: eu vou ativar, passo o valor 500, ele vai aprovar ou não. É uma regra de negócio que está sendo chamada a partir de um Use Case. Verificar o credit score, como ele pegará os dados do credit score? Vai consultar o banco de dados, mas o meu Use Case vai acessar direto o banco de dados? Não, ele vai chamar uma abstração, que, por exemplo, é um repositório onde ele verifica o credit score, credit score by user, daí ele pega o credit score e faz essa validação. 

Então, perceba que o Use Case no dia a dia, na prática, é o que irá fazer o fluxo das coisas acontecer, ele é o processo de automação. As regras de negócio é o que valida, as regras de negócio é o que coloca a regra do jogo. Mas o que acessa essas regras de negócio e gera um fluxo lógico de acordo com o que a empresa precisa é o Use Case. E por isso que o Use Case é tão importante? Porque ele vai ditar qual é a automação, qual a intenção do seu software e o que ele vai fazer. As regras do jogo ficam ali, vamos entender, inclusive, que essa camada onde guardamos as regras de negócio, são chamadas de entidades. O conceito dela é um pouquinho diferente do DDD, mas o grande ponto ali que eu quero que você entenda é que as regras são uma coisa, o caso de uso fluxo é outra. Se a gente fosse pensar e tentar fazer alguma referência disso com Domain Driven Design pensando em camadas, eu diria que essa seria uma camada de aplicação. Porque ela diz para mim como a aplicação deve trabalhar, ela não diz para mim quais são as regras da aplicação. Porque quem vai dizer e vai me ditar as regras no final das contas, vai ser o nosso domínio, vai ser as nossas entidades, vai ser as nossas Enterprise Business Rules. Então é isso que eu preciso que você entenda quando estamos falando dos nossos Use Cases.

## Transcrição

**[00:00]** Bom pessoal, seguinte, ainda falando também sobre use cases, uma das formas mais claras de resumir um use case no final do dia, eu falei para você que o use case representa uma intenção, mas uma intenção muitas vezes pode soar algo um pouco estranho, por exemplo, criar uma categoria, pode parecer algo muito simples, é pegar um dado e gravar um banco de dados, mas sabe aquelas operações que muitas vezes a gente quer ver automatizadas? Porque no final do dia a software é uma forma de a gente automatizar tarefas para facilitar a nossa vida, então o que acontece, o use case é exatamente a concretização dessa automatização, obviamente para que essa automação aconteça a gente precisa ter regras de negócio estabelecidas, porque ela vai precisar utilizar regras de negócio, mas o fluxo, a orquestração, a ordem em que as coisas vão acontecer, elas sempre serão representadas através de um caso de uso.

**[01:26]** Então aqui eu peguei até uma imagem do próprio livro do Clean Architecture, e nessa imagem aqui ele dá um exemplo, olha só, o que eu preciso fazer para as informações que a gente precisa fazer para conseguir fazer um empréstimo? Então a primeira coisa que eu tenho que fazer, eu preciso validar, ali aceitar e validar o nome, eu tenho que validar o endereço, eu tenho que pegar o credit score da pessoa, se o credit score for menor que 500 eu vou falar, vai ser o seguinte, olha, eu vou negar, entendeu? E se não eu vou criar o cliente e ativar no final das pontas o processo de uma estimativa do empréstimo ali para uma pessoa.

**[02:18]** Então olha só que interessante, perceba que eu estou fazendo aqui nesse momento, é um fluxo de operação. Por exemplo, lá no meu domínio, lá nas minhas regras de negócio, eu vou ter a operação de validar nome, na minha regra de negócio eu vou ter a opção de validar os endereços e social e etc. Porém, o que acontece, lá eu tenho o componente, a chamada isolada, aqui eu faço múltiplas chamadas, múltiplos passos para fazer algum sentido, para representar uma intenção do software, legal?

**[03:12]** Olha só que interessante, então o orquestrador do fluxo, do que vai acontecer na aplicação, isso aí no final das contas é o nosso caso de uso. Então verificar se o crédito score é 500, ativo, então o que significa, provavelmente eu vou fazer o seguinte, eu vou ativar passo valor 500, ele vai aprovar ou não, é uma regra de negócio que está sendo chamada a partir de um use case ali, verificar o crédito score, como que ele vai pegar os dados do crédito score? Vai consultar o banco de dados, mas o meu use case ele vai acessar direto o banco de dados? Não, ele vai chamar o que?

**[03:59]** Uma abstração, uma abstração, por exemplo, um repositório onde ele verifica o crédito score, get credit score by user, e daí ele pega o crédito score, e daí ele faz essa validação. Então perceba que o use case, no dia a dia, na prática, é o que vai fazer o fluxo das coisas acontecerem, ele é o processo de automação, as regras de negócio é o que valida, as regras de negócio é o que coloca a regra do jogo, mas o que acessa essas regras de negócio, e gera um fluxo lógico, de acordo com o que a empresa precisa, é o use case, e por isso que o use case ele é tão importante, porque ele vai ditar qual é a automação, qual é a intenção do seu software, do que ele vai fazer, as regras do jogo ficam ali, a gente vai entender inclusive que essa camada onde a gente guarda essas regras de negócio elas são chamadas de entidades, o conceito dela é um pouquinho diferente do DDD, mas o grande ponto ali que eu quero que você entenda, é que as regras são uma coisa, o caso de uso fluxo é outra, se a gente fosse pensar e tentar fazer alguma referência disso com o Domain Driven Design, pensando em camadas, eu diria que essa seria uma camada de aplicação, porque ela diz pra mim como a aplicação ela deve trabalhar, ela não

**[05:45]** diz pra mim quais são as regras da aplicação, porque quem vai dizer e vai ditar as regras pra mim, no final das contas vai ser o nosso domínio, vai ser as nossas entidades, vai ser as nossas Enterprise Business Roles, beleza? Então é isso que eu preciso que você entenda pra gente pensar quando a gente está falando dos nossos Use Cases.

---

← [Use Cases](../m01-conceitos-basicos/f322-m01-a05-use-cases.md) · [Limites arquiteturais](../m01-conceitos-basicos/f322-m01-a07-limites-arquiteturais.md) →
