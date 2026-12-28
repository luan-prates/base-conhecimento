---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 4
titulo: "Strangler application"
duracao: "13:14"
status: transcrita
conteudo_id: 9310
video_id: "501dc158-e52e-4c8f-ace0-6d969fad2a6a"
temas: []
---

# Strangler application

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [Decompose by business capability](../m06-patterns/f324-m06-a03-decompose-by-business-capability.md) · [ACL](../m06-patterns/f324-m06-a05-acl.md) →

## Transcrição

**[00:00]** Bom, pessoal, ainda falando sobre decomposição de micro-serviços, essa é uma ideia que todo mundo quer. Por isso que eu estou falando bastante sobre isso. Todo mundo que está crescendo em algum sistema, que está querendo implementar isso, a gente acaba falando nesses padrões. Existe um padrão bem interessante e que é bem conhecido de forma geral, que é chamado de Strangler Application. Olha só que nome muito louco, Strangler Application. O que isso significa, galera? É um estrangulamento da sua aplicação. O que isso significa?

**[00:45]** Vamos lá. Vamos imaginar que eu tenho o meu micro-serviço aqui, e esse meu micro-serviço eu quero decompor. Como que eu posso pensar na decomposição desse cara? O que eu posso fazer aqui é o seguinte, usar duas regras. Primeira regra. Toda nova aplicação, toda nova feature será transformada em micro-serviços. Então o que significa, pessoal?

**[01:30]** Surgiu uma nova demanda, vamos criar uma nova feature aqui? Não. Ao invés de criar aqui, o que a gente vai fazer? A gente vai criar um micro-serviço para aquela feature, legal? E a segunda parte disso aqui é o seguinte, a gente começa a pegar pequenos pedaços do sistema monolítico e transformar em micro-serviços. Então o que eu estou querendo dizer aqui é o seguinte, vamos imaginar que a gente tem um sistema monolítico bem grandão aqui, sistema monolítico.

**[02:18]** Então o que eu faço? Vamos imaginar agora que surgiu uma nova feature. Então ao invés de eu aumentar mais esse sistema monolítico, o que eu faço? Eu vou criar uma nova feature e essa nova feature ela vai ser criada aqui como um serviço. Legal? Show de bola. Agora o que vai acontecer, galera? Quando nós, eu vou até duplicar aqui para ficar mais fácil, tá? Vai ficar até mais fácil para a gente saber daqui para cá o que vai acontecer. Então surgiu isso aqui. Agora, imagina que a gente tem um outro pedaço desse cara aqui.

**[03:10]** Então o que eu vou fazer? Eu quebrei um outro pedaço. Um outro pedaço 1 num serviço. E esse pedaço 1 fez o que? Fez com que esse monolítico ele diminuísse. Aí o que eu faço? Quebrei num novo pedaço de novo. Esse monolítico ele começa novamente também. E barrinha, essa barrinha está me atrapalhando. Começa a diminuir. Saiu uma nova feature, o outro cara aqui. Quebrei mais um pedaço, botei outro pedaço aqui.

**[04:01]** Outro pedaço para cá e eu começo a diminuir esse monolítico. Por quê? Porque eu estou pegando pedaços que estavam aqui, reescrevendo, mas esse cara ele não desaparece, entende? Ele ainda continua existindo. Aí o que vai acontecendo? Ele vai diminuindo cada vez mais até esse sistema monolítico virar o quê? Um próprio pedaço da aplicação. Então isso é um processo de estrangulamento dos microserviços. O que a gente faz basicamente é, aos poucos, a gente vai fazendo a decomposição, mas toda nova feature a gente não implementa no monolítico mais.

**[04:58]** A gente esquece do monolítico e a ideia é que conforme você vai reescrevendo, decompondo pequenos pedaços desse sistema monolítico, o que vai acontecer? Partes desse sistema param de ser utilizadas, até que quando você for ver a relevância do sistema monolítico, ela acaba ficando muito menor. Essa é a ideia, pessoal. Agora vamos lá falar em mundo real. Não é fácil fazer isso. Então existem alguns pontos que eu quero que você pense nesse momento, que você tem que levar em consideração antes de você sair trabalhando, inclusive, com microserviços. Novamente, qual que é uma primeira dificuldade que você vai ter quando você, por exemplo, tem uma nova feature.

