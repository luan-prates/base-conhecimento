---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Orquestração de eventos na camada de aplicação"
aula: 4
titulo: "Criando serviço para gerenciar regras de negócio de aplicação"
duracao: "11:14"
status: transcrita
conteudo_id: 12154
video_id: "07af0b81-8f31-43ac-9614-111d85d7ab9f"
temas: []
---

# Criando serviço para gerenciar regras de negócio de aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Orquestração de eventos na camada de aplicação](f344-m23-orquestracao-de-eventos-na-camada-de.md)

← [Impedindo duplicação de publicação de eventos](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a03-impedindo-duplicacao-de-publicacao-de-eventos.md) · [Teste de unidade do serviço de aplicação](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a05-teste-de-unidade-do-servico-de-aplicacao.md) →

## Transcrição

**[00:00]** Salve, Dez. Beleza? Continuamos aqui no nosso CodeFlix, assistindo o catálogo. Agora que nós já temos o nosso Domain Event Mediator ali melhorado, nessa aula nós vamos acabar criando o Application Service, que vai lidar com ele como um Utilifier que a gente vai entender o porquê desse Application Service. Então, eu já quero ir logo para o VS Code para poder brincar um pouquinho com o Domain Event Mediator. Vamos supor que a gente estivesse ali no caso de uso de upload dos vídeos. Então, eu recebo esse cara. A questão é, aonde que eu vou usar ele? Eu tenho que usar ele aqui antes que o meu commit aconteça. Eu não posso porque os eventos que vão ser propagados aqui, isso aqui é muito importante que você entenda.

**[00:55]** Isso é muito importante. Os eventos que vão ser propagados aqui no momento são eventos que vão ser ouvidos por outras partes dessa aplicação. Então, eu tenho que garantir que o UnitedFuelwork garanta a consistência também do que vai ser executado lá nos listeners e eu posso ter transações acontecendo. Então, imagina que aqui ele abriu o begin. Aqui vai ter o commit. Eu não posso fazer isso aqui. Eu não posso publicar aqui porque na hora que publicar aqui, se eu tiver um listener, dois e terceiro sendo executado e se algum deles falhar, eu perdi em consistência, eu não consigo reverter isso.

**[01:51]** Então, o lugar correto, se eu fosse trabalhar aqui, seria colocar um await aqui e aí aqui eu coloco o meu publish desse agregado. Se tem esse agregado, faço o publish dele. Tem que colocar um await aqui. Então, eu posso ter 100 ou 20 sendo executados e eles vão estar sob o domínio do UnitedFuelwork. Isso aqui é essencial, mas eu posso trabalhar dessa maneira Eu posso trabalhar dessa maneira, mas eu prefiro criar um Application Service justamente pelo seguinte. Ele vai tornar mais fácil o uso aqui desses eventos. A gente nem vai ficar se preocupando em fazer isso.

**[02:37]** Então, o que eu vou acabar fazendo aqui? Na parte de shared, nós vamos ter um cara chamado application.service.ts e ele é um serviço de aplicação. É complicado falar aqui serviço de aplicação, a gente está imaginando ali a classe que está executando a nossa regra de negócios, mas ele é como se fosse um auxiliar para a camada de aplicação, para a execução, para a consolidação das regras de negócios. A gente vai ver o que esse cara vai fazer. Deixa eu colocar o export aqui. Então, eu vou ter um construtor, vou receber aqui duas coisas. O eventOfWork e recebo o domain eventMediator.

**[03:31]** Aqui eu tenho que colocar a classe. Aí nós vamos ter aqui um método start e eu vou chamar o eventOfWork.start. E aqui tem uma promessa, eu preciso colocar aí sim que é o html, mas por que ele está encapsulando isso? Isso aqui não está tornando mais complexo? Não seria melhor chamar o start quando eu precisasse aqui? A gente tem que imaginar o serviço de aplicação adicionando várias camadas de controle. A gente pode adicionar logs e várias outras... Vários outros artefatos necessários aqui. Vamos supor que eu precisasse rastrear o que está sendo executado, eu poderia colocar um serviço de log.

**[04:23]** Eu coloco aqui, vou iniciar alguma... Vamos supor que eu queira medir o tempo de execução ali, fazer o rastreamento das carries e tudo mais, eu poderia criar um serviço XPTO aqui e começar a executar alguma coisa. Então, esse start, no momento, ele só tem o eventOfWork, mas ele pode ter mais coisas para que a gente possa coordenar a execução do que a gente quer. Então, se eu tenho um start, eu vou ter um finish. E aqui no finish que vai ser o gran finale dessa história. Porque é aqui que a gente vai disparar os eventos, a gente vai fazer tudo aqui. Então, a primeira coisa, eu quero pegar todos os agregados, quero pegar todos os agregados lá do eventOfWork.

