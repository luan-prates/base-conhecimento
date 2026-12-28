---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Listener do encoder de video"
aula: 5
titulo: "Configuração dos usecases de video media"
duracao: "02:35"
status: transcrita
conteudo_id: 10211
video_id: "15f3802a-5800-4d37-b571-16bbdc5362e2"
temas: []
---

# Configuração dos usecases de video media

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Listener do encoder de video](f330-m28-listener-do-encoder-de-video.md)

← [Criando o amqp listener de encoder de video](../m28-listener-do-encoder-de-video/f330-m28-a04-criando-o-amqp-listener-de-encoder-de-video.md) · [Testes integrados do listener de encoder result](../m28-listener-do-encoder-de-video/f330-m28-a06-testes-integrados-do-listener-de-encoder-result.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, a gente vai fazer a perninha, uma perninha que está faltando aqui, que é basicamente iniciar o vídeo Use Case Config, mas a gente não vai fazer toda a configuração de todos os Use Cases, a gente vai fazer primeiro só a parte que a gente está precisando agora, e aí no próximo módulo a gente vai fazer a do restante. Então, a gente vai fazer a configuração dos casos de usos de atualizar mídia. Então, vamos ver aqui, vídeo, update, mídia, update, loopload e get, não, ele faz só o loopdate que a gente está precisando. Então, vamos ver o que ele precisa aqui, default, videoGateway basicamente, ok. Então, vamos lá, videoGateway, adicionar o constructor, objects.requiresNumNum, videoGateway, e aí public, loopdate, mídia, useCase, loopdate, mídia, useCase, return new, default, loopdate, mídia, useCase, passando o videoGateway aqui, e ele é um pin. Perfeito, agora vamos rodar os testes de novo, porque esse cara estava faltando, e se você está se perguntando, pô, cadê as outras configurações,

**[01:47]** os outros useCase, a gente vai configurar mais na pró, agora sim passou, tá vendo galera, mais na próxima aula, porque, na próxima aula não, no próximo módulo que é o que a gente vai construir a videoAPI, a API de todos os, de toda a manipulação do nosso domínio de vídeo, então criar um vídeo, diretar um vídeo, atualizar a mídia, e assim por diante. Mas bom, é isso né, sem muito resmungas, já passou, a gente estava com o programa de contexto antes, não estamos mais, justamente porque agora a gente fez a configuração desse bin, que é necessário aqui nesse nosso encoder result. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando o amqp listener de encoder de video](../m28-listener-do-encoder-de-video/f330-m28-a04-criando-o-amqp-listener-de-encoder-de-video.md) · [Testes integrados do listener de encoder result](../m28-listener-do-encoder-de-video/f330-m28-a06-testes-integrados-do-listener-de-encoder-result.md) →
