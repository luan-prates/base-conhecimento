---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração dos eventos com Nest"
aula: 5
titulo: "Sobre a dinâmica dos eventos de domínios e handlers"
duracao: "11:17"
status: transcrita
conteudo_id: 12173
video_id: "64df1af3-f272-4ec0-9fd3-786225ebdf0e"
temas: []
---

# Sobre a dinâmica dos eventos de domínios e handlers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração dos eventos com Nest](f344-m25-integracao-dos-eventos-com-nest.md)

← [Registrando handlers](../m25-integracao-dos-eventos-com-nest/f344-m25-a04-registrando-handlers.md) · [Sobre a integração do RabbitMQ com o projeto](../m26-rabbitmq/f344-m26-a01-sobre-a-integracao-do-rabbitmq-com-o-projeto.md) →

## Transcrição

**[00:00]** Salve, DAS, beleza? Continua a saga aqui no nosso CodeFix, assistindo o catálogo. Eu quero reservar essa aula, nesse capítulo, para poder deixar bem claro essa intenção dos ouvintes que vão ser executados, o que a gente pode executar ali, e também se, nesses ouvintes, eu posso ter eventos, novos eventos de domínio sendo gerados, e o que vai acontecer com esses eventos. Então, bora aqui para o VS Code. Na última aula, nós criamos já um ouvinte, um renderer, que vai ser usado mais à frente com o WebMQ, que quando acontecer um novo upload, a gente sabe que aconteceu um novo upload por esse evento de domínio que aconteceu. Nós não estamos aqui ligados a...

**[00:45]** Ah, salvou o vídeo, atualizou o vídeo no banco de dados. Não, nós temos aqui um domínio rico com um evento rico também. Aqui não me interessa. Esse evento, a gente nem tem ideia se está sendo salvo, quais as operações estão acontecendo. Isso não importa. Eu sei que eu tenho um evento que vai, na verdade, ter ali o ID do agregado envolvido com ele, quais vão ser os dados da mídia que eu fiz o replace, que eu fiz ali o upload, qual é o tipo se é trailer, se é vídeo e outras informações pertinentes, como a data que ocorreu, a versão do evento e tudo mais.

**[01:32]** Então, eu tenho agregados que disparam eventos. A gente está vendo aqui que esses eventos não são disparados no momento que o evento acontece. Ele é disparado pelo webservice. E aqui que eu já mencionei que é diferente da abordagem do Valgue Vernon, que no momento que o evento ocorreu ele já dispara e eu já expliquei que isso é uma abordagem que não tem nada de errado, mas é uma abordagem que acaba complicando a gerência do fluxo que está acontecendo, porque no momento que o agregado, se tem um agregado fazendo um XPTO método, aqui ele já está disparando o evento, então, você tem que fazer mais testes, tomar mais cuidado.

**[02:29]** A gente está empilhando os eventos para depois fazer o disparo. Então, esses ouvintes são muito interessantes, porque nós temos a regra de negócio que é executada, os eventos são gerados, outras partes da nossa aplicação também vão ter as suas regras de negócio que vão ser desencadeadas por esses eventos. Então, o evento faz com que eu tenha outros interessados sem fazer com que o meu caso de uso, a gente vê aqui o caso de uso de upload, ele não tem conhecimento nenhum daquele ouvinte, não tem nenhuma dependência, a única coisa que liga eles é o próprio evento. Então, isso vai acabar me permitindo que a minha camada de aplicação tenha uma diluição de coisas a serem executadas.

**[03:22]** Vamos pegar aqui um caso, às vezes, que quando esse upload acontece com sucesso, eu teria que enviar um e-mail. Enviar e-mail acaba fazendo parte da regra de negócio, mas aí se a gente acaba colocando esse envio de e-mail aqui, aí é que eu teria o envio de e-mail, daqui a pouco outras coisas que não são necessariamente prioridades, elas são importantes, mas elas não são prioridades para a execução da minha regra de negócio, porque o e-mail seria uma forma de notificar o usuário, mas daqui a pouco poderia ter outra forma, poderia notificar ele com WebSocket, com Push Notification, qualquer coisa assim.

**[04:08]** Então, eu pego essas necessidades de negócio e coloco nos meus ouvintes. Eles estão na mesma camada de aplicação. Eles vão ser executados antes de a gente fechar o arco e protegidos pelo controle transacional. Então, posso ter o construtor aqui? Ah, eu posso chamar um repositório de categoria para poder executar alguma coisa? Pode, pode chamar o que você quiser aqui, repositórios e outros serviços. Inclusive, até mesmo eu poderia colocar o upload do arquivo no handler, mas aí eu consideraria uma dispersão, porque o upload é algo central aqui da execução dessa regra de negócio, e aí eu o coloco no handler, se torna mais diluído e mais disperso a regra.

