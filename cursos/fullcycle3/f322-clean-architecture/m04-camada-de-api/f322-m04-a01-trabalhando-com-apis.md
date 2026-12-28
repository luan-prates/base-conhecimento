---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Camada de API"
aula: 1
titulo: "Trabalhando com APIs"
duracao: "02:10"
status: transcrita
conteudo_id: 8049
video_id: "1fc87478-5601-464b-9889-c0f2786d1177"
temas: []
---

# Trabalhando com APIs

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Camada de API](f322-m04-camada-de-api.md)

← [Desafio de usecases](../m03-iniciando-com-use-cases/f322-m03-a14-desafio-de-usecases.md) · [Configurando Express](../m04-camada-de-api/f322-m04-a02-configurando-express.md) →

## Transcrição revisada pela plataforma

Olá pessoal, tudo bem? Neste capítulo que estamos começando, nós vamos dar um salto em nossa aplicação. Eu estou dizendo isso, porque até agora o que fizemos? Trabalhamos na camada de domínio, depois nós fomos para nossa camada de Use Case e tudo isso, na realidade, seguindo esses princípios, essa ideia da Clean Arch. Agora, um outro ponto que vamos fazer é o seguinte: nós vamos para a parte de API. Logo, o que nós vamos fazer? Nós vamos criar um endpoint e nesse endpoint é onde as requisições vão chegar. Então, perceba que tudo isso que nós vamos fazer no final do dia, a API, esse endpoint, é apenas um detalhe, porque se eventualmente eu quisesse trabalhar chegando via GRPC, via RabbitMQ, via Kafka, isso seria apenas um detalhe, porque no final das contas eu tenho o meu Use Case e eu tenho o meu domínio. De forma geral, qualquer coisa que vai bater na minha aplicação, vai ter que chamar o meu Use Case e essa orquestração está totalmente protegida. Portanto, nesse caso, no nosso próximo vídeo, vamos iniciar e começar essa implementação, nós vamos utilizar o famoso Express. Obviamente, nós vamos fazer também testes, mas nesse caso, serão testes end to end, ou seja, testes que vão fazer com que bata em um endpoint na nossa API e ele cruze a nossa aplicação inteira. Então vamos nessa, para mais esse desafio quando estamos falando de clean architecture. Um grande abraço para você e até o nosso próximo vídeo, onde vamos começar a colocar a mão na massa.

## Transcrição

**[00:00]** Olá pessoal tudo bem? Agora nesse capítulo aqui que a gente está começando, nós vamos dar um salto em nossa aplicação. E o porquê que eu estou dizendo isso? Porque até agora o que a gente fez? A gente trabalhou na camada de domínio, depois nós fomos para a nossa camada de use case, legal? E tudo isso aí, na realidade, seguindo esses princípios, essa ideia da CleanArc. Agora um outro ponto que a gente vai fazer agora é o seguinte, nós vamos para a parte de API. Então o que nós vamos fazer? Nós vamos criar um endpoint e nesse endpoint é aonde as requisições vão chegar.

**[00:49]** Agora perceba que tudo isso que nós vamos fazer, no final do dia, a API, esse endpoint é apenas um detalhe, porque se eventualmente eu quisesse trabalhar chegando via gRPC, chegando via RabbitMQ, chegando via Kafka, isso seria apenas um detalhe, porque no final das contas eu tenho meu use case e eu tenho o meu domínio. De forma geral, qualquer coisa que vai bater na minha aplicação vai ter que chamar meu use case. E isso aí, essa orquestração está totalmente protegida. Então nesse nosso caso, no nosso próximo vídeo, a gente vai iniciar e a gente vai começar a essa implementação. Nós vamos utilizar o famoso Express, obviamente nós vamos fazer também aqui testes, mas nesse caso vão ser testes end-to-end, ou seja, testes que vão fazer com que bata no endpoint da nossa API e ele cruze a nossa aplicação inteira. Legal? Então vamos nessa para mais esse desafio quando a gente está falando de Clean Architecture. Um grande abraço pra você e até o nosso próximo vídeo onde a gente vai começar a colocar a mão na

---

← [Desafio de usecases](../m03-iniciando-com-use-cases/f322-m03-a14-desafio-de-usecases.md) · [Configurando Express](../m04-camada-de-api/f322-m04-a02-configurando-express.md) →
