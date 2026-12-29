---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Trace"
aula: 1
titulo: "Introdução"
duracao: "02:30"
status: transcrita
conteudo_id: 1237
video_id: "07f4a20f-51de-4015-b084-6319f7dec6c0"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Trace](dp19-m03-instrumentando-trace.md)

← [Conferindo os dados no Prometheus](../m02-instrumentando-metricas/dp19-m02-a07-conferindo-os-dados-no-prometheus.md) · [O que é Tracing](../m03-instrumentando-trace/dp19-m03-a02-o-que-e-tracing.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Fala aí, beleza? Bom, seja bem-vindo, seja bem-vinda a mais esse capítulo do nosso curso de Open Telemetry. No capítulo anterior, na aula anterior, nós vimos sobre métricas, como instrumentar a nossa aplicação em relação às métricas. Agora, nós vamos falar aqui nesse capítulo sobre Tracing. Então, eu vou falar aqui com você sobre o que é Tracing, os principais componentes para você instrumentar o Tracing, os conceitos que estão ali envolvidos em Tracing e como instrumentar na prática uma aplicação utiliz E como a gente fez na aula anterior, qual vai ser a aplicação que nós vamos utilizar?

**[00:48]** Vai ser a aplicação App Telemetria. Deixa eu colocar aqui, como você viu comigo na aula anterior, essa aplicação é uma aplicação escrita em Python, certo? Então, nós vamos utilizar aqui a mesma aplicação, inclusive, ela já vai estar aqui com as métricas. Deixa eu vir aqui, mostrar para você a nossa aplicação app Telemetria, e nós vamos utilizar exatamente ela aqui no nosso cenário. Deixa eu abrir aqui o VS Code. No caso aqui é o cursor. Mas você pode utilizar o cursor, VS Code, não importa. Eu agora tenho utilizado mais o cursor.

**[01:35]** Porque ele tem diversos recursos de inteligência artificial. Que ajudam aqui o desenvolvimento. Ele tem integração com MCP e tudo mais. Então, cara, eu inclusive recomendo muito que você utilize. Então, aqui a gente tem a aplicação, inclusive, com o Prometheus aqui no Compose. E nós temos aqui também a parte de métrica implementada. Agora, a gente vai partir aqui para a implementação de Tracing. Mas antes, ponto importante, antes da gente começar aqui a instrumentar, nós vamos entender mais sobre o que é Tracing, o que é o Tracing, os componentes, os conceitos em volta de Tracing e depois nós vamos instrumentar e ver tudo isso funcionando no Jager. Fechado? Então, bora lá.

---

← [Conferindo os dados no Prometheus](../m02-instrumentando-metricas/dp19-m02-a07-conferindo-os-dados-no-prometheus.md) · [O que é Tracing](../m03-instrumentando-trace/dp19-m03-a02-o-que-e-tracing.md) →