**[05:07]** Então, tem que tomar cuidado com fazer essa harmonia de saber exatamente o que eu posso colocar dentro, o que seria interessante colocar dentro do use case, o que seria interessante não colocar. É exatamente para isso que a gente tem todo esse arco dos eventos. Uma regra que tanto o Evans quanto o Valgue e o Vernon falam, que você deveria lhe dar o agregado, ele deveria ser muito bem modelado para que você usasse somente um agregado numa operação. A regra é essa. Mas também lá no livro do Vernon, ele coloca, se não me engano, são quatro motivos, eu não lembro todos os motivos de cabeça, mas são quatro motivos para você poder quebrar essa regra de ouro. Porque, claro, você pode estar num contexto de desenvolvimento de um monolito ou de outras restrições não funcionais em que colocar apenas um agregado aqui, manipular um agregado ali para poder fazer a regra de negócio vai ser muito ruim.

**[06:08]** Você teria que mexer com mais agregados. Mas uma vez que você tem, que você consegue trabalhar e implementar essa regra, então o seu Easy Case, o seu Application Service, que a gente está usando o Application Service aqui para poder utilizar o Easy Case, ficariam mais concisos. E aí os renders que ficariam normalmente acessando ou executando alguma coisa em outros agregados. Não tem limite do número de ouvintes que você possa ter para poder trabalhar. Sobre questão de eventos, porque se eu tenho um ouvinte e ele vai lidar com alguma operação de um agregado, vou fazer alguma coisa e depois eu vou chamar um repositório, vou fazer um insert, vou fazer um save, esse agregado que eu vou lidar aqui também vai ter os seus devidos eventos, eu posso ter que disparar esse cara.

**[07:05]** Aí eu tenho que tomar o devido cuidado de entender que o Application Service que está aqui, ele não vai rastrear. Ele não vai fazer esse rastreamento, porque quando você já estiver aqui dentro dos ouvintes, ele já pegou todos os agregados que já estavam no Unit of Work. A gente está aqui executando os ouvintes, está preso nessa chamada. Então, você vai ter que usar aqui o domém Event Mediator, chama esse cara aqui.

**[07:53]** Então, você vai propagar os eventos do agregado que você está manipulando ou dos agregados. Então, você dispara os eventos aqui exatamente nessa hora de forma manual. Então, por isso que a gente tem esse cara acessível também para poder desencadear isso. Mas enfim, eu acho que essa aula aqui deu uma esclarecida em relação a como que a gente vai fazer essas manipulações, mas esse cara aqui já vai ficar para fazer a publicação no ReptMQ, pessoal. Mas a questão é essa, isso aqui é muito poderoso, isso aqui vai fazer com que os seus use cases fiquem mais concisos, como a gente estava conversando, que eles fiquem mais centrados na regra de negócio que você tem que fazer.

**[08:42]** E é claro que às vezes não é simples entender ou definir o que vai ser executado ali no seu use case. Às vezes você pode estar executando mais coisas do que deveria e depois você vai melhorando o código, não existe nada perfeito também. Isso vai acabar vindo com a maturidade, com você ficando mais expert no domínio que você está trabalhando. Mas a questão é que nós temos esse artifício que no momento que eu quiser pegar alguma coisa que não está fazendo sentido aqui e jogar para um evento, ou melhor, jogar para um listener, a gente já vai conseguir fazer essa questão. Então, para poder fechar aqui a aula, os eventos de domínio com esses ouvintes aqui, eles estão sendo propagados para outras partes da nossa aplicação, mas isso aqui tem que ficar muito claro que nós temos aqui um subdomínio só.

**[09:49]** Então, esses eventos de domínio comunicam outras partes do nosso subdomínio. A situação desses eventos de domínio notificarem outros subdomínios, por exemplo, o encoder lá que vai codificar o AMP4, é um outro subdomínio. Aí eu vou pegar esse evento e publicar no Reptium que a gente vai acabar chamando esse cara de evento de integração, mas eu vou falar disso depois. Tem vários tipos de nomenclatura, enfim. Mas a ideia do evento de domínio é servir como um notificador para outras partes daquele subdomínio que nós temos, mas também servindo a outras partes da aplicação. Mas o que a gente está fazendo aqui até o momento não tem preocupação nenhuma com o Reptium Q.

**[10:40]** É apenas ter ouvintes para poder segregar mais a nossa regra de negócio e não deixar tudo concentrado nos use cases. E também isso aqui fica rico, como eu já expliquei. Veja só, perceba. A gente fica muito preso na questão do CRUD. Aqui não tem preocupação nenhuma. Não sei exatamente o que aconteceu. Estou preocupado apenas com o vídeo que foi feito, o payload, centrado exatamente no que é necessário, que a gente vai ter que fazer a publicação depois em outro lugar. Mas foi de bola, pessoal. Vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Registrando handlers](../m25-integracao-dos-eventos-com-nest/f344-m25-a04-registrando-handlers.md) · [Sobre a integração do RabbitMQ com o projeto](../m26-rabbitmq/f344-m26-a01-sobre-a-integracao-do-rabbitmq-com-o-projeto.md) →
