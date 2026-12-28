---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Notification Pattern"
aula: 5
titulo: "Corrigindo e executando todos os testes"
duracao: "06:10"
status: transcrita
conteudo_id: 8077
video_id: "6267274a-11e6-476d-9e65-cd5b82df7f52"
temas: []
---

# Corrigindo e executando todos os testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Notification Pattern](f322-m05-notification-pattern.md)

← [Criando NotificationError](../m05-notification-pattern/f322-m05-a04-criando-notificationerror.md) · [Notification pattern para Products](../m05-notification-pattern/f322-m05-a06-notification-pattern-para-products.md) →

## Transcrição revisada pela plataforma

Eu espero que você tenha conseguido fazer a nossa ideia aqui. Quando a gente dá um throw error, o que queremos no final das contas? Queremos algo desse tipo, que ele retorne um customer onde a gente tenha o id is required. E quando eu der um run aqui, especificamente o nosso teste, obviamente, tem que falhar, porque estamos recebendo uma outra mensagem e essa nossa mensagem, ele está chamando notification error, onde não temos nenhuma mensagem. Então, o que precisamos fazer? A gente precisa chegar nesse nosso notification error e adicionar nossa mensagem como se fosse o nosso construtor aqui, como se estivéssemos passando, mas, as nossas mensagens estão aqui. Portanto, vamos ter que fazer aquela iteração para dar aquele join, então, basicamente, dar um map nesses nossos erros. Assim, vamos ver como é que vamos fazer, eu vou colocar aqui errors.map, olha aqui, o nosso copilot já nos ajudou, eu dou um supper onde ele pega o error context, o error message e concatena aqui para a gente. E agora vamos ver o que acontece aqui, né? Então, eu vou colocar um run aqui e esse nosso teste agora tem que passar. Bom, passou, aqui é a mesma coisa. Vou dar um customer name is required, eu vou dar um run aqui e esse também tem que passar. Uma coisa que você vai perceber, que vai quebrar no nosso sistema são os nossos testes. Por quê? Porque eu fiz uma alteração aqui para tentar facilitar a nossa vida, mas a gente tem uns probleminhas com type script. O ponto é o seguinte: o id da nossa entidade abstrata, o que eu preciso? Eu preciso de um get id para que nós não tenhamos esse problema aqui, deixa eu dar um npm test para você ver. Vamos cometer erros porque os nossos id’s não vão existir, porque ele está aqui como protegido. E se eu chegar aqui e dar um get id, ele vai falar que já existe, certo? Assim, o que eu vou fazer aqui nesse caso? Eu vou colocar aqui para facilitar um pouco a nossa vida. Depois pensamos em melhorar esse aqui. E vamos ver se esse passa agora aqui. Então, eu vou dar um npm test e esses erros de id não podemos ter mais. Porém, contudo, entretanto, todavia, podemos ter erros em outros lugares, agora por conta dessa história do notification. Vamos dar uma olhada aqui, tivemos muitos erros aqui em relação aos pontos, né? Deixa eu ver, ele está dando um pau ainda no nosso get id. Vamos ver o que eu fiz aqui, this id é igual a id e o meu abstract eu estou dando um get id, é underline aqui. Vamos lá, vamos rodar um npm test novamente. Show de bola! Tivemos os nossos testes de forma geral aqui passando, trabalhando aqui.

 

Eu não sei se fez sentido aqui para vocês, mas olha só que legal, conseguimos mudar o comportamento, não geramos um efeito colateral muito forte. E mesmo assim, quando a gente dá um throw notification, a gente ainda consegue pegar quais são os erros que acabamos gerando aqui, onde temos errors. Então, aqui está a nossa grande sacada quando estamos trabalhando com notification errors, tem uma coisa aqui que a gente tem que testar, que é quando o nosso nome do cliente e o id estão em branco, porque aqui está quando o id is empty e quando o name is empty. Vamos criar um outro teste aqui da seguinte forma: throw error when name and id are empty e aqui nesse nosso caso, o que vai acontecer? Eu preciso receber uma mensagem chamada de id is required, name is required. Vamos ver se vai passar, porque a gente tem essa situação aqui também. E passou! Portanto, olha só que interessante, conseguimos também cobrir essa parte quando temos essas duas situações aqui trabalhando com a gente. Show de bola, olha só que bacana, nós temos o nosso notification pattern ativado, esse aqui agora já está fazendo diferença. Simplesmente acumulamos os erros, retorna todos os erros e a gente tem uma mensagem no final das contas, concatenada com todas essas informações de uma forma geral. Show de bola, então é isso aí.

## Transcrição

