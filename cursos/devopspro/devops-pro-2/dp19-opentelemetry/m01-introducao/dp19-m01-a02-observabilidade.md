---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Introdução"
aula: 2
titulo: "Observabilidade"
duracao: "06:25"
status: transcrita
conteudo_id: 1225
video_id: "a42667ac-d379-4392-a098-c10705b921bf"
temas: []
---

# Observabilidade

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Introdução](dp19-m01-introducao.md)

← [Introdução](../m01-introducao/dp19-m01-a01-introducao.md) · [Instrumentação, Telemetria e OpenTelemetry](../m01-introducao/dp19-m01-a03-instrumentacao-telemetria-e-opentelemetry.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Antes de a gente falar aqui sobre o OpenTelemetry, vamos falar sobre um conceito fundamental quando a gente vai implementar OpenTelemetry. Vamos falar sobre observabilidade. Fabrício, o que é observabilidade? Observabilidade é uma característica que a sua aplicação tem, que o seu ambiente tem, onde você sabe exatamente o que está acontecendo com a sua aplicação ou com o seu ambiente. Então, observabilidade nada mais é do que aplicar as ferramentas e os conceitos fundamentais para se ter visão do que está acontecendo. Métrica, log, trace, tudo isso envolve a observabilidade, porque com tudo isso você sabe o que está acontecendo, quantas requisições está recebendo, como é que estão os eventos da sua aplicação, do seu cluster Kubernetes, por onde as requisições estão passando, por quais serviços, por quais micro serviços.

**[00:57]** Observabilidade é um conceito, assim, até realmente simples de entender, difícil de implementar, mas nada mais é do que você ter total visão do que está acontecendo para você se antecipar a problemas, para você se antecipar ali caso surja algo inesperado, um comportamento inesperado da sua aplicação para se antecipar ali antes do cliente ligar e falar olha, pô, a aplicação está lenta, olha, a aplicação está fora. Ou então, olha, essa funcionalidade não está funcionando. Você já vai saber o que está acontecendo, já pode dar uma previsão para a pessoa que está utilizando ali a aplicação e também vai detectar com muito mais facilidade o que está realmente acontecendo, a causa raiz do problema. Pô, legal, Fabrício, agora eu sei o que é observabilidade, mas como é que eu faço para implementar observabilidade?

**[01:46]** Como é que eu faço para ter observabilidade? Observabilidade está ligado a três pilares básicos. Métrica, log e trace. Métrica é quando eu coleto informações numéricas, informações quantitativas em relação à minha aplicação e ao meu ambiente. Então, por exemplo, saturação é uma métrica. O que é saturação? Quanto é o consumo da minha aplicação e também quanto está o consumo de um recurso meu, da minha aplicação ou da minha infraestrutura? Por exemplo, CPU, memória, disco, tudo isso, são métricas, a quantidade, são dados quantitativos, dados numéricos. Normalmente, esses dados são baseados numa linha do tempo. Você vai pegar a métrica de um determinado instante, de um determinado momento na linha do tempo.

**[02:39]** Então, eu quero saber quanto é que estava o consumo de CPU nesse momento. Quanto é que estava o consumo de CPU, sei lá, uma hora atrás, ou uma semana atrás, ou alguns minutos atrás, você vai ter esse dado baseado em e do tempo. Esses dados normalmente são exibidos em dashboard e não são só relacionados à saturação ou consumo de recursos. Você pode ter quantidade de requisições, tempo de resposta resposta taxa de erros e muito mais outros dados normalmente você vai utilizar ferramentas para monitoramento e coletiva de métricas por exemplo como o prometeu a gente tem um curso de prometeu e grafana é só você conferir aí na nossa formação mas basicamente métricas é isso, certo?

**[03:25]** Depois nós temos log. Log, diferente das métricas, são eventos, são dados textuais, onde eu vou descrever o que está acontecendo na minha aplicação ou no meu ambiente. Por exemplo, usuário autenticou, foi feita uma compra, o sistema, o nó do meu cluster Kubernetes está indisponível, eu tenho aqui um evento que aconteceu relacionado ao meu negócio, então o log está relacionado aqui a eventos. É claro que junto com o evento você vai ter ali os dados estruturados, quais foram os dados utilizados ou passados naquele momento em que aconteceu o evento? E para trabalhar com log, eu tenho diversas ferramentas hoje no mercado. Elasticsearch, GrafanaLock e outros mais.

**[04:13]** Vai ter também os nossos treinamentos aqui disponíveis para você relacionados a logs e coleta dessas informações, como Elasticsearch e também o Grafana Log, certo? E por último, mas não menos importante, eu tenho o Tracing. O Tracing, ele também registra eventos, mas diferente do Log, que vai trabalhar com dados da aplicação daquele microserviço, um dado muito mais granular, os eventos muito mais granulares, o Trace trabalha com o fluxo. Ele vai registrar os eventos que fazem parte do fluxo de uma requisição ou os eventos de uma requisição.

**[04:59]** Então, o Trace vai rastrear os eventos de todos os microserviços e processos que aquela aplicação vai passar. Então, o trace, ele acaba complementando o log. Ou o log complementa o trace, enfim. Mas, a diferença entre um e outro, que é muito comum ter essa confusão, é que o log, ele vai cuidar dos eventos da aplicação, ou de um determinado elemento do nosso ambiente. E já o trace vai cuidar do fluxo, por todo o trajeto que é feito passando pelos serviços e pelos micro serviços. Ele vai ter uma visão macro do que está acontecendo. Os eventos macros que aconteceram ali numa requisição ou numa chamada.

**[05:46]** E aí, por isso que eles se complementam. Você vai ver o fluxo, vai ver em qual microserviço que rolou o problema e aí você pode utilizar o log para entrar no detalhe, saber exatamente ali o que está acontecendo. Certo? Então, isso é a observabilidade. Para você ter observabilidade, você precisa implementar esses três pilares e o Open telemetry ajuda exatamente é isso você implementar isso uma forma muito mais simples muito mais fácil e também uma forma agnóstico que funciona em diversas ferramentas agora vamos ver como fazer isso e quais os conceitos que eu preciso entender para utilizar o Open telemetry

---

← [Introdução](../m01-introducao/dp19-m01-a01-introducao.md) · [Instrumentação, Telemetria e OpenTelemetry](../m01-introducao/dp19-m01-a03-instrumentacao-telemetria-e-opentelemetry.md) →
