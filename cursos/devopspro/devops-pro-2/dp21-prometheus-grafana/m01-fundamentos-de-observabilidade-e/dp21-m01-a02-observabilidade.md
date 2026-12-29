---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Fundamentos de Observabilidade e Métricas"
aula: 2
titulo: "Observabilidade"
duracao: "04:39"
status: transcrita
conteudo_id: 1293
video_id: "f96266df-7627-486b-8959-7a246df4a0c1"
temas: []
---

# Observabilidade

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Fundamentos de Observabilidade e Métricas](dp21-m01-fundamentos-de-observabilidade-e.md)

← [Introdução](../m01-fundamentos-de-observabilidade-e/dp21-m01-a01-introducao.md) · [O que são métricas ?](../m01-fundamentos-de-observabilidade-e/dp21-m01-a03-o-que-sao-metricas.md) →

## Transcrição

**[00:00]** Antes da gente começar aqui a falar sobre métrica, vamos subir um pouco mais o nível e falar sobre observabilidade, para que você entenda o que é métrica depois e qual é o papel da métrica em observabilidade, porque no final nós queremos chegar na observabilidade. E o que é observabilidade? Observabilidade é um fundamento na engenharia de software, engenharia de solução, onde eu tenho a capacidade de entender o que está acontecendo na minha aplicação e também no meu ambiente. Então isso significa que quando uma aplicação é observável, ela tem observabilidade, eu sei exatamente o que está acontecendo. quantas requisições estão chegando, consumo de recursos, os eventos que estão acontecendo ali na minha aplicação, as comunicações externas, tudo isso eu tenho visibilidade. E aí, com observabilidade, eu consigo me antecipar em relação a problemas, eu consigo ter um guia para me ajudar a identificar a causa e a raiz de um problema.

**[01:04]** eu consigo entender as melhorias que eu preciso fazer na minha aplicação, no meu ambiente. Então, observabilidade acaba sendo um dos pilares fundamentais quando a gente fala em DevOps. Porque como eu vou saber se a entrega que eu fiz, ela realmente teve melhoria? Ela trouxe eficiência no meu processo, no meu fluxo ou no meu produto final? eu preciso saber o que está acontecendo nesse exato momento na minha aplicação, nessa minha nova implementação. E aí, observabilidade entra justamente para isso. Então, para você aplicar DevOps, para você ter as práticas de DevOps no seu dia a dia, no seu projeto, com a sua equipe, você precisa ter observabilidade, porque senão você não consegue dar o feedback para as pessoas, para as equipes responsáveis. Então, Não tem como fugir, você precisa entender como aplicar observabilidade. Agora, como é que eu faço isso? Observabilidade, ela tem ali como fundamento três pilares, métrica, log e trace. Então, é aí que entra a métrica. A métrica, ela é um dos pilares da observabilidade. E quais são esses outros pilares?

**[02:17]** Primeiro, como eu já disse, é a métrica, onde eu vou ter aqui os dados numéricos agregados ali em linha do tempo e a gente vai ver mais aqui pra frente. Então eu vou ter ali gráficos mostrando CPU, memória, quantidade de acesso e tudo mais. O segundo pilar é o log. O log vai ter o registro dos eventos que estão acontecendo na minha aplicação. Então por exemplo, entrou um usuário novo, está fazendo uma autenticação, você vai ter um evento de autenticação, foi feito uma compra de um produto. Log tem muito mais dados textuais, não está relacionado a dados numéricos.

**[03:05]** América. E o terceiro pilar é o Tracing. O Tracing vai ter os eventos também, mas diferente do Log que tem os eventos relacionados à aplicação, ao contexto do seu serviço, do seu microserviço, o Trace vai registrar os eventos da jornada completa da sua requisição. Então ele vai mostrar todo o fluxo que uma requisição é feita, todo o fluxo que um processo é feito passando por diversos... Processo não, mas uma requisição ou um fluxo de execução. E aí o Trace vai passar por diversos serviços. Ele vai passar por diversos microserviços. Então o Trace tem um registro de todos os eventos independente da borda. Ele vai passar por todas as fronteiras que a sua aplicação transita. Então, se você quer um nível mais granular e específico para o seu serviço, para a sua aplicação, você vai usar o log. Agora, se você quer o fluxo completo que vai ser feito, você vai utilizar o Trace.

**[04:08]** Você vai ter outros cursos aqui na formação referentes a log e trace, mas o objetivo aqui é que você entenda esses três pilares, você saiba que ele vai fazer parte da observabilidade porque a gente vai focar aqui em métrica, mas saiba que é importante você implementar métrica para que você tenha observabilidade e ela é um dos três pilares da observabilidade, certo? Então agora vamos entender mais sobre métricas.

---

← [Introdução](../m01-fundamentos-de-observabilidade-e/dp21-m01-a01-introducao.md) · [O que são métricas ?](../m01-fundamentos-de-observabilidade-e/dp21-m01-a03-o-que-sao-metricas.md) →
