---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Criando suas próprias Actions"
aula: 3
titulo: "Estrutura de uma Action"
duracao: "08:31"
status: transcrita
conteudo_id: 962
video_id: "6a7855ef-fd0c-4ca6-8327-416392689fb3"
temas: []
---

# Estrutura de uma Action

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Criando suas próprias Actions](dp07-m17-criando-suas-proprias-actions.md)

← [Introdução](../m17-criando-suas-proprias-actions/dp07-m17-a02-introducao.md) · [Estrutura de uma Action](../m17-criando-suas-proprias-actions/dp07-m17-a04-estrutura-de-uma-action.md) →

## Transcrição

**[00:00]** Vamos lá, mas antes da gente começar a criar as nossas actions, utilizando os três tipos diferentes de actions, é importante você entender de forma bem clara o que é exatamente a action, como é que é a estrutura para se criar uma action de uma forma geral e o que faz realmente a identificação de uma action. Você identificar lá no marketplace essas actions e como utilizar da maneira correta. Como eu já disse antes, em outros capítulos, no início do nosso curso, uma action nada mais é do que um bloco de código que executa uma tarefa de forma encapsulada no GitHub Actions e que na verdade eu utilizo o formato eml para chamar essa Action passando os parâmetros da maneira correta então uma Action nada mais é do que um repositório que tem um código que vai executar uma ação e eu utilizo um arquivo chamado action.eml para poder declarar que aquele repositório é uma action. Então, para ficar mais claro para você, vamos ver aqui no próprio marketplace do GitHub Actions um exemplo de action que a gente já utilizou algumas vezes o check out o check out é aquela action que vai baixar o código de um repositório quando você não passa parâmetro nenhum ele pega do próprio repositório que está sendo executado ali o workflow e você pode passar ali também outro repositório certo aqui eu tenho

**[01:41]** toda a documentação que nada mais é do que o readme daquele repositório, aqui explicando todos os parâmetros que podem ser utilizados. Isso aqui é basicamente documentação com vários exemplos. Mas subindo aqui na página, eu consigo ver aqui no link pra quê? Pro repositório desse projeto, inclusive ele me dá aqui algumas informações, quantas issues tem abertos, quantos pull requests tem ali pra ser aprovado e tudo mais. Então se a gente entrar aqui no repositório, aqui ó, você consegue ver exatamente o que que tem nessa Action Action Checkout e se você olhar aqui ó eu tenho um src que é onde eu tenho o código dessa Action que nada mais é do que arquivo TS para quem não conhece TS é o TypeScript é um super set em cima de JavaScript onde você consegue adicionar alguns recursos, trabalhar de forma tipada com o JavaScript.

**[02:46]** Mas no final aqui das contas, ele vai executar, na verdade, JavaScript. Que está até aqui, ó. Eu tenho aqui, ó, o JavaScript que ele vai executar aqui, certo? Então, basicamente, dá para ver que a Action é um repositório que tem um código que vai ser executado. E aqui eu tenho, justamente, o Action IEMO, onde eu tenho todos os metadados, todas as informações necessárias para identificar que aquele repositório que tem aquele código é, na verdade, uma Action que pode ser utilizada em diversos projetos e aqui eu tenho os parâmetros que eu posso passar que tem diversos parâmetros que eu posso utilizar certo mas eu quero mostrar aqui uma estrutura básica para ficar mais claro do que vendo é aqui no projeto então eu vou abrir aqui um vs code eu vou pegar aqui uma estrutura básica para você verificar eu vou abrir aqui um VS Code e eu vou pegar aqui uma estrutura básica para você verificar.

**[03:48]** Eu vou criar aqui um arquivo action.yml, certo? E vou colar aqui. Então, basicamente, para você utilizar uma action, você vai declarar o nome daquela action, qual é o nome dessa action, a descrição dessa action, o autor, quem fez essa action. Vai declarar os inputs, quais são as entradas que aquela action vai receber e vai colocar aqui as informações, descrição, valor padrão, se ele é required ou não, se ele é obrigatório ou não. Muito parecido com os inputs que a gente já trabalhou aqui e também você vai ter a declaração dos outputs quais são os retornos que aquela action pode trazer para mim e aqui ó esse runs é onde vai ser diferenciado aqui em relação a os tipos de actions que a gente pode criar. Lembra que eu falei no vídeo anterior que eu posso utilizar Composite Actions, posso utilizar JavaScript e também Docker? Então esse cara aqui, esse runs, ele vai ser diferente dependendo da forma que você vai criar a sua action. A gente vai ver aqui a estrutura inicial de cada tipo de action que a gente vai criar e você vai ver que o runs vai mudar.

**[05:11]** E aqui embaixo, esse cara não é obrigatório, mas se você quiser publicar ele no marketplace, você precisa colocar para ter mais informações, eu recomendo que você utilize, que é o branding. O que você vai utilizar ali para como se fosse um registro de marca né como é que você vai apresentar essa action no Marketplace aí você vai colocar aqui a cor padrão e também o ícone que vai ser utilizado ali na sua action certo então aqui eu vou mostrar para você também a documentação, né? Para você criar essa estrutura de metadados do GitHub Actions, para você declarar aqui a sua Action. E tem aqui, ó, justamente o nome, o autor. Inclusive, o autor é opcional, mas eu recomendo muito que você utilize ele.

**[06:01]** Tem aqui os inputs, a estrutura de input que você pode utilizar tem tudo aqui descrito passo a passo inclusive aqui ó como criar com JavaScript como criar com composite actions como utilizar o docker containers isso aqui é vai ajudar bastante para você consultar ali a sintaxe mas a gente vai ver tudo aqui nesse nessas três formas de criação, pode ficar tranquilo aí em relação a isso, certo? Na parte de branding você vê aqui justamente os inputs que você pode colocar, quais são as opções de cor que você pode utilizar e aqui os tipos de ícone, então aqui você tem uma lista de quais ícones você pode utilizar e aí você vai pegar o nome e imputar aqui na estrutura de YAML como tem aqui no exemplo aqui no caso estou utilizando o ícone archive se a gente procurar aqui o archive é justamente esse carinha aqui é esse ícone que eu estou utilizando nesse momento beleza então só pra ficar claro esse vídeo aqui tem o objetivo para você entender qual é a estrutura de uma action que você vai ter aqui publicado no marketplace, que na verdade ele é um repositório, que tem ali uma base de código que vai ser executada e que você precisa ter aqui o action.yml.

**[07:25]** Ele é fundamental, ele é básico se você quer declarar a sua action. Sem esse cara, você não consegue, ou melhor, o GitHub Actions não entende que você está declarando uma action e você não vai conseguir invocar esse cara. Então, é importante você ter aqui a action seguindo aqui é toda essa estrutura então é importante você consultar a documentação e claro navega também no marketplace aqui entra no marketplace do github actions e vai nos repositórios das actions que você mais utiliza dá uma olhada analisa o código ver como como é que funciona para você cada vez mais se desenvolver nessa disciplina aqui, nesse tópico do GitHub Actions, que é a customização de actions.

**[08:16]** Mas agora que você entendeu como é que é feita a estrutura, vamos fazer na prática a criação de três actions das três formas diferentes a criação de três actions das três formas diferentes de criação utilizando composite containers e javascript

---

← [Introdução](../m17-criando-suas-proprias-actions/dp07-m17-a02-introducao.md) · [Estrutura de uma Action](../m17-criando-suas-proprias-actions/dp07-m17-a04-estrutura-de-uma-action.md) →