**[05:17]** Agora tudo vai se amarrar. Então, tenho todos os agregados. Aí, para cada agregado que eu tiver na minha coleção de agregados, a gente vai chamar o mediator, fazendo um publish, passando esse agregado. Lembrando que isso aqui tem que ser um await, que a gente quer que cada um seja executado de forma sequencial. Beleza. Então, aí depois disso, que eu vou chamar o this eventOfWork.commit. Então, tudo que é executado aqui para cima está garantido pelo nosso modo transacional. Se eu precisar reverter, pronto.

**[06:05]** Então, se eu precisar reverter, eu tenho aqui um fail. Aí eu faço aqui o rollback. E aqui também eu poderia acrescentar outras coisas necessárias para poder tunar a minha camada de aplicação. Para não ficar chamando esses métodos, a gente vai substituir o eventOfWork por esse applicationSets, a gente pode fazer a mesma coisa do do. Olha só. Eu vou fazer um runSync. Ou melhor, um async run, eu falei o contrário. Recebo aqui um callback, que vai ser uma promessa que pode retornar alguma coisa, se eu quiser.

**[06:50]** Então, a gente vai colocar aqui um generic. Então, aqui eu retorno o resultado dessa própria promessa. Então, primeira coisa, a gente faz await start. O Copilot já captou aqui a ideia. Primeiro eu faço o start e depois eu tento executar dentro do trycat o meu callback. Se aconteceu tudo certo, então eu faço o finish e aqui eu posso fazer o return. Na verdade, eu até posso fazer o return assim. Melhor. Não, finish, eu estou confundindo o result. Ele tinha colocado o set, porque eu peguei aqui o resultado do callback, aí eu retorno esse resultado.

**[07:38]** Se, caso, aconteceu um erro, a gente vai fazer um throw nesse erro, mas antes eu faço aqui a falha para ter o rollback. Então, olha que interessante agora o que vai acontecer. Eu troco isso aqui para o callback. Eu troco isso aqui para appService, vou chamar com nome menor, então aqui eu tenho applicationService e eu posso colocar ele aqui e faço um run. Aqui. Como também se eu quisesse coordenar tudo isso aqui, eu poderia também fazer um run. A gente poderia circular toda essa galera.

**[08:27]** Uma vez que o nosso applicationService tem mais coisas, tem rastreamento, tem logs, tem outros comportamentos, eu poderia circular tudo isso aqui pelo run. Então, eu conseguiria rastrear todos os erros que estavam acontecendo e fazer outras coisas que foram necessárias, mas aqui no final já é suficiente, porque ele vai chamar lá o inactive work, vai adicionar o agregado da camada do report. Então, olha quantas camadas a gente já está tendo aqui agora, mas então eu faço e ele já vai disparar os eventos. Então, não preciso aqui do inactive work, ao rodar os testes tem que quebrar, porque... A gente não vai quebrar, porque não tem teste desse cara aqui exatamente. A gente acabou criando, foi das imagens aqui.

**[09:15]** Aqui também eu poderia usar o appService. A questão que tem que ficar clara é que a partir de agora, toda vez que eu for lidar com use case, eu sou obrigado a usar esse applicationService? Não. Ele é uma opção que eu posso utilizar para ajudar na coordenação das minhas regras de negócio. Lide sempre com essa maneira de pensar. Ele é uma opção. Então, eu posso ter ele aqui apenas nesse caso de uso, que vai ser o caso de uso que vai disparar. A gente vai ver isso depois, vai acabar desencadeando o evento lá para o AppChemQ.

**[10:02]** E nos outros casos de uso, não. Tem problema nenhum. Ah, eu posso, então, até lá o meu createCategory lá do jeitinho que ele era antes. CreateCategory useCase, que não tem Unit of Work, que não tem nada. Só está usando aqui a repositória? Sim. Ah, eu quero padronizar para todo mundo? Ok. Eu prefiro usar exatamente só o que é necessário. Colocando lá Unit of Work ou algo do tipo... A gente nem tem uma lib de Unit of Work, não tem necessidade nenhuma. Não vai acabar abrindo o modo transacional desnecessário, enfim. Então, está aqui o nosso Application Service. Na aula seguinte, ainda eu quero testar esse cara para poder deixar bem claro tudo isso que a gente fez aqui nessa aula.

**[10:50]** Mas esse aqui é o gran finale, onde nós pegamos todos os eventos, ou melhor, pegamos todos os agregados para poder capturar todos os eventos e publicamos todos os eventos com o nosso mediator. Deixa eu ver se eu esqueci mais alguma coisa aqui. Depois a gente vai acrescentar outras coisas, que são os eventos de integração, mas vamos esse assunto para a frente. Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Impedindo duplicação de publicação de eventos](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a03-impedindo-duplicacao-de-publicacao-de-eventos.md) · [Teste de unidade do serviço de aplicação](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a05-teste-de-unidade-do-servico-de-aplicacao.md) →
