---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 6
titulo: "Distribuição dos Pods no Kubernetes"
duracao: "04:17"
status: transcrita
conteudo_id: 827
video_id: "2596f55f-0300-4bb9-a88b-e0e75ec82f7c"
temas: []
---

# Distribuição dos Pods no Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Horizontal Pod AutoScaler - Métricas por container](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a05-horizontal-pod-autoscaler-metricas-por-container.md) · [Node Selector - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a07-node-selector-introducao.md) →

## Transcrição

**[00:00]** Show de bola! Então agora você sabe como trabalhar com o horizontal pod de autoscaler. Escalar as suas aplicações não é mais um problema dentro do Kubernetes. Mas tem um ponto muito importante aqui que deve ser sempre levado em consideração quando nós trabalhamos com aplicações escaláveis, gigante de porte e aplicações resilientes que precisam ter alta disponibilidade, que é a distribuição desses nossos pods dentro do cluster kubernetes por padrão o que que acontece quando eu quero criar ali um pod específico no meu cluster kubernetes eu tenho aqui ó um cenário mais ou menos com que nós vamos trabalhar né vários worker nodes um control plane tudo bem aqui poder deveria na verdade ter mais de um control plane mas vamos levar em consideração aqui um só porque o que importa mais aqui nesse cenário é o worker node toda vez que eu vou fazer uma solicitação para criar um pod dentro do meu cluster kubernetes o que que vou fazer? Eu vou fazer uma chamada aqui, me comunicando com o control plane, através do API server.

**[01:10]** Então, aqui eu vou utilizar o API server, certo? Deixa eu botar aqui, API server. Ok, aqui. E o API server vai receber essa especificação e vai passar para o scheduler, o scheduler ele vai receber essas especificações do pod que precisa ser criado com deployment, com replica set, com job, com cronjob, não importa, ele sabe que vai ser criado ali um pod, ele vai verificar todas as especificações desse pod, quanto tem de resource request, quanto tem de resource limit, outras características que a gente vai ver aqui nesse módulo para eleger qual o worker node vai executar esse pod, qual o worker node vai executar o meu container.

**[02:01]** Então ele vai levar em consideração os requisitos que são obrigatórios, como por exemplo, recursos disponíveis e também tem alguns outros elementos opcionais. E aí, levando em consideração todas as regras, ele vai pontuar cada worker node e o que tiver ali a maior pontuação vai ser o worker node eleito para que? Para executar ali o meu pod. E ele vai fazer isso com todos os pods. Então, se eu criar réplicas do meu pod, que ele escalar ali a minha aplicação, ele vai receber todas essas requisições de pod. Cada pod vai ter ali a especificação e vai ser eleito ali um worker node pra ele pra ele ser executado e aí eu posso ter aqui cenários onde eu vou ter várias réplicas da minha aplicação rodando, certo? Mas existem casos em que eu preciso determinar mais características ou botar mais peso em certas escolhas, certas definições para executar a minha aplicação.

**[03:08]** Certos requisitos vão ser obrigatórios e outros opcionais. Por exemplo, digamos que eu tenha aqui nos meus worker nodes máquinas com diversos cenários diferentes umas tem HD como SSD outras tem ali placa de vídeo para rodar a minha aplicação baseada em machine learning por exemplo então nem todas as configurações de máquina do seu Cluster Kubernetes vão ser iguais e você escolher a máquina corretamente para executar a sua aplicação vai fazer toda a diferença para você rodar sua solução de uma forma escalável de bom desempenho performando na maneira correta quase me fugiu aqui a palavra então agora eu vou mostrar para você alguns conceitos importantes para você entender como criar essas regras para que o scheduler direcione para as máquinas com os perfis corretos, certo? Então vamos começar com o Node Selector.

---

← [Horizontal Pod AutoScaler - Métricas por container](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a05-horizontal-pod-autoscaler-metricas-por-container.md) · [Node Selector - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a07-node-selector-introducao.md) →
