---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 16
titulo: "Corrigir poblema com artisan"
duracao: "02:19"
status: transcrita
conteudo_id: 9579
video_id: "dbbe9339-04e2-4129-82e1-3b9780eba7e5"
temas: []
---

# Corrigir poblema com artisan

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Finalizando a integração entre os microsservicos](../m37-rabbitmq/f338-m37-a15-finalizando-a-integracao-entre-os-microsservicos.md) · [Remover testes de upload da media do video no teste e2e](../m37-rabbitmq/f338-m37-a17-remover-testes-de-upload-da-media-do-video-no.md) →

## Transcrição

**[00:00]** Se a gente rodar nossos testes agora, o que vai acontecer? Então, eu vou vir aqui e simplesmente rodar aqui um PHP, aqui um teste. Veja que todos os nossos testes estão passando com sucesso. Demora um pouquinho, porque tem testes de end-to-end, que faz demorar do mesmo. Mas, todos passaram. E agora, se eu vou lá e desligo o nosso micro-serviço de encoder, o que acontece? Ou seja, se eu deleto os companheiros dele, eu paro de funcionar ele por qualquer motivo. Alguns testes aqui vão parar de funcionar. Por quê? Se a gente olhar aqui no nosso bind, onde a gente fez o nosso bind dentro de providers, então dentro de app, providers. E temos aqui o nosso app-service-provider. Na realidade, o que a gente colocou dentro de event-service-provider. E esse clean-access-provider aqui, nós temos o nosso bind. E como a gente colocou esse bind dentro de um provider, então, no momento aqui que dá o start ao nosso projeto, automaticamente ele já cria a instância dessa nossa classe.

**[00:53]** Essa aqui é a nossa classe concreta. Essa é justamente a PHP, a mqp-service. Então, se eu abro ela aqui, no consultor, o que a gente já está fazendo? Eu já estou conectando com o nosso mqp-service. Então, logo, eu já estou tentando, de alguma forma, conectar com aquele outro micro-serviço, já que esses dados de conexão estão lá. E até mesmo nos nossos testes, a gente não mocou isso aqui, porque isso aqui não é algo que você precisa mocar, nem nada do tipo. A gente tem o stub para garantir esse funcionamento lá, os testes estão tudo ok. Mas o grande problema está justamente aqui, porque assim que a nossa aplicação iniciar, ela já tenta fazer conexão com aquele outro micro-serviço lá. E num teste, ele tem que ser independente. Então, independente desse outro micro-serviço estar funcionando ou não, isso daqui tem que ser dependente.

**[01:39]** Inclusive, nossos testes estão com stub. Então, o que a gente pode fazer? Eu posso verificar se existe conexão, se a gente fez um single token, ou, seja para retornar, se estiver rodando dentro de um console, eu faço com o app, pego o helper app, e utilizo o método. Run, agora está apagando, run, em console. Ou seja, se eu estiver rodando via console, eu vou derrubar um php art ou qualquer coisa, eu vou derrubar a nossa aplicação via console. Isso aqui retorna true. Então, se retorna true, ou se não tiver conexão ou tiver conexão, tanto faz, dá um return aqui. Pronto.

---

← [Finalizando a integração entre os microsservicos](../m37-rabbitmq/f338-m37-a15-finalizando-a-integracao-entre-os-microsservicos.md) · [Remover testes de upload da media do video no teste e2e](../m37-rabbitmq/f338-m37-a17-remover-testes-de-upload-da-media-do-video-no.md) →
