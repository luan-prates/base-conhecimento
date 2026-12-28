---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração dos eventos com Nest"
aula: 2
titulo: "Primeiro exemplo com a lib de eventos do Nest.js"
duracao: "09:57"
status: transcrita
conteudo_id: 12170
video_id: "24c6e8f0-87e4-4751-931f-dd4cb382f4d5"
temas: []
---

# Primeiro exemplo com a lib de eventos do Nest.js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração dos eventos com Nest](f344-m25-integracao-dos-eventos-com-nest.md)

← [Como vamos integrar os eventos de domínio com o Nest.js](../m25-integracao-dos-eventos-com-nest/f344-m25-a01-como-vamos-integrar-os-eventos-de-dominio-com-o.md) · [Organizando ApplicationService e DomainEventMediator](../m25-integracao-dos-eventos-com-nest/f344-m25-a03-organizando-applicationservice-e.md) →

## Transcrição

**[00:00]** Salve das belezas, conte nossa, saiba que o nosso code fixer está escrevendo o catálogo. Na última aula nós entendemos a dinâmica aqui desse capítulo, nós vamos fechar tudo o arco aí com a integração dos eventos de domínio. Nessa aula nós vamos utilizar aquela base ali do próprio Nest para poder lidar com Event Emitter que eu falei na aula passada. Então, vamos aqui para o... o browser. Eu vou já pegar aqui como colinha a instalação do pacote. A gente vai instalar esse cara, não precisa do menos menos. Feio e violinho. E deixa ele fazendo a instalação. Aí ele vai ter um módulo para ser importado.

**[00:50]** Toda vez que a gente vê esse for root, significa que vai estar habilitando alguma coisa de forma global. Então, aquela é a recomendação da documentação do Nest. Mas a gente já está em um nível bem mais avançado aqui de entendimento de como as coisas funcionam. Nós podemos ter determinado tipo de controle e querer fazer algumas configurações a mais sobre essa questão de lidar com eventos que não precisam ser ligados apenas a eventos de domínio. Eu posso lidar com outros tipos de eventos. Eventos de domínio é um tipo de evento que a nossa aplicação está trabalhando. Então, eu não quero colocar ele exatamente aqui no appmod. Eu quero criar um módulo para ele. Então, vamos fazer aqui o seguinte. Vamos pedir para o Nest criar um novo módulo, que eu vou chamar de eventmod.

**[01:42]** Colocar... Acho que é melhor colocar só event, depois eu mudo o nome da pasta. Porque senão ele vai colocar eventmod e mod. Então, eu mudo ele para cá. Deixa ele fazer o refactor dele ali. Aí, vamos colocar que eventos estaria depois do shared. Aí eu vou mudar isso aqui para eventmod. Nós temos aqui o nosso arquivo. Ele já fica ali certinho. Então, eu vou chegar aqui em imports. E vou colocar o event emitter mod for root.

**[02:31]** Então, protegemos essa declaração aqui. Agora, a gente sabe que tudo está concentrado. Todas as configurações ficam aqui. Ficam soltas aqui dentro do appmod. O appmod, quanto mais limpinho tiver, melhor vai ser. Então, quando ele faz esse registro aqui, ele vai ter um serviço do event emitter 2, de forma global, disponível no container de serviços. E aí, seria muito chato a gente ter que ficar fazendo a chamada desse cara, e passar a classe ali. Teria que arrumar um modo melhor para poder fazer o registro. Porque, veja só, na hora que eu falar assim, aconteceu um evento específico, aqui aceita, sim, uma função.

**[03:23]** E se eu tiver uma classe, então eu teria que passar essa função que vai aceitar os dados do evento, chamando a instância do serviço.handle. Seria muito chato. Isso aqui seria muito ruim de manter. Imagina uma aplicação com vários eventos. Então, nós temos o decorator, como eu já falei na aula passada. Aí, a gente pode brincar com isso aqui. Pode ser até aqui dentro mesmo. Vamos colocar aqui um fake-service.ts Então, vamos criar uma classe com esse cara, só para ver isso acontecendo. Então, eu coloco um injectable aqui.

