---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Service Mesh e Istio"
modulo: "Observabilidade"
aula: 2
titulo: "O que você vai aprender"
duracao: "02:32"
status: transcrita
conteudo_id: 1403
video_id: "2f93712d-dcb7-4bf1-9e53-4a8d16a769c1"
temas: []
---

# O que você vai aprender

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Service Mesh e Istio](../dp22-service-mesh-e-istio.md) › [Observabilidade](dp22-m03-observabilidade.md)

← [Material Complementar](../m03-observabilidade/dp22-m03-a01-material-complementar.md) · [Introdução](../m03-observabilidade/dp22-m03-a03-introducao.md) →

## Transcrição

**[00:00]** Fala aí, galera! Beleza? Seja bem-vindo ou seja bem-vinda a mais esse capítulo aqui do nosso curso de Surface Mesh com Issue. E nesse capítulo, nós vamos falar aqui sobre um ponto muito importante em relação a trabalhar não só com o Ixo, mas trabalhar com o Kubernetes, trabalhar com aplicações distribuídas, com microserviços de uma forma geral. Nós vamos falar aqui sobre observabilidade com o Ixo, para que você tenha uma visão completa da sua aplicação e também do seu ambiente. E quando a gente fala em microserviços, cara, isso é essencial. É uma das coisas que diferencia o profissional de elite, que é o profissional que tem visibilidade completa da aplicação, uma visão 360 do que está acontecendo.

**[00:53]** quem que simplesmente coloca no ar, cruza os dedos e, cara, tomara que dê tudo certo. E a gente sabe que em algum momento dá problema e você se antecipar, você ter essa visibilidade vai fazer com que você detecte a causa raiz de uma forma mais rápida, você encontre a solução de uma forma mais rápida e que você tenha um feedback rápido para o seu cliente. Então, o que a gente vai ver aqui nesse capítulo? conceito de observabilidade no Istio, não vou falar aqui sobre o que é a observabilidade, a gente vai revisar aqui muito rápido sobre isso, mas vamos falar sobre a observabilidade no Istio. Depois, como configurar o nosso ambiente com as ferramentas que vão ser utilizadas aqui nesse capítulo e nas aulas.

**[01:39]** e a coleta e visualização de métricas utilizando o Prometheus. Além disso, nós vamos ver também como trabalhar com o Jaeger para ver o trace da nossa aplicação, ver toda a jornada e todo o fluxo da aplicação, não só pelo virtual service Destination Rule, mas a nível de observabilidade utilizando aqui o Jaeger e é claro o Grafana para visualizar tudo isso em dashboard. E nós vamos conhecer também uma ferramenta muito irada aqui que é utilizada junto com isso, que é o Kiali, para você ter uma visibilidade maior, uma visão macro do que está acontecendo ali com o fluxo de todas as suas aplicações. Então vamos lá. Tem muita coisa para a gente ver aqui. Vamos com tudo como elite e aprender mais sobre observabilidade.

---

← [Material Complementar](../m03-observabilidade/dp22-m03-a01-material-complementar.md) · [Introdução](../m03-observabilidade/dp22-m03-a03-introducao.md) →
