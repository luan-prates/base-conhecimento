---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 16
titulo: "Taint e Tolerations - Introdução"
duracao: "02:34"
status: transcrita
conteudo_id: 837
video_id: "b1643ff9-6216-47bb-95d6-9b7e6990ab57"
temas: []
---

# Taint e Tolerations - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Pod Affinity - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a15-pod-affinity-pratica.md) · [Taint e Tolerations - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a17-taint-e-tolerations-pratica.md) →

## Transcrição

**[00:00]** A gente falou até agora sobre o Node Select, o Node Affinity e o Pod Affinity. Se você reparar, todas essas regras de afinidade, elas estão relacionadas à afinidade do pod com o nodo Cluster Kubernetes, com o Worker Node ou com outros pods. Mas agora, eu quero falar com você sobre Tent e Toleration. Esse cara ele faz um processo inverso, ele cria ou melhor, ele define afinidade a nível de nota, a nível do seu worker node. Funciona mais ou menos assim. Quando eu trabalhei das outras vezes com o Node Affinity, com o Node Selector, eu coloquei toda a definição de vínculo do pod com o worker node no meu pod.

**[00:49]** Agora, com o tent, eu marco um worker node, uma máquina que faz parte do meu cluster Kubernetes, com uma característica. Eu dou um tent nela, eu dou uma marcada nela, em que a partir dessa marca eu defino qual vai ser a regra de execução dos pods dentro dele. Eu posso, por exemplo, marcar uma flag aqui, marcando ele aqui como, sei lá, um red da vida, e falando assim, cara, quem não tiver essa esperança, quem não estiver preparado para executar aqui dentro desse worker node com o Tent, ele não vai ser executado aqui nesse nó. E eu tenho alguns níveis de Tent, eu tenho o Node Scheduler, eu tenho o Preferred Node Scheduler para preferência de execução, de agendamento, onde esse cara não vai ter preferência no processo de agendamento da minha aplicação.

**[01:47]** E eu tenho no Execute, ele não vai ser executado. Então, toda vez que eu vou trabalhar com um Tent, eu vou marcar um worker node, um nó do meu cluster Kubernetes, e no meu pod, eu tenho que criar uma tolerância, ou seja, o meu pod vai ser permitido executar nesse node que eu marquei, que eu adicionei um temp. Então funciona mais ou menos dessa forma. Eu crio um vínculo do meu pod com o nó a nível de nó, não mais a nível de pod. As características de preferência de execução vão estar vinculadas no nó através do TENCH. E aí o pod vai ter simplesmente o toleration. Vamos ver na prática que você vai entender melhor como funciona.

---

← [Pod Affinity - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a15-pod-affinity-pratica.md) · [Taint e Tolerations - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a17-taint-e-tolerations-pratica.md) →