**[04:09]** É um serviço convencional do Nest. Eu tenho que registrar ele em algum lugar. Mesmo que eu tenha esse event-emitter-module aqui, dentro desse módulo, os ouvintes podem estar em qualquer outro módulo. Eu vou explicar como que isso vai funcionar. Como que ele faz essa captura. Inclusive, aqui eu tenho que fazer um export. Então, fake-service. Aí, aqui eu vou criar um método qualquer que eu queira lidar com o resultado do evento em si. Então, eu coloco um handle, por exemplo. E aqui em cima vai um onEvent, que importa ali do pacote.

**[05:00]** E eu coloco aqui o nome do evento. Pode ser lá o nome da classe, pode ser qualquer coisa, mas tem que ser uma string. E aqui, como parâmetro, eu recebo os dados do evento. E vamos fazer só um console.log aqui. Que é o teste que a gente está fazendo. Beleza. Aqui eu já registrei fácil, porque eu já estou com esse módulo vazio, não quero mexer nos outros. Mas quando a gente registra esse for-routing, ele vai usar o Reflection Metadata, que é muito utilizado com os decorators. Ele vai fazer um rastreio geral em todos os módulos do Nest procurando serviços que tenham o onEvent.

**[05:49]** Então, você pode espalhar isso aqui para qualquer lugar. Ele vai rastrear tudo. Então, ele já vai registrando isso. E lançou o evento, você já recebe. Então, olha só como é simples. Agora, vamos fazer aqui uma brincadeira. Vamos pegar aqui a própria categoria. A gente pode declarar aqui uma rota. Vamos colocar uma rota GET lá embaixo. Ou melhor, vamos fazer isso aqui. Deixa a categoria OK. Vamos criar um controller que é melhor. Vou colocar aqui um fake.controller.ts export GlassFakeController Aí aqui em cima vem o controller.

**[06:52]** O controller, vamos colocar aqui fakeEvent. E aqui uma rota GET. Então, quando eu disparar essa rota GET aqui, vamos colocar assim, expectEvent. O que eu vou fazer? Eu vou disparar o meu evento. Então, eu preciso receber aqui como injeção de dependência o EventEmitter que é do tipo EventEmitter2. O serviço está registrado exatamente com o nome da classe. Então, quando chegar aqui, eu faço o emit aqui.

**[07:37]** Aí, como que eu fiz aqui? Está teste, né? Então, está certinho aqui. Ele emite qualquer coisa. Vou colocar assim data dados dos eventos. Aí, no caso, esse emit é síncrono porque eu tenho o emit async. A gente já viu isso aqui. Então, beleza. Maravilha. Agora, vamos brincar aqui com o API.http. Então, eu vou fazer um GET para colocar o host na porta 3000 barra fake... Como que a gente colocou? FakeEvent.

**[08:24]** Maravilha. Então, eu tenho que registrar o controller. Estou esquecendo. Então, controllers fakeController Futebola Aconteceu um erro. Vamos ver o que aconteceu aqui. Ah, tem o caso aqui do... que eu estou retornando esse esse stringzinho aqui. Vamos colocar pelo menos um OK="true". Que ele não está... Aquele oper interceptor, né? Quando ele viu ali que tem uma string, ele zicou.

**[09:10]** Mas não deu errado, não. Agora sim. Vamos ver o que aconteceu aqui agora. Está vendo? TestEvent. Dados do evento. Então, eu tenho um lugar que está disparando o evento que está se comunicando com outro lugar que ele não tem nem consciência que é o listener. Esse cara aqui seria o nosso listener. Mas ele acaba sendo um serviço do próprio Nest. Então, vai ser assim que a gente vai trabalhar com os nossos eventos. Mas claro que vai envolver mais coisas porque eu tenho que pegar esse evento em Mirror, jogar lá para o Mediator, mas a gente vai fazer todas essas adaptações. Eu queria mostrar essa primeira parte aqui para poder ficar claro o que a gente está fazendo de fato. Então, pessoal, vamos seguir na nossa saga.

**[09:56]** É isso aí e até a próxima.

---

← [Como vamos integrar os eventos de domínio com o Nest.js](../m25-integracao-dos-eventos-com-nest/f344-m25-a01-como-vamos-integrar-os-eventos-de-dominio-com-o.md) · [Organizando ApplicationService e DomainEventMediator](../m25-integracao-dos-eventos-com-nest/f344-m25-a03-organizando-applicationservice-e.md) →
