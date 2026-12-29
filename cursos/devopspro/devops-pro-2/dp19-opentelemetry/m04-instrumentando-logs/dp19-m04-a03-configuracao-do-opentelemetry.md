---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Logs"
aula: 3
titulo: "Configuração do OpenTelemetry"
duracao: "02:41"
status: transcrita
conteudo_id: 1247
video_id: "2b389e6c-57d1-4b29-bf20-4c1ff31eec2e"
temas: []
---

# Configuração do OpenTelemetry

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Logs](dp19-m04-instrumentando-logs.md)

← [O que é Log](../m04-instrumentando-logs/dp19-m04-a02-o-que-e-log.md) · [Configuração do Log](../m04-instrumentando-logs/dp19-m04-a04-configuracao-do-log.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, então agora vamos começar aqui a instrumentar a nossa aplicação a nível de log utilizando o OpenTelemetry. Como eu já falei aqui logo no início, a implementação do OpenTelemetry aqui com o Python, que é a linguagem que eu estou utilizando aqui no curso do OpenTelemetry, o log especificamente ele está aqui em development. Ele ainda está em desenvolvimento. Então, isso significa que pode acontecer de ter alguma alteração. Caso tenha alguma alteração, eu vou atualizar essa parte. Eu vou regravar aqui. A gente vai fazer uma aula específica para atualizar essa sessão, beleza? Mas, você pode pegar aqui essa implementação e utilizar sem problema nenhum.

**[00:52]** Assim como a gente fez na parte de métrica e de trace, eu preciso trabalhar aqui especificando os conceitos básicos do OpenTherameter, a instrumentação básica, a configuração básica dele. Eu preciso definir aqui dois elementos importantes. O primeiro, que é o provider. Como eu já disse, o provider está relacionado ao tipo de coleta que eu vou fazer. Então, aqui no nosso caso, a gente vai trabalhar com o log. Eu já fiz aqui a parte de métrica, já fiz aqui também a parte de trace, né? Nós trabalhamos ali com o provider de métrica, trabalhamos com o provider de trace, e agora a gente vai trabalhar aqui com o provider de log, certo?

**[01:40]** E aí, eu tenho também o exporter, que é o destino que eu vou enviar essas informações. Então eu tenho um exporter para o Grafana Lock, eu tenho um exporter para HTTP, eu tenho um exporter aqui de terminal, que é o que a gente vai utilizar. Eu vou botar aqui, que é responsável pelo envio dos dados. E no nosso caso aqui, a gente vai trabalhar com o de terminal. eu vou botar aqui quem é responsável pelo envio dos dados, e no nosso caso aqui, a gente vai trabalhar com o de terminal. Eu vou colocar as informações de log no terminal. É claro que depois a gente vai trabalhar também de outras formas, quando a gente for utilizar o OpenTelemetryCollector. Mas agora a gente vai utilizar aqui o terminal, que nada mais é do que pegar os logs e colocar no stdout.

**[02:30]** Então, eu vou definir o provider como log, que eu vou trabalhar agora com dados de log, e aqui eu vou trabalhar com exporter de terminal.

---

← [O que é Log](../m04-instrumentando-logs/dp19-m04-a02-o-que-e-log.md) · [Configuração do Log](../m04-instrumentando-logs/dp19-m04-a04-configuracao-do-log.md) →
