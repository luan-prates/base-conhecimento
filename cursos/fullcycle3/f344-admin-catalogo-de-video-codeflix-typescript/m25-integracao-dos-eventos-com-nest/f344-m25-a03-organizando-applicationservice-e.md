---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração dos eventos com Nest"
aula: 3
titulo: "Organizando ApplicationService e DomainEventMediator"
duracao: "10:52"
status: transcrita
conteudo_id: 12171
video_id: "7f8487a4-7f60-4b29-a6f6-6277add7ace4"
temas: []
---

# Organizando ApplicationService e DomainEventMediator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração dos eventos com Nest](f344-m25-integracao-dos-eventos-com-nest.md)

← [Primeiro exemplo com a lib de eventos do Nest.js](../m25-integracao-dos-eventos-com-nest/f344-m25-a02-primeiro-exemplo-com-a-lib-de-eventos-do-nest-js.md) · [Registrando handlers](../m25-integracao-dos-eventos-com-nest/f344-m25-a04-registrando-handlers.md) →

## Transcrição

**[00:00]** Continuando a nossa saga aqui no CodeFlix, assistindo o catálogo, e continuando a nossa saga aqui na organização dos nossos eventos, nós temos o Domain Event Mediator, que obviamente é um gerenciador de eventos, que depende do Event Emitter 2, e no momento ele está lá no Shared Module. E tendo em vista agora que nós temos o módulo de eventos, ele não está no lugar adequado. Nós temos que mover ele lá para o módulo de eventos, e isso vai acabar causando algumas mudanças na nossa aplicação. Então, estou reservando essa aula para poder fazer esses ajustes e deixar isso bem claro para vocês. Então, bora lá para o VS Code.

**[00:45]** Ele está presente, então, aqui no Shared Module, e ele tem que ser transportado lá para... porque ele tem que ficar no lugar onde ele deveria, aquela história do Uncle Bob lá no Clean Code. Deixem as coisas onde elas deveriam estar, onde faz mais sentido elas ficarem. Então, nós vamos tirar... por isso que eu tinha registrado ele aqui antes, porque eu não queria criar esse módulo de eventos ali e confundir as coisas. Então, eu vou deixar esse Fake Service aí, sem problema nenhum. Então, nós vamos registrar aqui o nosso Mediator. E aqui vem a questão do Event Emitter 2. Nós passamos a instância dele direto aqui, mas agora nós vamos...

**[01:40]** fazer aqui um Easy Factory, que eu recebo a instância do Event Emitter. Vamos até deixar... Event Emitter... Recebe Event Emitter 2. E eu vou pegar o Event Emitter, porque a gente não tem lá o Decorator Injectable nos nossos... artefatos do Core. Então, beleza. Aí, aqui do Shared, eu posso retirar essa parte. Então, olha que interessante isso. Nós estamos deixando que o Nest crie esse Event Emitter para a gente, para que ele cuide também de achar os ouvintes.

**[02:29]** Então, nós já vamos ter aqui essa parte burocrática resolvida pelo próprio Nest. Mas aqui no caso desse Domain Event Mediator, eu tenho que tomar cuidado, porque ele vai precisar ser acessado em outros lugares. Então, eu tenho que exportar ele aqui. Como a intenção desse Event Module é ser global, esse cara aqui, na verdade, o Domain Event Mediator ser global, eu tenho que acessar ele, por exemplo, no Shared Module aqui. Então, eu tenho que colocar global. Não preciso de criar uma outra instância do Domain Event Mediator.

**[03:14]** Mas aqui tem um problema. Isso é falado muito lá no livro do Clean Code do Uncle Bob. É que nós temos a dependência entre os componentes da aplicação. E esses componentes é uma palavra bem abrangente. Nós podemos mudar esses componentes por módulos. Ao fazer essa mudança aqui, acaba que o Shared Module vai ser dependente do Event Module, porque nós temos aqui o Application Service. E o Shared Module, como sendo um módulo de suporte, que dá todo o suporte aqui para a aplicação do Nest, isso aqui é um problema de dependência.

