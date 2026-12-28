---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - API"
aula: 3
titulo: "Registro provisório do DomainEventMediator"
duracao: "03:10"
status: transcrita
conteudo_id: 12161
video_id: "c3a6f1dd-e40b-4c0f-b40a-e3670e967135"
temas: []
---

# Registro provisório do DomainEventMediator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - API](f344-m24-video-api.md)

← [Registrando serviço do storage](../m24-video-api/f344-m24-a02-registrando-servico-do-storage.md) · [Registrando ApplicationService](../m24-video-api/f344-m24-a04-registrando-applicationservice.md) →

## Transcrição

**[00:00]** Ok, beleza, continuando a nossa saga aqui no nosso CodeFix, assistindo o catálogo, continuando a nossa saga da API. Na última aula, nós registramos ali o serviço de Storage. O próximo que eu vou registrar é o serviço que vai gerenciar ali a orquestração dos eventos que nós temos na nossa aplicação, que a gente tem que fazer ele para depois fazer o App Service. Então, bora aqui para o VSCode. Mais uma vez, não tem um lugar específico para poder colocar esse cara, poderia criar um módulo, aquela mesma história, poderia criar um módulo para ele também, mas a gente já tem aí o SharedModule e esse carinha vai ser global. Aqui eu já vou deixar um aviso bem claro sobre essa questão dos eventos, que é o seguinte, nós vamos gerar um módulo de eventos para poder registrar os ouvintes, que a gente vai chamar de Listeners, Headers, tanto faz.

**[01:05]** Eu quero separar isso num momento para poder deixar bem claro o que eu vou fazer, mas, por enquanto, eu só quero registrar os serviços básicos para que eu possa rodar minimamente aqui a minha API de vídeo. Então, esse registro aqui meio que ele aprovisora a forma que ele vai trabalhar. Então, nós vamos prover o Domain Event Mediator, usando uma Factory. Na verdade, aqui, pessoal, como não tem o Event Emitter, que seria a dependência dele, depois a gente vai mudar isso, na verdade, dá para usar o UseValue, já que é um valor direto, a gente só passa aqui o NewEventEmitter e já está ótimo.

**[01:59]** Então, seria só isso. Mas o que a gente vai fazer depois, só para que você já entenda? O Nest já tem um módulo dele que trabalha com esse Event Emitter e nós vamos usar ele bonitinho ali com o módulo e tal, e vai permitir que a gente crie os nossos listeners de uma forma bem simples. Eu não quero justamente colocar isso aqui dentro da API do vídeo para que eu possa dar destaque disso aqui no curso. Então, justamente essa é a ideia. Então, show de bola. Estamos com esse camaradinha aqui. Na próxima aula, a gente registra o App Service.

**[02:47]** Vamos até fazer o seguinte aqui. Eu tenho o AppMod que eu comentei aqui, o VideosMod. Vamos só ficar rodando o npm start10, só para ver se ele vai dar o log verdinho. Beleza. A gente vai testando aqui rapidamente dessa forma. Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Registrando serviço do storage](../m24-video-api/f344-m24-a02-registrando-servico-do-storage.md) · [Registrando ApplicationService](../m24-video-api/f344-m24-a04-registrando-applicationservice.md) →
