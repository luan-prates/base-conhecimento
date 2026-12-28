---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "CDC event processor"
aula: 4
titulo: "Testes e implementação do observer de domainevents"
duracao: "15:25"
status: transcrita
conteudo_id: 13449
video_id: "5cf33d45-e18b-4e43-918b-8876145dc706"
temas: []
---

# Testes e implementação do observer de domainevents

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [CDC event processor](f335-m20-cdc-event-processor.md)

← [Testes e implementação do event mediator](../m20-cdc-event-processor/f335-m20-a03-testes-e-implementacao-do-event-mediator.md) · [Implementação dos subscribers de adicionar e remover do grupo de subscribers](../m20-cdc-event-processor/f335-m20-a05-implementacao-dos-subscribers-de-adicionar-e.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, fizemos nas últimas aulas o nosso listener, fizemos o event mediator, que ele vai mediar esse evento, o papel dele é obter a tabela, o evento, chamar algum processor e depois marcar como processado. processado. Inclusive, eu acho que precisamos verificar aqui, event. Processed. Na verdade, a gente não tem ele aqui. Talvez seria interessante a gente fazer uma busca só por eventos não processados. Find event of id event of id not unprocessed como a gente não tem basicamente dentro do Domain Event se ele foi processado ou não, então é interessante a gente já buscar por ele não processado. Então, where eventId and process igual a false. Beleza. Então, isso já mata o nosso tema aqui. E aqui no nosso teste, eventMediatorTest, a gente só vai ter

**[01:40]** que registrar isso aqui. Show de bola. Então, o que a gente vai fazer agora? A gente vai criar a estrutura de Observer. Então eu vou criar um package de novo chamado Observer. E aí eu vou colocar aqui dois caras. O Publisher. Pode ser chamado de Publisher. Pode ser chamado de Subject. Tanto faz. Lá no próprio site do Refactoring Guru, em algumas implementações se chama de subject, em algumas implementações se chama de publisher, tanto faz. Eu, particularmente, o publisher acaba ficando mais semântico, você acaba publicando eventos, mas eu acho que o subject também é interessante, principalmente quando a gente Fala de Observer, tá observando Algum tipo de Assunto Mas Tanto faz, né Vou criar aqui, então Como Subject É Vou criar aqui, então, como subject. E aí, o que é o nosso subject?

**[02:53]** O nosso subject é, basicamente, ele tem um assunto, ele é o responsável por publicar eventos, ele é um cara de um assunto XPTO que tem as pessoas que querem escutar. Então, ele vai mapear os subscribers dentro dele. Então, ele vai ter aqui um Private Final. Antes de fazer, a gente precisa ter o subscriber aqui. Então, Subserver. o Subscriber aqui, então... Subs... Subs... Observer... Já tem o Observer aqui... Ou então acho que o nome Subscriber fica mais interessante, eu acho.

**[03:47]** E o Subscriber está interessado em ouvir um tipo de evento. E ele até pode filtrar para ver se ele tem interesse nesse evento ou não. Então ele vai receber esse evento. Ah, ele é uma interface, e ele vai processar void on event, ele vai processar esse evento, então a gente vai deixar ele maleado assim do teste aqui, porque a gente vai criar um subject meio mais genérico né o subjeto na verdade vamos chamar de publisher mesmo acho que fica mais interessante então publisher do tipo t ele tem na verdade ele não é uma interface ele é uma classe ele tem private final subscribers aqui dentro dele então subscribers esse cara ele começa sem nenhum então ele tem uma lista de subscribers meu ArrayList beleza ele vai ter também public void publish void publish event

**[05:28]** onde ele vai iterar basicamente pelos seus subscribers subscriber de t sub subscribers if sub.subscribers if sub.test event, ou seja, se ele falar que ele está interessado nesse evento, sub.onEvent e aí basicamente a gente processa ele. E o que a gente deve fazer aqui, só pra ficar mais seguro...

**[06:15]** Na verdade, acho que isso é suficiente. O que a gente pode só fazer aqui é pôr um try e por um catch, porque se algum subscriber na hora de processar, rolar algum erro, a gente simplesmente vai ignorar esse cara e vai deixar os outros processarem. Então, vai ser ruim se um cara que recebeu um erro, ele simplesmente ofuscar o problema aqui. Inclusive, na verdade a gente até pode retornar aqui igual a false ou igual a true então igual a true success igual a false return success return Return Success Return Success Então, o primeiro que vier aqui Processar Acabou, né?

**[07:54]** Matou o nosso problema Então Processou Deu bom É Beleza, então aqui agora a gente vai injetar esse cara e tem um faltou um método aqui, que é void register e ele vai receber um subscriber subscriber e ele vai receber um subscriber subscriber giz.subscribers.add subscriber aqui então beleza, temos o nosso método de registrar temos o método de publicar um evento notificado subscribers e tá bonito, tá bacana. Então, agora a gente basicamente precisamos trazer, injetar aqui o nosso Private Final Publisher de Domain Event, Domain Event de domain event domain event publisher vamos até colocar ele aqui file logis.requires.no e aí a gente vai basicamente ponto publisher event result vai result if result throw

**[09:35]** internal error created to process event e aqui um porcentagem é formate event id então se não processar com sucesso vai dar um erro, vai retornar que retornou falso, a gente vai lançar uma exceção e boa, então a gente vai quebrar aqui no meio o fluxo. Show de bola, então vamos lá, agora o que a gente precisa fazer é o seguinte, a gente pode adicionar um testezinho aqui no... criar um testezinho para o nosso publisher, publisher test, extends publisher with generic subscriber teste aqui então o nosso publisher, pra testar a gente não precisa fazer o teste real com o subscriber real o subscriber é uma interface, então a gente pode testar isso aqui com o que a gente achar mais fácil, então eu vou criar um Publisher do tipo, sei lá, inteiro. um generic record

**[11:29]** generic subscriber aonde ele tem uma lista de saladinhos inteiros e vals aqui implementa subscriber de inteiros e aí o teste aqui é true melhor, o teste é iv mod de 2 igual a 0 então é vals ponto add event e na verdade só fazer o seguinte, e aí aqui a gente vai ter a nossa lista assim integerValves e o que a gente vai fazer, vamos criar um register newGenericSubscriber aonde ele vai ver se é par em uma list e a gente vai ter o que

**[13:11]** é ímpar, então diferente de zero aqui, então a gente registrou um par e registrou um ímpar, então isso aqui a gente até colocava alguma variável, então even isso aqui é o odd. Então, quando a gente executar publisher.publisher, assertions assert equals 1 odd.vals.size e 0 pro do event. e vem o .valse se a gente publicar o 2 ele vai ficar um a um aqui então vamos lá, vamos fazer o nosso teste e ele passou com sucesso então já fizemos o nosso teste, nosso teste já está bacaninha agora a gente pode já ir para o próximo a fase que agora que a gente criou essa estrutura de publishers e subscribers a gente pode ir para a próxima fase que é fazer de fato a configuração desse cara então configurar um publisher de domain event que inclusive que inclusive a gente pode até já fazer aqui ó domain event publisher, nem precisa ser ali, poderia ser até aqui na verdade

**[14:59]** no nosso web server publisher de domain event WebServer. Publisher de DomainEvent. DomainEvent Publisher. Return New Publisher. Por enquanto ele está vazio. Mas já já a gente vai adicionar. Coisas nele. Bacana. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes e implementação do event mediator](../m20-cdc-event-processor/f335-m20-a03-testes-e-implementacao-do-event-mediator.md) · [Implementação dos subscribers de adicionar e remover do grupo de subscribers](../m20-cdc-event-processor/f335-m20-a05-implementacao-dos-subscribers-de-adicionar-e.md) →
