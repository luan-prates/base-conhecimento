---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 2
titulo: "Instrumentação"
duracao: "03:33"
status: transcrita
conteudo_id: 1302
video_id: "c9cd2dd6-49a2-4f94-8be3-8020cf7ea016"
temas: []
---

# Instrumentação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Introdução](../m03-coleta-de-metricas-na-pratica/dp21-m03-a01-introducao.md) · [O que vamos fazer ?](../m03-coleta-de-metricas-na-pratica/dp21-m03-a03-o-que-vamos-fazer.md) →

## Transcrição

**[00:00]** Bom, quando a gente fala em trabalhar com métricas de aplicações ou de ambiente, de uma forma geral, não estou falando só no Prometheus. Isso vale para qualquer ferramenta, para Prometheus, Datadog, New Relic, qualquer uma que você for utilizar. Você sempre vai precisar expor as métricas da sua aplicação. para que elas possam ser coletadas ou enviadas para a ferramenta de métricas. Por exemplo, digamos que você tenha um e-commerce e que você quer coletar as métricas desse e-commerce. Pode ser as métricas de negócio, pode ser as métricas de sistema, quantidade de acesso, quantidade de produtos vendidos, não importa, você precisa expor essas métricas. Esse processo de expor as métricas de uma aplicação é o que a gente chama de instrumentação, ou seja, Nós vamos instrumentar a aplicação, vamos adicionar recursos no código para exibir as métricas. E aí, provavelmente, você vai me perguntar, pô, beleza, mas como é que eu faço para instrumentar uma aplicação? Para isso, você precisa entender bem dois pontos importantes.

**[01:03]** Primeiro ponto aqui é definir quais métricas você quer expor, ou seja, quais métricas você vai querer enviar para a sua ferramenta de observabilidade. Por exemplo, você pode querer instrumentar a sua aplicação para exibir as métricas relacionadas às vendas. Você pode também coletar as métricas para a quantidade de chamadas de API, taxa de erro, consumo de aplicação e por aí vai. Então, a primeira coisa é definir as métricas que você quer expor. E é importante que essas métricas, elas respondam às perguntas que você quer fazer. Por exemplo, como é que está a performance da aplicação, a quantidade de acesso e por aí vai. E essas métricas que você escolhe influenciam diretamente no tipo de métrica que você vai usar para expor essas aplicações, certo? Mas, putz, sobre isso, como assim? Existem vários tipos diferentes de métricas no Prometheus e também em outras Eu tenho o Gauge, eu tenho o Counter, eu tenho o Instagram e tenho também o Sumari. Entender esses tipos de métricas vai fazer você não só coletar os dados da maneira correta, mas também vai conseguir exibir essas informações de forma eficiente, seja em dashboards ou até em visualizações de métricas com alguma ferramenta de monitoramento. E aí, o segundo ponto que você precisa pensar é como você vai exibir essas métricas.

**[02:28]** ou seja, qual vai ser a ferramenta que eu vou utilizar ou a biblioteca que eu vou utilizar para implementar na minha aplicação para fazer essa instrumentação. Aqui no nosso cenário, nós vamos utilizar a biblioteca do Prometheus, que já serve justamente para isso. Mas se você estiver trabalhando com uma outra ferramenta, procure a biblioteca dessa aplicação, dessa ferramenta na documentação oficial. E é claro que você também pode utilizar o OpenTelemetry para instrumentar a sua aplicação. Assim, você vai trabalhar com uma solução open source, com padrão aberto, que também é amplamente adotado pelas empresas. Inclusive, nós temos um curso de OpenTelemetry, onde você vai aprender a instrumentar na prática e entender melhor todo esse ecossistema. Mas aqui, nesse capítulo, nós vamos utilizar a biblioteca do Prometheus. Então vamos entender como instrumentar e utilizar aqui os principais tipos de métrica disponíveis no Prometheus.

---

← [Introdução](../m03-coleta-de-metricas-na-pratica/dp21-m03-a01-introducao.md) · [O que vamos fazer ?](../m03-coleta-de-metricas-na-pratica/dp21-m03-a03-o-que-vamos-fazer.md) →
