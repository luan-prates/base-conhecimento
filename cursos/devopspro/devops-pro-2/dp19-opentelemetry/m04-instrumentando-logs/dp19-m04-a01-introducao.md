---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Logs"
aula: 1
titulo: "Introdução"
duracao: "02:36"
status: transcrita
conteudo_id: 1245
video_id: "bd1f1275-63c2-47fe-9b6e-457531158e87"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Logs](dp19-m04-instrumentando-logs.md)

← [Enriquecendo seus Traces e Spans](../m03-instrumentando-trace/dp19-m03-a08-enriquecendo-seus-traces-e-spans.md) · [O que é Log](../m04-instrumentando-logs/dp19-m04-a02-o-que-e-log.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Fala aí, galera! Beleza? Seja bem-vindo, seja bem-vinda ao nosso capítulo de log do nosso curso de Open Telemetry. O objetivo aqui desse capítulo é mostrar para você como instrumentar a sua aplicação a nível de log. Lembrando, ponto importante, que eu preciso falar aqui com você agora. Se você olhar agora aqui na tela, no site do OpenTelemetry, essa parte de log aqui especificamente no Python, ela está aqui em desenvolvimento. Então, provavelmente aqui com o passar do tempo, esse conteúdo aqui vai mudar, vai ser atualizado.

**[00:46]** Então fica sempre de olho aqui no curso de Open Telemetry, porque a ideia é sempre atualizar aqui conforme for evoluindo. Mas eu vou mostrar aqui para você como instrumentar com o que a gente tem de mais recente agora, no momento dessa gravação, certo? E um ponto muito importante. O que eu vou falar aqui, fora a parte de código, é claro, mas o que eu vou falar aqui está muito ligado à parte conceitual, o que é log, como você vai trabalhar com log, os tipos de log, e o conhecimento que você vai ter aqui, você vai poder implementar em qualquer linguagem, com qualquer tecnologia ou até com outras bibliotecas, certo? O objetivo aqui é falar com você sobre log e como você pode fazer para instrument utilizar a mesma aplicação que nós utilizamos aí nas outras aulas, na instrumentação de métrica, na instrumentação de tracing.

**[01:52]** Inclusive aqui é a continuação do projeto, você vai ver aqui, eu tenho o Hotel Matrix, eu tenho o tracing e eu tenho aqui a aplicação, a nossa aplicação, o nosso app Telemetria, onde eu tenho a mesma aplicação sendo utilizada com várias réplicas, várias instâncias para a gente fazer aí a comunicação simulando o ambiente de microserviços, para você ver como é que funciona a instrumentação e a telemetria, certo? Bom, então tem muita coisa para a gente ver aqui hoje em relação a log, tem muito conteúdo aqui conceitual que eu vou te explicar e também conteúdo prático, então, cara, vamos com tudo para você aprender a trabalhar corretamente com log.

---

← [Enriquecendo seus Traces e Spans](../m03-instrumentando-trace/dp19-m03-a08-enriquecendo-seus-traces-e-spans.md) · [O que é Log](../m04-instrumentando-logs/dp19-m04-a02-o-que-e-log.md) →