**[00:00]** Bom, pessoal, eu espero que você tenha conseguido fazer a nossa ideia aqui, né? Quando a gente dá um ThrowError aqui, o que a gente quer no final das contas? A gente quer algo desse tipo, né? Que ele retorne um Customer onde a gente tenha o ID isRequired, tá? E quando eu dar um Run aqui, especificamente, o nosso teste, obviamente, ele tem que falhar porque a gente está recebendo uma outra mensagem, né? E essa nossa mensagem, ele está chamando NotificationError onde a gente não tem nenhuma mensagem. Então, o que a gente precisa fazer? A gente precisa chegar nesse nosso NotificationError e adicionar nossa mensagem como se fosse no nosso construtor aqui, legal?

**[00:51]** Como se a gente estivesse passando, mas as mensagens nossas estão aqui. Então, o que a gente vai ter que fazer? Fazer aquela iteração para dar aquele Join, né? Então, basicamente, é dar um Map aqui nesses nossos erros. Então, vamos ver como é que a gente vai fazer. Então, eu vou colocar aqui errors.map. Olha aqui, ó. Nosso Copilot já nos ajudou, tá? Então, eu dou um Supper onde ele pega o ErrorContext, o ErrorMessage e concatena aqui para a gente. E agora, vamos ver o que acontece aqui, né? Então, eu vou dar um Run aqui. Esse nosso teste agora, ele tem que passar. Pum, passou. Aqui é a mesma coisa. Vou dar um CustomerNameIsRequired.

**[01:36]** Então, eu vou dar um Run aqui e esse cara também tem que passar. Uma coisa que você vai perceber que vai quebrar no nosso sistema aqui, no nosso sistema, são os nossos testes. Por quê? Porque eu fiz uma alteração aqui para tentar facilitar a nossa vida, mas a gente tem uns probleminhas com TypeScript. O ponto é o seguinte. O nosso ID da nossa entidade abstrata, o que eu preciso? Eu preciso aqui de um GetID para que nós não tenhamos esse problema aqui, ó. Deixa eu dar um npm test para você ver. A gente vai ter uns erros porque os nossos IDs não vão existir, porque ele está aqui como protegido.

**[02:23]** E se eu chegar aqui e dar um GetID, ele vai falar que o camarada já existe, tá? Então, o que eu vou fazer aqui nesse caso? Eu vou colocar aqui para facilitar um pouco a nossa vida, meu povo. Depois a gente pensa em melhorar esse camarada aqui, tá? E vamos ver se esse nosso cara passa agora aqui. Então, eu vou dar um npm test e esses erros de ID a gente não pode ter mais. Porém, contudo, entretanto, todavia, a gente pode ter erros em outros lugares agora por conta dessa história do notification, né? Vamos dar uma olhada aqui, ó. Tivemos erro pra caramba aqui em relação aos pontos, né?

**[03:09]** Deixa eu ver, ele está dando um pau ainda no nosso GetID. Vamos ver o que eu fiz aqui. Diz ID é igual a ID. E o meu abstract, eu estou dando um GetID, é underline aqui, né? Vamos lá. Vamos rodar um npm test novamente. Vamos lá, meu povo. Show de bola. Tivemos os nossos testes de forma geral aqui passando. Trabalhando aqui, tá?

**[04:00]** Galera, eu não sei se fez sentido aqui pra vocês, mas olha só que legal. A gente conseguiu mudar o comportamento. A gente não gerou um efeito colateral muito forte, tá? E mesmo assim, quando a gente dá um throw, um notification, a gente agora ainda consegue pegar quais são os erros que a gente acabou gerando aqui, né? Onde a gente tem errors aqui pra gente. Legal? Então, galera, aqui está a nossa grande sacada quando a gente está trabalhando com notification errors. Tem uma coisa aqui que a gente tem que testar, tá? Que é quando o nosso nome do cliente e o ID estão em brancos, né?

**[04:49]** Porque aqui está quando o ID is empty e quando o name is empty. Vamos criar um outro teste aqui da seguinte forma. E aqui nesse nosso caso, o que vai acontecer? Eu preciso receber uma mensagem chamada de ID is required, name is required. Vamos ver se esse cara vai passar, porque a gente tem essa situação aqui também pra gente. E passou, tá? Então, olha só que interessante. A gente conseguiu também cobrir essa parte quando a gente tem essas duas situações aqui trabalhando com a gente.

**[05:40]** Show de bola, galera? Então, olha só que bacana. Nós temos aqui o nosso notification pattern ativado. Esse camarada aqui agora, ele já está fazendo diferença aqui pra gente. Simplesmente a gente acumula os erros, retorna todos os erros e a gente tem uma mensagem no final das contas concatenada com todas essas informações de uma forma geral. Show de bola, galera? Então, é isso aí.

---

← [Criando NotificationError](../m05-notification-pattern/f322-m05-a04-criando-notificationerror.md) · [Notification pattern para Products](../m05-notification-pattern/f322-m05-a06-notification-pattern-para-products.md) →
