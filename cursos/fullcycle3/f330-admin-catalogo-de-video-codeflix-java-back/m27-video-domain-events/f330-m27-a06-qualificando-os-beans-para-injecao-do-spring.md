---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 6
titulo: "Qualificando os beans para injeção do spring"
duracao: "05:47"
status: transcrita
conteudo_id: 10074
video_id: "62e42420-c58f-427c-ad13-830d03c3244f"
temas: []
---

# Qualificando os beans para injeção do spring

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Adicionando a configuração de beans](../m27-video-domain-events/f330-m27-a05-adicionando-a-configuracao-de-beans.md) · [Automatizando setup do rabbitmq com amqp admin](../m27-video-domain-events/f330-m27-a07-automatizando-setup-do-rabbitmq-com-amqp-admin.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai retomar esse problema aqui que eu estava apresentando pra vocês pra ensinar pra vocês uma parada nova com Spring, como qualificar o bin que eu quero injetar quando esse bin tem múltiplas vezes no contexto do Spring. Então eu dei um tapinha aqui no meu, na minha, no meu interagir, eu arrumei o meu run aqui, as propriedades que eram necessárias, as credenciais da Google Cloud, e coloquei também o projeto e rodei a aplicação, ó, vamos ver aqui ó, tá vendo? Application failed to start, por quê? Parameter zero of method QueueName, que é esse aqui, então este método, este parameter zero, é, nessa classe required a single bin, but two were found, ou seja, ele quer um QueueProperties, mas existem dois QueueProperties aqui no ClassPath, o Spring não sabe quem que ele vai injetar, uma abordagem é copiar o nome aqui, deixa eu até conferir se essa abordagem ainda é válida, mas, ó, com o nome do parâmetro dando exatamente o match do nome do bin, eu acredito que é uma maneira que funcione, né, vamos conferir agora aqui, beleza, é uma maneira que funciona, então maneira, forma número um, o nome tem que dar match exatamente igual, ah, mas só aqui, pô, e se eu não quiser, ou tiver um typo, quais outras alternativas eu posso fazer, bom, alternativa número dois, que é a mais comum,

**[01:45]** é usar o qualifier, tá, qualifier, e aí você passa o nome aqui dentro, ó, e o nome tem que ser exatamente igual ao nome do bin, então, deixa eu executar o projeto aqui, vocês vão ver que ele vai subir de novo, porque a gente tá falando, ó, que este bin aqui pertence a este qualificador aqui, né, a este nome de bin aqui, então, ó, o projeto subiu de novo, started, qual a opção número três, e a que eu mais gosto, na verdade é a opção 2.1, tá, 2.1, é a dois punada, é isolar estes qualifiers dentro de outras annotations, né, a gente pode criar anotações customizadas no Spring, então, como que eu gosto de fazer, eu gosto de vir aqui, dentro de configuration, eu vou injetar aqui um novo pacote chamado annotations, e aqui eu vou criar uma annotation, né, um javaclass do tipo annotation, chamada por exemplo, é, video created, e na verdade, vamos só, vamos renomear este cara para video created kiwi, ok, e aí, este cara, ele vai ter o qualifier aqui dentro, tá, só que aí, eu não, o nome aqui não precisa mais da magicombin, aqui eu vou colocar o que eu quiser, então, eu vou colocar o mesmo nome da classe, inclusive, video created kiwi, e a gente precisa de algumas outras, alguns outros caras aqui para que a annotation funcione conforme a gente espera, a gente precisa do rotation policy do tipo runtime, e a gente precisa também de uma segunda

**[03:31]** annotation que é target, né, aonde que esta annotation pode ser usada, que é uma lista de target, que o primeiro dela é o field, depois, é, parameter, e depois method, beleza, eu já vou criar mais outras duas, que é a video created, video encoded, e a video event, e aí tem que sempre lembrar de mudar o nome do qualifier aqui, né, pro encoded também, beleza, agora eu tenho três annotations diferentes, como que a gente vai usar elas? Bom, ao invés de usar apenas aqui, né, a gente também vai precisar aqui, mas a gente precisa declarar elas com esse qualifier, então, aqui, por exemplo, que é a do video created, eu vou colocar video created kiwi, e aqui é a video encoded kiwi, e aqui, eu coloco video created kiwi, né, coloco o qualifier que eu vou dar o projeto, vocês vão ver que ele vai continuar funcionando, e agora eu tenho um qualifier com base em uma anotação que é bem menos erro prone, né, a forte tipagem vai fazer você gerir menos erro. Vamos esperar aqui, né, executar a aplicação, mas, ó lá, subindo, subindo,

**[05:15]** estartou, tá vendo? Então, funcionou, né, essa é uma excelente alternativa, que é uma alternativa de uma segurança, né, da própria linguagem, e é bem menos erro prone a um typo, por exemplo, então, eu gosto, eu gosto bastante, e a gente vai começar a usar bastante dessa forma, assim, para esses caras. Então, é isso, eu espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Adicionando a configuração de beans](../m27-video-domain-events/f330-m27-a05-adicionando-a-configuracao-de-beans.md) · [Automatizando setup do rabbitmq com amqp admin](../m27-video-domain-events/f330-m27-a07-automatizando-setup-do-rabbitmq-com-amqp-admin.md) →
