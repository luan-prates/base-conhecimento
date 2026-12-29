---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Métricas"
aula: 1
titulo: "Introdução"
duracao: "06:31"
status: transcrita
conteudo_id: 1230
video_id: "9168d2d6-2887-405d-a65e-9a446311cdbb"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Métricas](dp19-m02-instrumentando-metricas.md)

← [Instrumentação, Telemetria e OpenTelemetry](../m01-introducao/dp19-m01-a03-instrumentacao-telemetria-e-opentelemetry.md) · [O que são Métricas ?](../m02-instrumentando-metricas/dp19-m02-a02-o-que-sao-metricas.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Fala aí, galera, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui do nosso curso de Open Telemetry. E nesse capítulo aqui, nós vamos falar sobre a instrumentação com o Open Telemetry. Nós vamos instrumentar aqui uma aplicação mais especificamente em relação a métricas. Então o objetivo aqui desse capítulo é que você saia daqui sendo capaz de instrumentar aplicações em relação a métricas utilizando o OpenTelemetry. Mas para isso a gente vai ter aqui é muito mais do que simplesmente código. Eu quero passar aqui com você também sobre os conceitos de métricas. Então eu vou falar aqui com você sobre o que são métricas, os tipos de métricas, e aí sim nós vamos ver como instrumentar uma aplicação utilizando as métricas e o OpenTelemetry.

**[00:56]** E aqui, nesse capítulo, nós vamos ver essas métricas no Prometheus, mas você vai ver que é possível você configurar em outras ferramentas também. É só você mudar o seu exporter. A gente vai ver isso mais em detalhes. Mas aqui, nesse capítulo, nós vamos falar sobre o Prometheus. E como exemplo, nós vamos utilizar aqui também uma aplicação que eu vou disponibilizar aí no repositório, vai estar aí embaixo na plataforma. Deixa eu mostrar ela aqui para você, deixa eu pegar ela aqui, certo? Deixa eu abrir aqui, compartilhar aqui a tela. Aqui ó, essa aplicação aqui. Essa aplicação é uma aplicação que eu coloquei o nome aqui de App Telemetria, que o objetivo dela é ser uma aplicação de exemplo para as nossas aulas de Open Telemetry, de Telemetria, também de observabilidade.

**[01:57]** Você vai ver mais aqui exemplos com ela nos nossos cursos. E aqui é uma aplicação muito simples, tá? É uma aplicação escrita em Python. Então, sim, a gente vai utilizar aqui a linguagem Python. Nós vamos utilizar aqui uma aplicação em Python. Ah, Fabrício, mas e outras aplicações e outras tecnologias? Cara, você pode muito bem pegar aqui o conceito e adaptar em outra linguagem. O importante é você entender os conceitos, você entender aqui os pacotes que nós vamos utilizar, porque você vai ter ali um que vai suprir a mesma necessidade na linguagem que você vai utilizar, seja .NET, Node e por aí vai. Então aqui a gente vai utilizar Python, certo? E a aplicação aqui ela é muito simples. Deixa eu mostrar aqui, vou abrir aqui e a gente vai entrar. Aula e aí aqui app, cadê? App telemetria, vamos lá. Aqui aula, telemetria vamos lá aqui aula telemetria cd aula não está aqui porque eu não tinha feito com ele mas vamos lá sem problema eu vou pegar aqui a aplicação certo vamos lá aqui beleza e eu vou pegar aqui e vou dar um bit clone certo beleza a clone E aí agora sim vou abrir aqui a aplicação ou vou abrir aqui local e aí vamos ver aqui como é que é a aplicação. Como eu disse, é uma aplicação escrita em Python.

**[03:48]** Então, aqui a gente vai utilizar o Python para isso, certo? Então, vamos lá. Aqui, beleza. Está aqui. Então, a nossa aplicação é uma aplicação escrita em Python e ela nada mais faz do que, primeiro, ela disponibiliza aqui um endpoint para ver o JSON, vai transformar o payload, o JSON, adicionando aqui mais o nome da aplicação. E caso eu coloque aqui um parâmetro chamado app, URL destino, ele vai fazer uma chamada aqui a um outro serviço. E aí quem é esse serviço?

**[04:45]** Ele mesmo. Então basicamente o que essa aplicação faz? Ela pode chamar ela mesma de forma recursiva em endereços diferentes. Então aqui por exemplo, eu tenho essa aplicação que eu vou chamar de app A. E aí essa mesma aplicação vai chamar uma outra instância dela, que pode ser aqui o app B. Então, essa aplicação aqui, por mais que ela seja bem simples, ela simula aqui um cenário, entre aspas, de micro serviços, que eu vou fazer ali várias chamadas, vou criar ali uma requisição passando por diversos processos diferentes e aqui, para o nosso cenário, vai ser ideal para mostrar sobre métrica, sobre tracing, sobre log, sobre observabilidade. Então, aqui é para você entender a aplicação.

**[05:40]** Como eu disse, ela é escrita em Python, mas se você quiser rodar uma aplicação como eu disse ela é escrita em Python mas se você quiser rodar uma aplicação instrumental a outra linguagem você pode vir aqui ó open telemetry.io e verificar aqui no seu SDK na linguagem que você quer trabalhar de novo os conceitos aqui eles são iguais não os tipos de métricas o modo de instrumentar os componentes que vão fazer parte ali a estrutura é basicamente a mesma é só você conferir na documentação e fazer ali a adaptação certo legal então esse aqui é o projeto na o objetivo do projeto é esse aqui. Então, agora, vamos começar a realmente entender o que é métrica para a gente ir instrumentando aqui a aplicação, beleza?

**[06:30]** Vamos lá.

---

← [Instrumentação, Telemetria e OpenTelemetry](../m01-introducao/dp19-m01-a03-instrumentacao-telemetria-e-opentelemetry.md) · [O que são Métricas ?](../m02-instrumentando-metricas/dp19-m02-a02-o-que-sao-metricas.md) →
