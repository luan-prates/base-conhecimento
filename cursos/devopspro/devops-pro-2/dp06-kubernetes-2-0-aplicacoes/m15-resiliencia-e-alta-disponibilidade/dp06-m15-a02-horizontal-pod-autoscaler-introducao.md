---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 2
titulo: "Horizontal Pod AutoScaler - Introdução"
duracao: "04:27"
status: transcrita
conteudo_id: 823
video_id: "dccd1e8a-fd53-4619-a5e6-b1d7e781406b"
temas: []
---

# Horizontal Pod AutoScaler - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a01-introducao.md) · [Horizontal Pod AutoScaler - Primeiro Exemplo](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a03-horizontal-pod-autoscaler-primeiro-exemplo.md) →

## Transcrição

**[00:00]** Bom, vamos começar então pelo HPA, ou Horizontal Pod Autoscaler. O que é o Horizontal Pod Autoscaler? É um recurso no Kubernetes onde você consegue escalar automaticamente as suas aplicações de forma horizontal. Ou seja, você consegue criar réplicas dos seus pods, criar cópias dos seus pods automaticamente, copias dos seus pods automaticamente, utilizando como métricas recursos de CPU, memória, métricas externas, métricas customizadas, dá para fazer isso de diversas formas diferentes. no kubernetes você vai criar o depoimento ali normalmente e você junto com o seu depoie você vai criar um novo objeto no kubernetes que vai ser o horizontal pode alto esquerda e nesse horizontal pode alto esquerda você vai ter as regras e as métricas que você vai levar em consideração para escalar a sua aplicação escalar os seus E aí você vai colocar uma quantidade mínima, uma quantidade máxima de escala e também as métricas que vão ser utilizadas.

**[01:10]** E aí, com isso, de tempos em tempos, o HPA vai sincronizar as informações, ele vai verificar as métricas da aplicação, vai verificar a quantidade de réplicas que tem disponível e vai aumentar ou diminuir caso seja necessário o período dessa verificação é mais ou menos de 15 segundos por padrão mas você pode alterar isso mexendo no parâmetro horizontal pode alto esquerdo e sim que pega assim eu anotei aqui para não esquecer. Quando você define isso no seu Controller Manager, você vai ter o ajuste de tempo. Certo? Então, se você quiser otimizar esse período, você vai fazer no Controller Manager.

**[01:55]** Beleza? Bom, mas é feito dessa forma, essa verificação. E ele vai fazer a escala. E você pode trabalhar com alguns tipos diferentes de métrica para trabalhar com horizontal pod de auto scale. Você pode utilizar o resource metrics, que são as métricas específicas do seu pod, como CPU, memória. Você pode criar métricas customizadas, principalmente utilizando as métricas do Prometheus. A gente não vai ver isso aqui, a gente vai ver isso no tópico de Prometheus, como fazer uso do Custom Metrics para criar o HPA. E você pode também utilizar métricas externas. Pode pegar, por exemplo, informações do SQS da AWS. Você pode pegar do RabbitMQ, ou seja, de diversos elementos para você fazer essas métricas.

**[02:43]** É importante aqui o seguinte, o horizontal pós de autoscale é um recurso nativo do Kubernetes. Tudo isso que eu estou falando aqui, você vai conseguir implementar sem nenhuma ferramenta externa. Claro, tem ali a ferramenta do Prometheus caso você trabalhe com o Custom Metrics, mas existem outras soluções no mercado como por exemplo o queda que é uma outra ferramenta que também torna possível você escalar os seus pode de forma horizontal utilizando eventos do kubernetes e eventos externos também tá mas é uma outra ferramenta ela não tá aqui no escopo do curso e é uma outra forma de você escalar a sua aplicação objetivo aqui é te mostrar como você faz isso com o kubernetes beleza então agora você entendeu aí como funciona o horizontal podscaler ou hpa vamos fazer isso aqui na prática para você ver funcionando aqui dentro do cluster kubernetes um ponto muito importante aqui tá eu vou fazer isso no ambiente da digitalocean mas você pode fazer em qualquer ambiente o importante é que você tenha o matrix server instalado você já sabe como fazer essa instalação porque a gente já viu lá atrás no módulo de gerenciamento de recurso. Então você vai fazer o mesmo setup aqui, não importa qual o cluster você estiver utilizando, mas eu aqui vou utilizar a Digital Ocean por diversos pontos, por questão da limitação de recurso, por questão de escalar, conseguir criar nós aqui caso eu precise, e também na hora de distribuir a aplicação vai fazer bastante sentido, certo?

**[04:26]** Então vamos lá.

---

← [Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a01-introducao.md) · [Horizontal Pod AutoScaler - Primeiro Exemplo](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a03-horizontal-pod-autoscaler-primeiro-exemplo.md) →