**[05:49]** Comunicação com um monolítico. Isso aqui, de cara, já vai ser um problema, vai ser um ponto que você vai ter que levar em consideração. Imagina, galera, vocês vão começar a decompor, pegue uma checklist agora e pense nisso que eu estou falando. Segundo ponto que você vai ter que pensar aqui também, em relação a parte de estrangulamento. Maturidade da equipe. Por que eu digo maturidade? A sua equipe está pronta para sair fazendo deploys o tempo inteiro desses outros microserviços?

**[06:39]** A sua equipe tem que ter uma plataforma barra um processo de uma cultura de DevOps, onde elas não vão perder tempo com criar novos microserviços, fazer deploy de novos microserviços. Se a sua equipe não tem essa maturidade, fique no monolito, treine a sua equipe até todo mundo estar confortável. Essa parte é um ponto extremamente importante na hora que você vai pensar em microserviços. Uma outra coisa que você vai ter que levar em conta aqui também é banco de dados.

**[07:28]** O monolito tem um único banco de dados, normalmente, e os seus microserviços, em tese, eles têm que ter os bancos de dados separados. Então, o que você pode fazer no início? Preste bem atenção no que eu estou dizendo. Você pode passar por um período de transição. O que você pode fazer? Você pode utilizar o banco compartilhado no início, aí você vai avaliar quais dados e tabelas que você utiliza, e depois você vai migrar somente os dados que você utiliza para um banco próprio.

**[08:29]** Se você já for mais experto, você consegue fazer já de cara esse processo, não compartilhar em nenhum momento. Mas, na real, galera, é um processo de transição, você não consegue sair do zero ao cem com tudo feito. Então, o que você vai fazer? Quando você estiver utilizando o banco compartilhado para trabalhar com o seu microserviço, você vai começar a perceber quais dados você mais usa, quais dados você menos usa, quais são as consultas que você faz, e baseado nesses dados, você prepara uma migração para que o seu sistema use somente esses caras.

**[09:19]** Qual é uma dica para você fazer isso? Dica, APM, Application Performance Monitoring. Qualquer APM, eu vou colocar, por exemplo, New Relic, barra, data, dog, por exemplo. O que essa APM faz? Normalmente, a APM vai mostrar para a gente qual é, no final das contas, quais são as consultas que o seu sistema está fazendo. Quais são as suas consultas mais leves, as consultas mais pesadas. E você, sabendo isso, vai começar a perceber quais tabelas você usa, quais dados você usa.

**[10:11]** A APM vai poder te ajudar a entender como que vai ser o seu futuro processo de migração. Um outro ponto importante também, já que a gente está falando sobre APM, cada microserviço precisa de um APM. Não tem como, todo microserviço tem que ter um APM no dia 1, porque a partir disso você vai saber como que as coisas estão. Outra coisa, métricas.

**[10:58]** E você pode até utilizar o APM para isso. Quais são as métricas que você espera? O que for diferente do esperado, você terá que ter alarmes para te avisar. É somente um checklist mesmo, galera. É bastante coisa, não é simples fazer decomposição de monolitos em microserviços. Não existe uma fórmula mágica, mas existem padrões. Coisas que muita gente que já quebrou a cabeça em fazer essa decomposição conseguiu.

**[11:47]** Então por isso que eu estou te passando esse padrão, mas não apenas o padrão. Alguns pontos de atenção que você vai precisar. Eu vou até escrever aqui, para você, pontos de atenção. Sem esses pontos de atenção, você vai perceber que vai ser muito mais difícil você conseguir trabalhar. Maravilha? Então está aqui, galera, Strangler Application, um padrão de estrangulamento, provavelmente você vai ouvir falar pra caramba nesse cara. Você vai tornar o seu monolito disso, para pequenos pedaços, até o seu monolito ficar pequenininho.

**[12:36]** Você vai estrangulando até deixar ele com o menor uso possível. Beleza? Somente para você saber, aqui dentro de casa na Full Cycle, a gente tem um monolito que a gente criou em 2013, e a gente está exatamente nesse processo. Tudo quanto é nova feature, são novos micro-serviços, e tem diversas partes do nosso próprio monolito que a gente está deixando de usar para criar outros micro-serviços. É um processo que você faz de um dia para a noite? Não. Mas é um processo que ao longo do tempo ele vai funcionar com você. Fechou? Um grande abraço e é isso aí.

---

← [Decompose by business capability](../m06-patterns/f324-m06-a03-decompose-by-business-capability.md) · [ACL](../m06-patterns/f324-m06-a05-acl.md) →
