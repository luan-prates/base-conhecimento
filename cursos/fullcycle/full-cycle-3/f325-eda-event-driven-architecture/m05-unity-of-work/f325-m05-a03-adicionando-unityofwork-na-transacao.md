---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Unity of Work"
aula: 3
titulo: "Adicionando UnityOfWork na transação"
duracao: "11:43"
status: transcrita
conteudo_id: 10618
video_id: "8fa06e54-b92b-4703-a41c-ae82278a07f1"
temas: []
---

# Adicionando UnityOfWork na transação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Unity of Work](f325-m05-unity-of-work.md)

← [Ajustando o saldo](../m05-unity-of-work/f325-m05-a02-ajustando-o-saldo.md) · [Redefinindo testes](../m05-unity-of-work/f325-m05-a04-redefinindo-testes.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos entender essa parada aqui de Unit of Work aqui no Go, tá? Eu vou pegar uma lib que eu tenho aqui de Unit of Work e vou colocar aqui no nosso package, tá? Deixa eu ver se eu consigo copiar esse camarada, se eu não conseguir copiar... Aqui, Unit of Work vai dentro aqui de packages. Beleza! Legal? Se você olhar aqui, tá escrito UOW, tá? E eu quero mostrar o que esse cara faz aqui. A gente registra todos os repositórios que a gente quer. A gente pode pegar esse repositório e a gente pode executar a ação.

**[00:49]** Se der algum problema na nossa ação, a gente dá um commit ou rollback. É basicamente isso, é bem simples da forma como que a gente vai trabalhar. E eu vou mostrar pra você agora como é que a gente vai fazer. Então, o primeiro ponto que a gente vai fazer pra trabalhar com Unit of Work é mudar um pouco aqui as assinaturas desse monte de cara que a gente está trazendo. Por quê? Porque todos esses gateways aqui que a gente está trabalhando, o Account Gateway e o Transaction Gateway, a gente vai usar todos esses caras a partir de uma Unit of Work. Então, essa que vai ser a ideia. Então, a gente vai desconstruir um pouco o que a gente tem pra ficar um pouco mais claro.

**[01:35]** Então, eu vou até aqui, Unit of Work, Unit of Work, ponto, Unit of Work, ponto, UO interface. Legal? E agora, com esse cara aqui, o que vai acontecer? Vai ser a partir dele, e isso aí é um ponto importante, eu vou chamar aqui o UO, é Unit of Work, aqui desse cara, e eu vou tirar esse cara aqui também pra adicionar o nosso UO, Unit of Work, que vai ser o nosso UO interface agora aqui.

**[02:21]** Agora que a gente tem esse cara, esse cara vai consolidar, no final das contas, os nossos repositórios, as nossas gateways que a gente acessa o banco de dados. Então, pra ficar um pouco mais fácil aqui, o que eu vou fazer? Eu vou criar duas funções aqui, dois métodos pra nos ajudar. Eu vou fazer o seguinte, eu vou criar aqui, CREATE TRANSACTION USE CASE, somente pra ficar mais fácil, eu vou dar um GET ACCOUNT REPOSITORY, e aqui eu tenho um CONTEXT.CONTEXT aqui pra mim. E esse cara aqui, ele vai retornar pra gente a nossa gateway, opa, vamos lá, gateway.ACCOUNT, gateway aqui pra mim.

**[03:20]** O que eu estou fazendo aqui no final, galera? Ao invés de eu chamar essa nossa gateway aqui, ACCOUNT GATEWAY, da forma como a gente passou por dependência, a gente vai chamar essa gateway através do nosso Unit of Work. E, obviamente, antes de você pensar, quando a gente for usar o Unit of Work, a gente vai registrar essa nossa gateway nele, legal? Então, o que eu vou fazer agora aqui? Eu vou verificar se esse cara existe, então eu vou colocar assim, REPOSITORY ERROR, eu vou colocar UC.UO.GET REPOSITORY, e agora eu vou passar o nome do cara que a gente vai trabalhar, que é o nosso ACCOUNT DB.

**[04:08]** Se tiver algum erro, aqui pra mim é pra dar um panic mesmo, senão a gente vai retornar esse nosso ACCOUNT GATEWAY aqui. Quando eu estou retornando ele, eu estou tipando ele aqui, fazendo um casting, porque eu sei qual é o cara que eu vou retornar. E agora, eu vou fazer a mesma coisa com o GET TRANSACTION REPOSITORY. Eu vou até usar o meu COPILOT aqui pra ele me ajudar. Olha só, GET TRANSACTION REPOSITORY, aqui TRANSACTION DB, e a gente vai retornar o TRANSACTION GATEWAY aqui pra mim. Isso aqui, galera, vai fazer uma diferença gigantesca. E o porquê que eu estou dizendo isso? Porque na hora que eu vou utilizar, quando eu precisar ter acesso a minha account, eu vou usar esse método.

**[04:55]** Quando eu quiser acessar a minha transaction, eu vou usar esse método ainda. Então, quando chegar aqui em cima, olha só o que a gente vai fazer. Preste bem atenção agora, porque isso aqui muda um pouquinho a forma como a gente está trabalhando. Eu quero que tudo isso que a gente esteja fazendo aconteça numa única transação. Caso dê certo, deu. Caso não dê certo, ele faz o ROLLBACK. Pra gente fazer isso, o que eu vou fazer? Só pra você se organizar, tá? Eu vou dar um CTRL-X aqui, tô dando um CTRL-X. Vou fazer o seguinte, que o nosso OUTPUT vai ser um CREATE TRANSACTION OUTPUT.

**[05:45]** E agora sim, eu vou trabalhar com o meu UNIT OF WORK. Olha só que interessante. Eu vou falar que o meu UOU é igual a DO. O que esse DO faz? Ele executa, numa única transação, essas informações. Então, eu vou passar aqui um contexto que a gente vai ter que passar. E eu vou passar uma função onde, nessa função, eu vou precisar ter o nosso UNIT OF WORK. Mas eu não vou utilizar essa instância. Então, eu vou colocar um UNDERLINE mesmo aqui pra gente. E agora, uma vez que a gente tem esse cara aqui pra gente, o que eu vou simplesmente fazer?

**[06:30]** Eu vou utilizar esse cara da seguinte forma. Eu vou colocar as nossas transações aqui dentro. É isso que a gente vai ter que fazer agora. Somente pra ajustar o nosso caso de uso, eu vou colocar que a gente precisa ter um CONTEXT. Se você não sabe o que é isso no Go, basicamente, quando a gente trabalha com contextos no Go, a gente está simplesmente dizendo Ah, se demorar tanto aquela requisição, eu posso cancelar. Ah, se alguma coisa tiver acontecendo, eu posso invalidar, eu posso passar mais informações. Mas relaxa com isso, a gente está trabalhando aqui de uma forma bem tranquila agora aqui.

**[07:17]** Agora, o que eu vou fazer? Eu vou colar aquelas informações que eu estava trabalhando aqui. Porém, antes de eu fazer isso, eu tenho que ter acesso ao meu ACCOUNT e o meu TRANSACTION REPOSITORY que são os caras que eu registrei aqui embaixo. Então, o que eu vou fazer? Eu vou fazer assim, ACCOUNT REPOSITORY, dois pontos igual, o C.GET ACCOUNT REPOSITORY e o TRANSACTION REPOSITORY é GET TRANSACTION REPOSITORY. E agora, eu vou colar aquela informação que a gente colocou. Então, eu vou chegar aqui, eu vou colar e a única coisa que eu vou fazer agora é ajustar algumas coisas. O ACCOUNT FROM ACCOUNT ERROR, ao invés de usar o ACCOUNT GATEWAY, eu vou usar o ACCOUNT REPOSITORY.

**[08:11]** Aqui, mesma coisa, ACCOUNT REPOSITORY. E o TRANSACTION aqui, que a gente vai utilizar, eu vou usar o TRANSACTION REPOSITORY, mas aqui a gente está no ACCOUNT GATEWAY ainda. Então, eu vou colocar aqui, ACCOUNT GATEWAY, para ele alterar o nosso balance. Agora, o TRANSACTION GATEWAY, eu vou chamar esse cara aqui, onde ele vai ser o nosso TRANSACTION GATEWAY. E agora, a gente começa a ter mais informações que vão nos ajudar aqui. Quando eu consigo trabalhar dessa forma, o que eu vou fazer agora?

**[08:56]** Eu vou apenas mudar o meu objeto de OUTPUT. Então, eu vou colocar OUTPUT.ID é igual a TRANSACTION.ID E, OUTPUT.ACCOUNT.ID FROM é TRANSACTION, não precisa nem ser TRANSACTION, que pode ser o meu próprio INPUT. INPUT.ACCOUNT.ID FROM, ACCOUNT.ID TO é igual a ACCOUNT esse cara, e OUTPUT.AMOUNT é igual a esse cara aqui. Então, como você pode perceber, nesse nosso caso aqui, o que a gente vai fazer? Deixa eu dar um RETURN NEW agora aqui. E agora, eu já consigo ter a nossa ideia aqui desse cara.

**[09:48]** Vou verificar aqui se tem erro. E agora aqui, eu dou meu payload e retorno meu OUTPUT. Então, se você perceber, tudo está dentro dessa função, e se alguma coisa der errado aqui, ele vai dar o ROLLBACK pra gente. E esse OUTPUT.ID FROM, OUTPUT não sei o que? Bom, a gente vai ajustar esse nosso OUTPUT, porque agora, como OUTPUT, eu quero trazer quais foram os dados que eu retornei. Então, eu vou colocar ACCOUNT.ID FROM, ACCOUNT.ID TO e o meu AMOUNT aqui, que eu vou retornar pra ele.

**[10:39]** E então agora, meu povo, a gente conseguiu chegar onde a gente estava querendo. Por que eu estou dizendo isso? Porque agora, a gente está executando essa transação em BAT. Ou seja, deu algum erro, a gente resolveu agora aqui utilizando esse padrão UNIT OF WORK. Eu não quero, nesse momento, que você fique preso. Ah, e como é que esse detalhe da UNIT OF WORK? Galera, isso aí é um PATTERN que a gente tem uma biblioteca. Você pode utilizar várias bibliotecas, entendeu? O mais importante aqui é você entender que a gente conseguiu executar uma operação pra gente conseguir trabalhar. Então, agora aqui a gente dá um DESPATCH pra executar o nosso evento.

**[11:25]** E depois, em seguida, a gente consegue trabalhar e retornar os dados que a gente estava querendo. No próximo vídeo, a gente vai ter um trabalho. E adivinha qual vai ser esse trabalho? Fazer isso aí passar os nossos testes. Então, vamos nessa!

---

← [Ajustando o saldo](../m05-unity-of-work/f325-m05-a02-ajustando-o-saldo.md) · [Redefinindo testes](../m05-unity-of-work/f325-m05-a04-redefinindo-testes.md) →
