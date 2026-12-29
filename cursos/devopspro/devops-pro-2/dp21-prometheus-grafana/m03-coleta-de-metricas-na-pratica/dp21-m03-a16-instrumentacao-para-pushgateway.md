---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 16
titulo: "Instrumentação para PushGateway"
duracao: "04:34"
status: transcrita
conteudo_id: 1343
video_id: "68252ca4-1077-4b23-a1ee-2d6f818eaec0"
temas: []
---

# Instrumentação para PushGateway

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Push Gateway](../m03-coleta-de-metricas-na-pratica/dp21-m03-a15-push-gateway.md) · [Push Gateway no Docker](../m03-coleta-de-metricas-na-pratica/dp21-m03-a17-push-gateway-no-docker.md) →

## Transcrição

**[00:00]** Para fazer a instrumentação da nossa aplicação que vai rodar aqui o processo em batch, como eu já disse antes, é diferente porque eu tenho que fazer o envio aqui do PostGateway. Para fazer essa instrumentação, eu vou vir aqui na documentação, certo? Aqui do Prometheus, utilizando aqui a exportação para o PostGateway. E aí, aqui, eu tenho todo o passo a passo para fazer essa instrumentação, certo? Onde ao invés de expor aqui o barra metrics, expor aqui as minhas métricas, eu vou utilizar o PostGator, eu vou enviar as métricas para esse componente, para o Prometheus depois coletar. Então aqui, visualizando a documentação, eu tenho aqui todo o passo a passo e aí eu tenho duas bibliotecas que vão fazer parte aqui da minha solução eu tenho a minha métrica aqui ó o gauge em si certo e eu vou ter o meu colector registro o meu colector registro é o objeto dentro da minha aplicação responsável por eu enviar todas as métricas para serem enviadas para o PostGator. Então, toda vez que eu quiser registrar uma métrica para eu enviar para o PostGator, eu vou criar aqui a minha métrica, que no caso aqui eu estou fazendo o gauge, mas eu vou colocar aqui um registro. Eu vou colocar aqui o CollectorRegistry registrando. E aí,

**[01:43]** Toda vez que eu for setar a minha métrica, eu vou fazer naturalmente, vou fazer como eu já fazia antes. E aí, se você tiver aqui alguma dúvida em relação a essa instrumentação, Gauss, histograma e tudo mais, revisa a parte de instrumentação de código da aplicação, porque isso aqui é igualzinho, só mudou aqui que eu vou ter o registro, certo? E eu tenho também que depois que eu insiro a minha métrica, eu tenho que fazer aqui o Push to Gateway, ou seja, toda vez que eu cadastro uma métrica nova, eu tenho que enviar lá para o Push Gateway, porque aí o Push Gateway vai ter o registro dessa minha métrica, certo? Então aqui, no nosso projeto eu tenho exatamente essa implementação de novo o código ele vai ficar disponível para vocês aí no repositório eu tenho aqui ó a minha aplicação web que tá aqui ó com as métricas Certo? Aqui, implementadas. E aqui, em batch, eu tenho a implementação das métricas, só que utilizando o PostGateway. Aqui, eu tenho as definições de métricas. Certo? Aqui, no caso, o Gauss. E aí, eu tenho aqui o CollectorRegistry, que vai fazer sempre o registro. Aqui, das minhas métricas aqui ó eu tenho a criação das minhas métricas sempre passando aqui ó o registro e eu tenho aqui o publisher que vai enviar as métricas lá

**[03:30]** para o meu push to gateway e aí ele vai fazer aqui ó sempre o envio ele vai executar aqui o push certo e aí se você olhar aqui o meu processo em batch você vai ver que aqui ó cadê cadê cadê aqui ó eu tenho sempre aqui ó o create métrica e puxas que vai publishers que vai criar aqui e vai sempre enviar a métrica beleza então aqui tão simples quanto isso eu vou ter a criação aqui do meu coletor resto registrando aqui quando eu criar a minha métrica E eu vou ter aqui a publicação que vai ser o meu envio aqui para o Push Gateway, certo? De novo, vai estar disponível para vocês aqui esse código. É só vocês depois darem uma olhada e seguirem também a documentação. Agora, vamos colocar esse cara para rodar aqui utilizando o Docker.

---

← [Push Gateway](../m03-coleta-de-metricas-na-pratica/dp21-m03-a15-push-gateway.md) · [Push Gateway no Docker](../m03-coleta-de-metricas-na-pratica/dp21-m03-a17-push-gateway-no-docker.md) →
