---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração dos eventos com Nest"
aula: 1
titulo: "Como vamos integrar os eventos de domínio com o Nest.js"
duracao: "04:26"
status: transcrita
conteudo_id: 12169
video_id: "603b5939-1e86-4fdc-99d3-a6ebd4551c01"
temas: []
---

# Como vamos integrar os eventos de domínio com o Nest.js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração dos eventos com Nest](f344-m25-integracao-dos-eventos-com-nest.md)

← [Criando endpoint para o upload dos arquivos parte 2](../m24-video-api/f344-m24-a10-criando-endpoint-para-o-upload-dos-arquivos-parte.md) · [Primeiro exemplo com a lib de eventos do Nest.js](../m25-integracao-dos-eventos-com-nest/f344-m25-a02-primeiro-exemplo-com-a-lib-de-eventos-do-nest-js.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando a nossa saga aqui do Old Flix, nossa admin do catálogo. Finalizado a API do vídeo, agora nós vamos ver várias coisas legais nos próximos capítulos e esse capítulo aqui vai ser muito legal exatamente por conta que nós vamos fechar ali o arco dos eventos, né? Os eventos de domínio que vão ser lançados e os ouvintes que podem ser disparados, porque ficou ali uma lacuna, né? Onde que a gente vai criar esses ouvintes, como que eles vão ser registrados, nós já temos aquele Domain Event Mediator ali, mas não tem nenhum lugar que a gente consiga registrar isso no momento. Então, nessa aula aqui, eu quero introduzir esse capítulo que nós vamos fechar esse arco dos eventos e explicar o que que nós vamos acabar fazendo aqui no decorrer das aulas. Então, bora aqui pro meu navegador.

**[00:56]** Sobre a questão dos eventos, nós vamos utilizar o que o NestJS já tem sobre a gerência desses caras. Ele já utiliza ali o Event Emitter do Node, mas, na verdade, também utilizando a abstração do Event Emitter 2, que é aquele pacote ali que a gente viu com a abstração em cima do Event Emitter do Node, faz-se ali a instalação, você registra lá no AppMod, né? For Rooting, então ele vai ficar disponível pra que você use o que tiver dentro dele. E aí tem opções pra poderem ser passadas, essas opções aqui, na verdade, são opções que o próprio Event Emitter 2 aceita. E uma das principais é justamente essas duas aqui, tá?

**[01:48]** Porque o Event Emitter padrão do Node, você registra os eventos ali com o nome do evento em si, na verdade, você registrou 20 com o nome do evento, mas vamos supor que eu tivesse pegar aqui o VSCode, por exemplo, que eu tivesse um prefixo pros meus eventos, sei lá, tem eventos do vídeo, tem vídeo created, vídeo upload, vídeo media, ou algo assim, e eu quisesse que o ouvinte ouvisse qualquer evento que fosse prefixado com o vídeo. O Event Emitter do Node não tem isso por padrão. Então, o Event Emitter 2 tem. Então, eu posso habilitar ali aquela opção de Waitcard, aqui, de delimitador com ponto, aí eu consigo usar a expressão regular pra poder fazer essa captura, é bem legal. Mas o que vai ser interessante pra nós, tá vendo aqui como ele faz a emissão? Eu tenho o serviço do Event Emitter 2, posso emitir ali o evento e os ouvintes vão acabar ouvindo.

**[03:00]** O que é interessante é justamente isso aqui, tá? O Nest cria um decorator que eu posso passar pra um método de uma classe, colocando qual é o evento que eu quero ouvir. Então, fica muito fácil pra poder fazer esse registro. A gente, por exemplo, não tem que ficar fazendo isso de forma manual num arquivo, e às vezes isso se tornando burocrático ou até mesmo aumentando a chance de errar alguma coisa nesse sentido. Eu vou explicar como que a gente vai fazer isso durante as aulas, mas o nosso objetivo aqui vai ser instalar esse cara dentro da nossa aplicação, integrar com os módulos do Nest, pegar o Event Emitter 2, que ele vai registrar esse cara como um serviço, integrar lá com o Domain Event Mediator e criar ouvintes pra que a gente já deixe tudo pronto. Então, eu vou ter eventos de domínio que vão cair nesses ouvintes e aí a gente pode fazer o que quiser. E aí entra aquela situação que os ouvintes podem também processar alguma parte das suas regras de negócio. Então, nosso desafio é justamente esse.

**[04:16]** Aí vai fechar o arco do Domain Dream Design com os eventos e depois a gente vai partir pra outras coisas. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando endpoint para o upload dos arquivos parte 2](../m24-video-api/f344-m24-a10-criando-endpoint-para-o-upload-dos-arquivos-parte.md) · [Primeiro exemplo com a lib de eventos do Nest.js](../m25-integracao-dos-eventos-com-nest/f344-m25-a02-primeiro-exemplo-com-a-lib-de-eventos-do-nest-js.md) →
