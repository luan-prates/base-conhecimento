---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "C4 Model"
aula: 9
titulo: "Chamada Assíncronas"
duracao: "07:17"
status: transcrita
conteudo_id: 9391
video_id: "4897010f-cdf5-4255-9c76-97f1ead09d44"
temas: []
---

# Chamada Assíncronas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [C4 Model](f324-m07-c4-model.md)

← [Criando principais relacionamentos](../m07-c4-model/f324-m07-a08-criando-principais-relacionamentos.md) · [C4-Microservices](../m07-c4-model/f324-m07-a10-c4-microservices.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente está chegando quase no final do nosso desenho aqui, né? E olha só que interessante, então vamos recapitular, porque faltam chamadas assíncronas aqui. Basicamente, a nossa SPA vai poder bater na nossa Wallet Core para realizar transações, vai poder capturar e ver o balance e também vai conseguir pegar os nossos statements. Agora o que a gente tem que pensar aqui é o seguinte, como que os dados das nossas transações para gerar o nosso balance, o nosso saldo, e para gerar o nosso extrato vão aparecer aqui nesses micro-serviços? Como que isso vai acontecer?

**[00:47]** Então o que a gente tem que entender é que toda transação, ela vai cair sempre aqui primeiro, e o que vai cair aqui, a gente vai esperar um evento falando que entrou uma nova transação para o cliente tal, e daí esses caras aqui vão ter que sincronizar essas informações de forma assíncrona, tá? Então olha só que interessante, então por conta disso, a gente vai ter que fazer o que? Tem um tópico que o Balance Service vai ler para pegar a alteração do Wallet Core, e a gente vai ter um outro tópico que o Statement, a Microservice vai ler, e quem que vai publicar é o nosso Wallet Core.

**[01:32]** Então tudo que acontece no Wallet Core, o Balance pega o que interessa para ele, o Statement pega o que serve para ele, e daí a gente tem esses três micro-serviços, mas a consistência aqui é eventual, obviamente, mas o grande ponto é que tudo que acontece na nossa Wallet Core, vai ser replicado para os nossos outros micro-serviços através de eventos, legal? Como que a gente faz isso no final das contas, galera? Basicamente eu não quero nesse caso especificar qual o sistema que a gente vai usar, se a gente vai usar um SQS, se a gente vai usar um Kafka, se a gente vai usar o RebxMQ, isso não interessa nesse momento aqui para a gente, o que interessa é que quando eu olhar eu quero saber que isso vai acontecer.

**[02:20]** Então o que eu vou fazer é o seguinte, eu vou criar um outro relacionamento aqui, da minha Wallet Core, com o meu Balance Service, e esse Uses aqui eu vou chamar esse cara aqui de Topic, por que Topic? Porque ele vai ficar lendo um tópico de uma fila, ou alguma coisa desse tipo, para pegar essas informações, e também a gente vai ter a mesma coisa para o Wallet Core por Statement Service, ou seja, o Wallet Core publica um tópico e esse cara lê desse tópico aqui para a gente.

**[03:07]** Então olha só que interessante que vai ficar agora aqui. Vamos olhar, vamos lá, então caiu na nossa SPA, aí a nossa Wallet Core, ela manda essa informação para cá, está vendo, usando um tópico, a Wallet Core manda os dados para cá também, usando um tópico também, entende? Então as coisas aqui, elas começam a ficar um pouco mais claras aqui para a gente. Porém, aqui para a gente, se você olhar, a visualização da chamada desse cara aqui, está parecendo igual a chamada aqui, parece que tudo é síncrono, e aqui essa replicação desses dados é algo assíncrono.

**[04:03]** Então o que a gente pode fazer, galera? Tem uma parada muito louca que dá para a gente fazer aqui, que é o seguinte, eu vou pegar e vou colocar aqui em cima, basicamente é copiar e colar, tá galera? Que a gente coloca assim, add rel tag, o nome da nossa tag vai ser assim, que o line style vai ser dashed lines. Então o que significa? Que quando a gente chegar aqui embaixo no topic, eu posso colocar assim, tags é igual a sync, tá vendo? E aqui eu vou colocar tags é igual a sync também. E quando eu fizer isso, vamos ver se ele já vai carregar aqui para mim, automático, tá vendo aqui, virou tracejado essa chamada.

**[04:56]** Então aqui para a gente está claro, é tracejado, vai chamar de forma assíncrona. Então isso aqui é um dos pontos importantes. Então olha só que interessante, com isso eu consigo ver tudo que está acontecendo. Bateu na minha SPA, a SPA pode chamar o wallet core, a SPA pode chamar o microservice de statement, pode chamar o microservice balance, o microservice de balance e statement são sincronizados através do core, todo mundo tem seu próprio banco de dados. Quando eu preciso de uma transação, eu vou bater no payment ACL para fazer um pagamento e esse pagamento vai bater num sistema externo, que é o meu payment gateway. Galera, ficou top, fala a verdade.

**[05:46]** Então se você olhar, a gente não precisa de um monte de firula para conseguir entender o nosso sistema, basta bater aqui e que está tudo certinho o que a gente faz, como é que as chamadas acontecem. Obviamente que a gente está fazendo essa chamada aqui muito mais pensando no que acontece, a gente não está botando as camadas de infraestrutura, load balancer, kubernetes, etc, mas o mais importante aqui para a gente é saber os sistemas, os containers que a gente vai trabalhar. Infraestrutura daí é um outro caso, é uma outra seara aí. Beleza? Galera, estou mega feliz de a gente ter feito aqui em conjunto, se você percebeu, eu acredito que não tem nenhuma pegadinha de forma geral trabalhar com o PlankOML, como você sabe também, tem toda aquela documentação e aquela documentação sim vai te ajudar caso você queira colocar outros tipos de elementos e etc, mas se você perceber, só com o que a gente já fez hoje aqui, já dá para ter coisa para caramba.

**[06:59]** Então eu queria sim que nós tivéssemos esse momento juntos para falar de diagrama C4, para que a gente pudesse olhar aqui o nosso projeto com microserviços. Maravilha? Meu povo, muito obrigado e foi-se!

---

← [Criando principais relacionamentos](../m07-c4-model/f324-m07-a08-criando-principais-relacionamentos.md) · [C4-Microservices](../m07-c4-model/f324-m07-a10-c4-microservices.md) →
