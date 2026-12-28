---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 14
titulo: "Service template"
duracao: "06:18"
status: transcrita
conteudo_id: 9338
video_id: "5a58b9c6-b472-4c73-b564-955ad80474f8"
temas: []
---

# Service template

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [Open Telemetry](../m06-patterns/f324-m06-a13-open-telemetry.md) · [Introducão ao C4 Model](../m07-c4-model/f324-m07-a01-introducao-ao-c4-model.md) →

## Transcrição

**[00:00]** Bom pessoal, para finalizar um pouco essa nossa sessão, eu queria falar com vocês sobre algo que está sendo muito utilizado hoje em dia, que acabou virando uma espécie como se fosse um padrão. Isso é chamado de Service Template. Deixa eu colocar aqui o nome aqui pra vocês. O que é um Service Template? Galera, o lance é o seguinte, hoje em dia, por questões de governança, Service Template. Por questões de governança, se você tem um monte de squads, se você tem um monte de times, e esses caras não tem um mínimo de um padrão, cada pessoa cria as coisas num padrão diferente e fica uma bagunça.

**[00:47]** Fora isso, que muitas vezes você tem que ficar criando, no final das contas, soluções que provavelmente outros times já criaram. E é por isso que o Service Template, eles ajudam muito. O que é um Service Template, no final das contas? Um Service Template é realmente um template, um modelo, onde você vai ter padrões padrões de implementação. Como assim? Como que eu gero os logs? Como que eu trabalho com outbox? Como que eu gerencio passwords? Como que eu, por exemplo, falo com sistemas de mensageiria?

**[01:53]** Como que eu faço a parte de observabilidade? Como que eu consigo trabalhar com, sei lá, com CQRS? Como que eu consigo trabalhar com múltiplos bancos de dados? Então dá pra você pensar num monte de serviços. Como que eu trabalho com audit, com a parte de auditoria? Como que eu consigo trabalhar com jobs, com cronjobs e coisas desse tipo? Então, se você pensar bem, quando você está trabalhando com uma arquitetura e que muitas pessoas vão utilizar, para evitar que todo mundo pique, basicamente, utilizando esses tipos de coisa, simplesmente vale muito, mas muito a pena você criar uma espécie de um kit de desenvolvimento, como se fosse realmente um SDK. E todo mundo utiliza essa parada, então você consegue garantir muito mais tranquilidade nesse quesito. Wesley, mas isso aqui dá trabalho, alguém tem que manter, como é que funciona? Hoje em dia, está cada vez mais comum nós termos times de plataforma ou sustentação, como você queira chamar, tá? O que esse time faz? É um time de devs, e esses devs, o que eles vão fazer?

**[03:31]** Ajudar outros devs a ter padrões. Então, o papel desses caras aqui é conseguir realmente trabalhar nesse processo. Eu vou dar alguns exemplos aqui pra você, tá? Mercado Livre, vou colocar aqui exemplos, ele tem uma ferramenta chamada Fury, que acaba sendo um PaaS, um Platform as a Service, ou seja, todo desenvolvedor que quer iniciar um novo microserviço, vai lá nesse sistema, fala, eu quero criar uma aplicação em Java, quando ele cria, já gera o repositório Git, já tem toda a base de código, o código já sai com o health check funcionando, o código já sai com sistemas de observabilidade prontos, já cria banco de dados. Então, com isso, você tira a dor de cabeça do desenvolvedor, fica pensando em como criar cada vez um microserviço 100% do zero, e você já dá pra ele um Toolkit, que quando ele for começar, ele já sai com o Kit Starter ali. Uma outra empresa que trabalha dessa forma, que eu achei bem bacana, é a Conta Azul.

**[04:50]** A Conta Azul, eles têm esses tipos de Starter Kits, e que quando o cara começa, ele já tem uma base inicial, e eles, inclusive, utilizam Jenkins para criar todas as tarefas para que quando cria um novo microserviço, o microserviço já comece sempre dentro de um padrão, utilizando os Toolkits, utilizando os SDKs dele. Então, pense aí na sua empresa, se você está realmente pensando em escalar a quantidade de microserviços, você tem que pensar realmente em que? Como que esses microserviços vão começar a ser criados? Porque, dependendo da situação, um time pode passar uma semana ali, só pra fazer os arquivos iniciais, configurar Dockerfile, configurar Secret Manager, configurar banco de dados, configurar um monte de coisa, pra daí começar a programar. Se você já der isso tudo pronto para os devs, o que vai acontecer?

**[05:53]** Esses devs aí, eles vão ter muito mais produtividade, vão trabalhar tudo em cima de um padrão, e as coisas vão ficar muito, mas muito melhor aí pra vocês. Então, segue aí a parte de Service Template, pra vocês pelo menos pensarem, tá? E quando alguém sair falando em time de plataforma, time de sustentação, do que que a gente está falando. Fechou? É isso aí, galera!

---

← [Open Telemetry](../m06-patterns/f324-m06-a13-open-telemetry.md) · [Introducão ao C4 Model](../m07-c4-model/f324-m07-a01-introducao-ao-c4-model.md) →
