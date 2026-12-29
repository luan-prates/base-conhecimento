---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Rules e Alertmanager"
aula: 1
titulo: "Overview do Módulo"
duracao: "02:32"
status: transcrita
conteudo_id: 1434
video_id: "f39f2ccb-f3da-4660-855b-c2b4bc1bf3f5"
temas: []
---

# Overview do Módulo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Rules e Alertmanager](dp21-m06-rules-e-alertmanager.md)

← [Variáveis, Compartilhamento e Boas Práticas](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a10-variaveis-compartilhamento-e-boas-praticas.md) · [Introdução a Rules no Prometheus](../m06-rules-e-alertmanager/dp21-m06-a02-introducao-a-rules-no-prometheus.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Bom, então até agora você já aprendeu como trabalhar com o Prometheus, criar as suas Queries utilizando o PromQR, trabalhando ali também com dashboards, mas esse capítulo aqui nós vamos dar mais um passo. Nós vamos dar o passo do passivo ao proativo. Fabrício, como assim? Cara, nós vamos começar a trabalhar com alertas. porque como é que é trabalhar com monitoramento, trabalhar com observabilidade de uma forma geral sem alertas, só baseado em dashboard? Acontece que você não tem uma pessoa que vai ficar o tempo inteiro olhando um dashboard, você não vai contratar um júnior, um estagiário, nada disso para ficar só monitorando o dashboard. Então quando você tem simplesmente o dashboard, não necessariamente você vai estar sabendo o que está acontecendo em tempo real. Você tem como visualizar caso você queira. Mas para você se antecipar, para você não descobrir o problema só quando o cliente liga, você precisa ter também alertas e notificações. É a mesma coisa que você ter uma câmera monitorando a sua casa ou seu ambiente e você não tem ali um sistema de alerta. Você vai ver ali a pessoa transitando naquele cômodo, na sua residência ou no seu escritório, enfim, mas você não vai saber naquele momento caso você não esteja vendo a câmera. Então é por isso que é importante você ter um monitoramento proativo, onde o sistema detecta e também notifica. Então o que a gente vai fazer aqui nesse módulo? Nós vamos trabalhar com dois elementos muito importantes do Prometheus,

**[01:40]** que é o Recording Rules, certo? Que você vai ver que funciona não só para a parte de alerta e notificação, mas também para processamento de quags, computar o processamento de quags no Prometheus. E a gente vai utilizar inclusive aqui conceitos de SRO, conceitos de SRE aqui envolvidos. E nós vamos também trabalhar com Alert Manager. Eu vou mostrar para você como trabalhar com as regras de alertas, como você vai criar as suas rotas e tudo isso utilizando aqui o nosso exemplo, o TechCommerce, utilizando tanto o ambiente com Docker Compose e Kubernetes. Exatamente o que a gente tem feito aqui no decorrer de todo o curso com Prometheus e com Grafana. Então agora vamos ver aqui como trabalhar com registros de regras, e também com alertas. Então, bora lá!

---

← [Variáveis, Compartilhamento e Boas Práticas](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a10-variaveis-compartilhamento-e-boas-praticas.md) · [Introdução a Rules no Prometheus](../m06-rules-e-alertmanager/dp21-m06-a02-introducao-a-rules-no-prometheus.md) →
