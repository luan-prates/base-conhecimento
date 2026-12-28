---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Domain Events"
aula: 5
titulo: "Formas diferentes de disparar os eventos de domínio"
duracao: "08:51"
status: transcrita
conteudo_id: 11978
video_id: "f54222d8-df8b-43c9-8793-03b6a60fed7c"
temas: []
---

# Formas diferentes de disparar os eventos de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Domain Events](f344-m20-domain-events.md)

← [Disparando eventos do agregado de vídeo](../m20-domain-events/f344-m20-a04-disparando-eventos-do-agregado-de-video.md) · [Implementando testes do agregado do video e test data builder](../m20-domain-events/f344-m20-a06-implementando-testes-do-agregado-do-video-e-test.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando a acessar o nosso CodeSix, nosso diminuindo catálogo. Na última aula, nós disparamos ali os eventos com o vídeo, né? Agora ficou... Acredito que ficou fácil o entendimento que eu tenho o evento, que é a clássica, pode ter ali os dados que eu necessitar, mas quando a gente tem os dados do agregado, a gente coloca ali o objeto de valor na íntegra e tal. Mas existem abordagens de como que a gente vai lidar com esses domain events. Então, quero abrir a cabeça de vocês, quero mostrar que existem outras formas de a gente lidar com o disparo desses eventos. Para isso, eu quero reverter aqui ao GitHub do Valdir Vernon, criador aí do Redbook e do DDD.

**[00:48]** Esse repositório aqui, esse IDDD Samples, é o repositório Java, que é a implementação do código que ele vai usando ao longo do livro. É um repositório que sempre eu estou consultando para poder relembrar determinados conceitos e verificar determinadas coisas que eu estou interessado. Eu vou abrir aqui o VSCode Online. Eu quero mostrar a abordagem que o Valdir Vernon utiliza em relação aos domain events. Ele vai utilizar uma interface também para a gente poder delimitar os eventos, mas ele utiliza...

**[01:34]** Aí já vem conceitos de Java, que eu não quero entrar aqui, mas ele acaba utilizando aqui a thread local para que cada processamento, cada chamada, cada requisição que está chegando ali vai ser executada em uma thread, e aí esse cara que ele vai ser executado por... É como se a gente estivesse utilizando ali aquele unit of work, como a gente fez, o scope requested. Então, ele gera ali uma instância para cada requisição, não tem conflito entre elas. Essa class que vai fazer a mediação dos eventos. Então, ele utiliza aqui um padrão Singleton para, se eu precisar usar ela em qualquer lugar da minha aplicação, faça que o get pegue a mesma instância.

**[02:25]** Mas a gente vai ver aqui dentro que não existe um apply ou um register por causa do evento. Ele não guarda aqui em cima nada para poder ter essa listinha de eventos. Ele já publica direto. A gente pode pegar um agregado de tenant. Deixa eu pegar um agregado aqui que ele tenha um evento. Em uma operação qualquer, ele vai lá e chama a classe, pega a instância dela e publica o evento. Está ali no passado. Então, todo mundo que já está interessado já usou aqui o domain event publisher para poder jogar o handler.

**[03:11]** Cadê o método aqui? A parte de subscribers, que são os handlers que cada um utiliza da forma que quiser. Então, todo mundo já tem que estar inscrito ali. Ele pega e já faz esse disparo. Então, tanto o próprio agregado que está disparando ou outros lugares na nossa aplicação já usaram esse cara e já se inscreveram ali para poder serem reativos, serem acionados quando aquele evento é disparado. Então, acionou aqui, ele já propaga para todo quanto é lugar. Então, é uma abordagem diferente da que a gente está utilizando. Por quê? O disparo local é interessante porque se eu já estou fazendo ali a operação local, eu já quero que eu não só registre o evento, mas que eu dispare ele também, mas somente para aquele agregado consumir.

**[04:09]** Mas outras partes da nossa aplicação vão ser notificadas depois. A gente vai ver isso depois. Essa abordagem eu gosto mais do que a do Vernon e eu vou explicar o porquê. Porque você vai tendo vários agregados ali na camada de aplicação que vão registrando os eventos. Eles vão sendo acionados lá com os eventos locais, tudo bem, mas a questão é comunicar outras partes do sistema que esses eventos estão acontecendo. Então, a gente vai tendo cada agregado com a sua listinha. Aí, cada agregado depois, lá coordenado pela camada de aplicação, a gente vai rastreando todos os eventos de cada agregado que foi modificado.

**[04:56]** E aí, eu vou disparando ele lá na camada de aplicação, coordenando também com o modo transacional, porque se eu tiver os rendas sendo executados, eles executaram coisas no banco de dados, eu posso simplesmente cancelar tudo com o modo transação. Eu posso chegar lá e fazer um rollback e tudo mais, não fazer o commit. Então, os eventos vão ser disparados para outras partes, tudo de uma vez só. Então, a gente consegue esse controle melhor. Agora, quando eu faço um apply e que ele já disparasse para outros lugares, você entende que fica mais complicado saber onde que esse evento vai trafegar e ter o controle sobre a regra de negócio que está acontecendo, porque vamos supor que eu esteja lá no application service, no caso de uso, não importa.

**[06:06]** Estou fazendo aqui um create qualquer. Se eu tenho o vídeo.create e aqui ele já está fazendo um disparo e alguém já vai mexer com o banco de dados aqui. Veja. Poxa, eu nem iniciei o modo transação aqui. Se eu quisesse fazer isso, eu teria que iniciar um transaction no unit of work aqui para poder coordenar. Seria uma forma de trabalhar, mas aí já começa a complicar mais a nossa vida. O que a gente vai acabar fazendo é, eu posso ter o agregado 1, posso ter a categoria lá, fazendo o que for.

**[06:52]** Aí nós vamos ter um serviço aqui que vai pegar, vamos chamar ele de application service. Ele vai fazer o commit de toda a nossa transação usando o unit of work. E aqui eu rastreio todos os agregados e vou disparando os eventos. Mas vai ser antes do commit final no banco, que aí se eu disparei o evento, alguém vai executar, ainda não executei o commit, eu consigo me recuperar, eu consigo desfazer tudo o que eu fiz facilmente. Então, a gente está criando uma fileira de eventos a serem disparados depois. Essa é uma abordagem. O que eu estou querendo dizer aqui é que a forma que o Hogwarner está utilizando não tem nada de errado.

**[07:44]** É uma abordagem. Eu já propago esse evento aqui. Mas lidar com eles de forma agregada, em fileira, vai permitir que a gente decida melhor como organizá-los para poder disparar, para poder desfazer coisas que a gente queira e tudo mais. Então, essa é a mensagem que eu quero deixar para vocês, que normalmente você vai ver essa maneira que a gente está trabalhando aqui, mas você pode pegar algum sistema que trabalha com a publicação direto e aí você tem que tomar mais cuidado para poder gerenciar isso. A gente pode falar que a vantagem de utilizar a maneira do Vernon que já dispara de uma vez, a gente já executa os Handlers, mas também é mais fácil, mas ela é perigosa.

**[08:36]** Inclusive, até vi aqui que o meu evento aqui está errado. Cadê o...? Depois eu conserto no commit para vocês. Mas show de bola, pessoal. Vamos seguir nossa saga. É isso aí e até a próxima.

---

← [Disparando eventos do agregado de vídeo](../m20-domain-events/f344-m20-a04-disparando-eventos-do-agregado-de-video.md) · [Implementando testes do agregado do video e test data builder](../m20-domain-events/f344-m20-a06-implementando-testes-do-agregado-do-video-e-test.md) →
