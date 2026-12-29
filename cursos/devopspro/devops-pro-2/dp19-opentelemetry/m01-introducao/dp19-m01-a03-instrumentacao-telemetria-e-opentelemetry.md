---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Introdução"
aula: 3
titulo: "Instrumentação, Telemetria e OpenTelemetry"
duracao: "08:01"
status: transcrita
conteudo_id: 1226
video_id: "f26380a7-9a4b-4681-a1be-0d8028f7c99d"
temas: []
---

# Instrumentação, Telemetria e OpenTelemetry

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Introdução](dp19-m01-introducao.md)

← [Observabilidade](../m01-introducao/dp19-m01-a02-observabilidade.md) · [Introdução](../m02-instrumentando-metricas/dp19-m02-a01-introducao.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Quando a gente fala em observabilidade, eu tenho dois elementos chaves aqui, que é a instrumentação e a telemetria. A instrumentação é o processo onde eu vou expor os meus dados de observabilidade, onde eu vou expor as minhas métricas, expor os meus logs e também os meus dados de trace, as minhas informações de trace. Então, quando a gente fala em instrumentação, eu posso ter a minha instrumentação utilizando o código ou não. Ou seja, a minha aplicação, eu vou ter ali bibliotecas, vou ter ali ferramentas que vão ajudar a expor as métricas, expor ali os logs, expor ali os traces. Ou eu posso utilizar recursos que eu não vou precisar programar, que eu não vou precisar inserir código na minha aplicação.

**[00:50]** Já a telemetria é o processo de capturar e expor essas informações, para eu poder ter ali o diagnóstico, para eu saber o que está acontecendo. Então, a instrumentação expõe as informações e a telemetria, ela coleta e trabalha essas informações. Então, os dois, eles se complementam e são essenciais para se ter observabilidade. E quais são os desafios na hora de a gente instrumentar e também na hora de a gente ter a telemetria? Primeiro, quando a gente fala em observabilidade, métrica, log, tracing, existem várias ferramentas no mercado. Eu falei aqui sobre o Prometheus, sobre o Grafana Lock, tem Dynatrace, tem uma porrada de soluções.

**[01:37]** E cada uma dessas aplicações, dessas ferramentas, elas possuem a sua forma de instrumentar, a sua forma de também obter os dados, de fazer a telemetria e também de visualizar, de expor essas informações. Hoje a gente tem no mercado algumas ferramentas que ajudam a padronizar e diminuir essa fricção, diminuir esse desafio de expor corretamente as nossas métricas e também nos dar a portabilidade entre várias ferramentas. E a principal no mercado hoje é o Open Telemetry. Então, o Open Telemetry é a ferramenta que vai ajudar você a instrumentar a sua aplicação ferramenta que vai ajudar você a instrumentar a sua aplicação e fazer a telemetria, coletar essas informações e enviar essas informações para diversas ferramentas hoje no mercado, porque ele? Código aberto. Ele faz parte da CNCF hoje e ele nada mais é do que um framework, um conjunto de ferramentas utilizado para instrumentação e telemetria de aplicações, utilizando os três principais pilares da observabilidade.

**[03:00]** Log, métrica e trace. Então, ele padroniza a exposição dessas métricas, a exposição desses logs, desses traces e pode enviar essas informações para diversas ferramentas no mercado. Ele acabou sendo a ferramenta, o padrão adotado pelo mercado para todas essas ferramentas na boa parte das ferramentas hoje de observabilidade elas trabalham ali de uma forma transparente com o Open telemetry então gerar os seus dados de observabilidade passa a ser padronizado e sem o apim você não tem independência das ferramentas você vai ver que é possível utilizar o Open telemet e enviar os dados de log para o Grafana Lock, para o Elasticsearch, para o Dynatrace, para o Zabbix, de uma forma única, de uma forma padronizada.

**[03:54]** Então, você acaba tendo melhor portabilidade nas suas ferramentas e também você tem uma menor complexidade para a equipe de desenvolvimento. você tem uma menor complexidade para equipe de desenvolvimento eu disse antes aí que a instrumentação é algo que envolve código então a equipe de desenvolvimento vai implementar isso uma vez e poder utilizar em diversas ferramentas diferentes agora como é que eu faço para utilizar o Open telemetry corretamente o Open telemetry ele tem alguns componentes que fazem parte dele deixa eu pegar aqui o diagrama a gente vê aqui em mais detalhes deixa eu expandir aqui ó eu tenho aqui alguns componentes que vão fazer parte o principal componente aqui vão ser as APIs e o SDK onde eu vou cuidar da instrumentação.

**[04:45]** Vai ser a especificação aqui de comunicação, a interface de comunicação, e o SDK vai ser a implementação que eu vou utilizar em diversas linguagens diferentes. Então, por exemplo, aqui, se você entrar na documentação do OpenTelemetry, você vai ver que eu tenho aqui suporte a várias ferramentas diferentes só eu tenho aqui ac mais mais. Net errangue go Java JavaScript PHP Python Ruby rush Swift e outros então cara você programa em alguma dessas linguagens, você vai poder utilizar o OpenTelemetry sem problema, certo? Além disso, aqui eu tenho a parte de instrumentação.

**[05:31]** Eu tenho a parte onde eu vou coletar as informações de uma forma padronizada e vou ter o SDK me ajudando ali na linguagem de programação que eu utilizo. Agora, como é que eu faço para coletar essas informações e ter ali essas informações disponíveis? Eu vou utilizar o Open Telemetry Collector, o Hotel Collector, certo? Esse cara aqui vai ser responsável por centralizar todas as informações que vão ser enviadas por diversos microserviços ou diversos serviços diferentes. Então, o Hotel Collector é um hub onde você vai enviar todas as informações de observabilidade.

**[06:16]** E a partir dele, eu posso enviar para qualquer ferramenta que eu queira. Posso enviar para um Prometheus os meus dados de métrica, os meus dados de log, posso enviar para um GrafanaLock, posso mandar os meus dados de trace para o IEG, e o legal é que eu posso mudar se eu quiser. Pô, não quero mais utilizar o Prometheus. Não tem problema. Eu posso pegar aqui e remover o Prometheus, certo? Daqui do Collector, não vou enviar mais Prometheus e vou enviar para uma outra ferramenta de métrica. Mesma coisa para Log, mesma coisa para Trace e por aí vai, certo? Então, o OpenTelemetry é uma solução completa para instrumentação e também para telemetria.

**[07:02]** E você pode plugar ele nas ferramentas que você vai utilizar e aí de novo você pode fazer isso com diversas ferramentas diferentes no mercado porque hoje ele virou um padrão aberto adotado pelas principais ferramentas Beleza então por isso que o Open telemetry é ferramentachave quando a gente fala em observabilidade, quando a gente fala em instrumentação e quando a gente fala em telemetria, certo? É claro que você utilizar o OpenTelemetry não vai excluir o fato de você ter que saber as métricas que você vai coletar, os tipos de métricas que você vai coletar, a forma que você vai trabalhar com o log e também a forma que você vai trabalhar com o trace. Mas relaxa, porque tudo isso a gente vai ver nas próximas aulas, onde eu vou mostrar para você como instrumentar corretamente as métricas, como instrumentar corretamente os logs e também como instrumentar corretamente os traces. Então, vamos lá!

---

← [Observabilidade](../m01-introducao/dp19-m01-a02-observabilidade.md) · [Introdução](../m02-instrumentando-metricas/dp19-m02-a01-introducao.md) →
