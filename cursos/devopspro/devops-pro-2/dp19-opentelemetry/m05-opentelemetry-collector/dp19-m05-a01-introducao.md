---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "OpenTelemetry Collector"
aula: 1
titulo: "Introdução"
duracao: "02:15"
status: transcrita
conteudo_id: 1249
video_id: "cba7dc8b-fe5a-4161-953b-5250c29e7f47"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [OpenTelemetry Collector](dp19-m05-opentelemetry-collector.md)

← [Configuração do Log](../m04-instrumentando-logs/dp19-m04-a04-configuracao-do-log.md) · [O que é o OpenTelemetry Collector](../m05-opentelemetry-collector/dp19-m05-a02-o-que-e-o-opentelemetry-collector.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Fala aí, galera, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui do nosso curso de OpenTelemetry. E nesse capítulo eu vou falar com você sobre um componente-chave quando a gente fala em instrumentação, em telemetria das nossas aplicações e do nosso ambiente. Eu vou falar aqui com você sobre o OpenTelemetry Collector. É um recurso fantástico que ajuda você não só a enviar os seus dados de observabilidade, as suas telemetrias, mas também faz com que você trabalhe de forma agnóstica, que não importa qual linguagem você está utilizando, não importa qual ferramenta de observabilidade você está utilizando, ele vai ser um elemento que vai ajudar a baixar o acoplamento, ou seja, ele vai ser um elemento que vai ajudar a baixar o acoplamento, ou seja, ele vai baixar a dependência da sua aplicação com a ferramenta que você está utilizando. Então, cara, é um conteúdo fantástico, complexo, não é tão simples assim de entender e de implementar. Então, faz aqui as aulas, acompanha a parte teórica, acompanha aqui como implementar e exercita bastante. Fechado? Então, bora lá. Ah, ponto importante. Nós vamos utilizar aqui já a aplicação que nós já estávamos utilizando. O nosso app Telemetria. Deixa eu até compartilhar aqui para você dar uma olhada. E aqui, no caso, a aplicação já está pronta.

**[01:28]** A gente já implementou aqui a parte de log, métrica, de trace. Então, já vai estar com tudo aqui implementado. A gente vai fazer aqui algumas pequenas alterações para suportar o OpenTelemetry Collector, mas a parte base vai estar disponível aí embaixo, inclusive, todo o projeto completo para você acompanhar aqui as aulas. Eu, inclusive, já incluí aqui algumas coisas que a gente vai utilizar, que não fazem parte do Collector, mas o Collector a gente vai implementar aqui tudo na mão. Então, bora lá. Tem muita coisa para fazer. Pega aí o projeto, já faz o download, coloca no seu repositório no GitHub para você ir acompanhando aqui junto comigo as aulas. Fechado? Então, bora lá.

---

← [Configuração do Log](../m04-instrumentando-logs/dp19-m04-a04-configuracao-do-log.md) · [O que é o OpenTelemetry Collector](../m05-opentelemetry-collector/dp19-m05-a02-o-que-e-o-opentelemetry-collector.md) →
