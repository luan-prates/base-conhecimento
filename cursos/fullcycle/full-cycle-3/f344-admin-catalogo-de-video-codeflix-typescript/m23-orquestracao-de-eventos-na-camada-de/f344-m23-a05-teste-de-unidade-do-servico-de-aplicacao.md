---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Orquestração de eventos na camada de aplicação"
aula: 5
titulo: "Teste de unidade do serviço de aplicação"
duracao: "10:48"
status: transcrita
conteudo_id: 12156
video_id: "307e7850-4906-44f5-9553-c8ad18381709"
temas: []
---

# Teste de unidade do serviço de aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Orquestração de eventos na camada de aplicação](f344-m23-orquestracao-de-eventos-na-camada-de.md)

← [Criando serviço para gerenciar regras de negócio de aplicação](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a04-criando-servico-para-gerenciar-regras-de-negocio.md) · [Criando módulo Nest do Video](../m24-video-api/f344-m24-a01-criando-modulo-nest-do-video.md) →

## Transcrição

**[00:00]** Saudades, beleza? Conte nossa, saiba que o nosso codicex está segurando o catálogo. Agora vamos criar um teste de unidade no Application Service pra poder garantir o comportamento primordial, avaliar se tá tudo ok. Mais pra frente, quando a gente registrar as questões do vídeo ali no NET e registrar tudo lá, nós vamos fazer algumas brincadeiras pra poder avaliar todo esse comportamento. Mas, por enquanto, vamos ver um teste bacaninha pra esse cara. Vamos fazer juntos esse teste justamente pra poder servir como mais uma aula de explicação pro funcionamento dele. Então, a gente vai ter aqui um application.service.spec.ts Aí vamos criar aqui um describing. Então, o nosso objetivo aqui não tá preocupado lá no funcionamento do event-of-work do C-colize. A gente já sabe que ele funciona.

**[01:08]** Então, aqui eu vou criar o event-of-work Como eu vou usar o before-each, a gente sempre coloca aqui as variáveis com let. Vou precisar do domem event-mediator e do application-service app-service, beleza. Então, aqui no before-each, nós vamos montar todo esse lego aí. Primeira coisa, vamos montar aqui o event-of-work Como eu falei que não importa o event-of-work, nós não temos aquele fake lá. O fake justamente é pra poder usar nessas horas.

**[01:56]** Então, beleza. Aí eu tenho que criar aqui o event emitter event-emitter vai ser igual a event-emitter2 Aí eu crio a instância do meu domem event-mediator passando o event-emitter. E no final das contas, o application-service passando o unit-of-work e o domem event-mediator. Ele tá falando ali que não está sendo utilizado em nenhum lugar. Beleza. Então, dado que nós temos aqui os métodos, vamos testando cada um. Primeiro o start. O start é simples, né? Vamos colocar um describe pra cada método, porque aí a gente pode separar bem Ele precisa Vamos colocar assim, oh, should call the start method of unit-of-work. É isso que a gente quer avaliar nesse teste aqui. Então eu posso muito bem fazer um spy, start spy, pegando ali o start do unit-of-work e aí eu chamo o meu start e depois vejo se ele foi chamado. Pronto.

**[03:20]** Já tá ótimo. Se ele foi chamado, a gente tem o unit-of-work testado e é mais que suficiente. Agora, vamos colocar o fail primeiro porque o fail é simples, né? Ele tem o rollback. Então a mesma história pro fail. Ele vai chamar ali o rollback Então eu faço um spy pra ele, chamo o fail e vejo se ele chamou o rollback. Maravilha. Aí o finish vem aqui no meio, vamos fazer ele agora. Então finish Agora o finish é mais elaborado, né? Tá. Como é que a gente pode fazer isso aqui?

**[04:20]** Eu quero ver se ele tá publicando aqui os eventos Vamos criar aqui um stub aggregate root, extend aggregate root. Ele vai exigir que eu implemente o entity id e o toJson. Eu vou até deixar dessa forma aqui, eu não quero implementar por enquanto não. A gente não tá preocupado com o toJson e com o entity id. Então eu quero ver aqui, ele precisa should call the produce method of event mediator e depois chamo o commit, né?

**[05:16]** and the commit method. Ele já fechou aqui não. Então vamos criar aqui a primeira coisa eu vou criar o meu agregado então. aggregate root é o agregado ali de cima. E aí eu pego o meu unit of work e faço o meu add aqui. Então eu quero fazer um spy no publish vou fazer um spy no unit of work a gente posta o finish e aí vê se o publish foi passado e se o commit foi passado. Mas aqui eu posso ver se ele foi passado. Foi chamado com o agregate root. Isso aqui é importante de verificar.

**[06:12]** Pronto. A nossa ideia é essa. Ver se ele foi justamente chamado aqui com o agregate root do for. Então a gente já testou o for tudo bonitinho. E por último nós podemos testar o run. Vamos colocar assim. Ele precisa start execute the callback finish and return the result. Então aqui isso aqui vai ter que ser um pouco mais elaborado né.

**[07:00]** Pra eu saber se ele executou o callback que eu vou passar, o copilot o copilot já pegou aqui a ideia do que eu vou fazer. Primeira coisa o callback que eu vou passar ele vai ser um jest fn em que a gente vai resolver aqui a função passando um valor qualquer. Que aí eu sei se ele foi executado e sei o retorno que vai acabar acontecendo. Mas aí eu quero fazer um spy no método start do application service no método finish. Então agora eu vou pegar aqui o resultado passando o callback pro run. Então primeira coisa.

**[07:48]** Expect. O start foi chamado? O callback foi chamado? O finish foi chamado? Vamos ver. Deu tudo certo. E aí por último eu verifico se o result é igual ao result. Maravilha. E aí eu posso agora fazer o callback, o rollback na verdade. Então should rollback enter the errors callback lançar um erro. Pode ser isso aqui. Então eu posso pegar o callback aqui de cima e ele vai ser uma promessa que eu vou rejeitar. Então eu vou colocar aqui reject value e posso colocar um new error.

**[08:52]** Test error. Aí eu quero fazer o spy do fail. Pra ver se ele chamou aqui que ele vai quebrar o comportamento. Então just spy on application service fail. Aí a gente já pode fazer assim. Expect application service run passando o callback. Então isso aqui vai acabar sendo uma promessa que eu quero ver se ela foi rejeitada com um passando um test error. Porque ele acaba, se eu passar somente a string aqui, ele verifica ali a mensagem. Então aqui fica um await. Passou, é só alinhar aqui e por último eu quero ver se um spy fail foi chamado. Então isso aqui garante o nosso comportamento.

**[09:56]** Então na hora que eu estou executando com run ele executa o callback primeiro, aí vai executando o finish cada ouvinte vai sendo notificado com os eventos e tudo isso pode usar as promessas tranquilamente lá. Aí depois que o finish, antes do finish acabar ele faz o commit com o end of work. Se aconteceu qualquer erro, fail e ele joga o erro pra cima. Então eu pego esse erro nas camadas mais exteriores. Pronto pessoal, fechamos essa parte aqui. Eu só não vou brincar com ela fazendo outras aulas, porque a gente já vai ver isso pra valer ali no nest, pra ficar mais interessante o nosso teste.

**[10:44]** Então vamos seguir nossa saga, é isso aí e até a próxima.

---

← [Criando serviço para gerenciar regras de negócio de aplicação](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a04-criando-servico-para-gerenciar-regras-de-negocio.md) · [Criando módulo Nest do Video](../m24-video-api/f344-m24-a01-criando-modulo-nest-do-video.md) →