**[04:02]** Ele não deveria ser dependente dos eventos, e tem que ser o contrário. Se o evento quiser usar alguma coisa lá do Shared, tem que ser assim, senão vai complicar na hora de a gente testar e a nossa aplicação ir crescendo. Então, como que é resolvido esse conflito aqui? Se eu tenho que usar o Domain Event Mediator como dependência do Application Service, então, eu crio um módulo, agora justifica criar um módulo para esse Application Service. Então, eu vou fazer o seguinte aqui. Então, eu vou criar. Vou fazer um Nest. O problema é que o nome do módulo...

**[04:54]** Vou chamar ele, porque a gente tem o Application Module. Por enquanto eu vou deixar, vou chamar ele de App mesmo. Mas é um nome que não estou 100% satisfeito. Então, aqui vai ser App Module. Aí vai ser global, porque a gente vai fornecer, o que tem aqui dentro de forma global, vai ter somente esse cara.

**[05:43]** Então, Providers, mando ele para cá, vai importar o que a gente precisa. E o scope. Maravilha. Aí agora, eu vou retirar esse cara daqui, o App Application Service também não estará mais presente aqui. E agora, estará mais presente aqui. E pode tirar esses três caras. Está bom que o módulo fica menor. Agora, esse nome aqui não está legal, porque eu vou ter dois App Modules.

**[06:33]** Amanhã eu vou mudar isso aqui. Mas deixa só eu fazer aqui a exportação do Application Service. Tá. É até mesmo o nome. Esse nome aqui vai dar conflito, porque não vai dar nem para fazer o import dele. Vamos mudar esse carinha aqui. Vamos pensar no nome. App Service A gente pode colocar que já tem um App Module.

**[07:25]** Eu vou chamar esse cara de Use Case Module. O que a gente está coordenando aqui seria a Use Case. É ficar o nome no mínimo mais claro. Eu tenho o Application Service ali. Aqui muda para Use Case Module. Até fica um módulo para poder gerenciar as coisas dos Use Cases. Ele vai mudar aqui. Colocou ali embaixo. Pode ser que como ele depende de coisas do Event Module, pode ficar depois, mas isso não vai ter influência aqui para o Nest.

**[08:13]** Beleza. Nós temos o nosso Application Service aqui. Dentro de eventos, registramos. Deixa eu ver se eu exportei nos dois lugares. Exportei aqui o Application Service. Beleza. Agora, a gente fez uma mudança aqui. Substancial na aplicação tem que rodar o Start Dev para ver se tem um teste que quebrou esse Helper que a gente está pegando aqui. Dentro desse Use Case.

**[08:58]** Na verdade, por causa do mesmo nome, ele acabou quebrando. Pronto. Aqui ele pega do AppModular para poder gerar aquele Start App que é usado nos testes End-to-End. E vamos ver que mais que quebrou aqui. Aqui também quebrou. Essa mudança minha é um teste para cardíaco, né? Agora sim voltou.

**[09:44]** Vou pegar o log aqui, se tinha mais alguma coisa errada. No AppMod está certinho. Beleza. Então, vou até brincar aqui com os Endpoints só para ver se está funcionando, tudo bonitinho. Vou criar a categoria. Vou tentar criar um vídeo aí que tem mais coisas envolvidas. Cadê o Endpoint? Está criando o vídeo. Show de bola. Mas a gente ainda vai disparar aqui os eventos depois para ver se está tudo ok, mas show de bola. Então, agora nós temos o módulo de eventos que tem lá o Domain Event Mediator registrado nele. E o módulo aqui de Use Cases que nós registramos esse AppCert e pode registrar outras coisas também diferentes a isso.

**[10:34]** Eu poderia ter um outro nome também se eu encontrasse um nome melhor. Maravilha, pessoal. Então, na próxima aula nós vamos agora listar os ouvintes e ver de fato os eventos de domínio funcionando que vai ser bem interessante. Então, é isso aí. E até a próxima.

---

← [Primeiro exemplo com a lib de eventos do Nest.js](../m25-integracao-dos-eventos-com-nest/f344-m25-a02-primeiro-exemplo-com-a-lib-de-eventos-do-nest-js.md) · [Registrando handlers](../m25-integracao-dos-eventos-com-nest/f344-m25-a04-registrando-handlers.md) →
