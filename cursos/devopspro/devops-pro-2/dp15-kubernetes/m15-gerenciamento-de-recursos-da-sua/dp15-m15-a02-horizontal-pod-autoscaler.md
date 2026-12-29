---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciamento de Recursos da sua Aplicação e dos Ambientes"
aula: 2
titulo: "Horizontal Pod Autoscaler"
duracao: "07:49"
status: transcrita
conteudo_id: 118
video_id: "e75bbb6d-8911-43a0-92f3-0ba8488796a4"
temas: []
---

# Horizontal Pod Autoscaler

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciamento de Recursos da sua Aplicação e dos Ambientes](dp15-m15-gerenciamento-de-recursos-da-sua.md)

← [Resource Request e Resource Limits](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a01-resource-request-e-resource-limits.md) · [Kubernetes Quality of Service (QoS)](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a03-kubernetes-quality-of-service-qos.md) →

## Transcrição

**[00:00]** Um outro recurso que eu posso utilizar quando eu configuro o Resource Request Limit é o HPA, que é o Horizontal Pod Auto Scale, que nada mais é do que o recurso de colocar a escalabilidade elástica do Kubernetes, fazer com que ele escale automaticamente, baseado nos valores que você parametrizou. No caso aqui, eu vou utilizar cpu eu tenho inclusive como criar customização de métricas para poder colocar com parâmetro por hpa mas é que eu não vou abordar isso aqui eu só vou utilizar realmente a cpu então para criar o hpa eu posso fazer de duas formas diferentes com arquivo yaml e com linha de comando eu vou fazer aqui com arquivo yaml vamos lá colocar aqui HPA.yaml e eu vou criar aqui o manifesto do HPA do horizontal pod autoscaling colocar aqui api version autoscaling v1 vou colocar aqui o kind vai ser horizontal pod autoscaler metadata, vou colocar aqui name

**[01:40]** hpa, vou colocar aqui hpa deploy e aqui o spec eu vou colocar aqui scale target ref eu vou colocar qual o tipo que eu vou utilizar para escalar no caso aqui vai ser um deployment certo deixa eu colocar aqui também o api version vai ser aqui no caso resource-container aqui beleza tranquilo colocar aqui min-replicas aí aqui é o número mínimo de réplicas no caso aqui eu vou colocar um e vou colocar aqui o máximo de réplicas igual a 20 e aqui vai ser o meu target CPU utilization percentage no caso que eu vou utilizar botar 50% ou seja quando ele chegar a 50% de utilização da CPU do request, a base é sempre o request.

**[03:10]** Ou seja, aqui está 100, vamos bater 50, aí ele vai começar a escalar a quantidade de répteis. Até que a quantidade de CPU consumida seja menor que 50. Mas quando ele diminuir, ele vai começar a diminuir o número de réplicas até o mínimo. Então agora eu vou aplicar esse cara. Kubectl apply f hpa. Apliquei. Beleza. Kubectl get hpa. hpa apliquei beleza cubctl get hpa retornou para mim target ainda não tem aqui a métrica que está sendo executado que também acabei de fazer o deploy e ele coloca aqui a quantidade de répteis, o tempo e a referência.

**[04:06]** No caso agora eu vou fazer novamente o cull para poder consumir aqui um valor alto de cpu para podera aqui no caso cpu a cpu modal de 130 eu vou aumentar aqui um pouquinho vou colocar 120 segundos vou fazer aqui a bucha novamente um get aqui e aí tem número de réplicas meu target quanto tá consumindo dá um tempinho aqui para ver se ele aumenta já aumentou para 81 então aqui vamos fazer aqui um top pegar aqui get hpa daqui a pouquinho vai começar a escalar. Olha lá, já aumentou aqui o número de réplicas.

**[05:08]** Se eu fizer aqui, pubctl get pods, olha lá, eu já tenho duas réplicas rodando desse meu pod. Eu não fiz nada, não aumentei réplicas, não fiz nada, deixei o HPA rodando e ele está fazendo isso para mim automaticamente. Olha lá, vou pegar aqui de novo, GetHPA, diminui um pouquinho ali o valor, e conforme eu for aumentando o valor de consumo de CPU, ele vai aumentando também o número de réplicas, porque ele quer balancear isso para mim. Vou pegar aqui o getPos, olha lá. Aqui, eu já estou com 3, porque eu estou com consumo acima de 50% ainda. Deixa eu fazer um top lá para ver cadê o cara tá com 131 ainda então enquanto esse aqui ainda tiver com consumo alto ele vai continuar replicar e vai replicar uma porrada até chegar a hora que vai começar a diminuir e aí ele vai diminuir também o número de réplicas pegar aqui vamos ver aqui ó cubicpr get top pods top pods e a diminuiu baixou aqui para zero de novo dá uma olhada no gethpa ela já está com zero daqui a pouco ele já vai começar a diminuir Pronto, aqui ó

**[07:13]** Agora ele tá com apenas uma réplica Eu tive que demorar Aqui ó, ele demora um tempo Se não me engano o default dele é 5 minutos Alguma coisa assim E ele vai lá E diminui a quantidade de réplicas automaticamente então além de proteger a aplicação com resource request e o nosso cluster com resource limit eu consigo habilitar o horizontal pod autoscaler para poder fazer essa escalabilidade elástica, dinâmica sem eu ter que ficar ali intervindo o tempo inteiro

---

← [Resource Request e Resource Limits](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a01-resource-request-e-resource-limits.md) · [Kubernetes Quality of Service (QoS)](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a03-kubernetes-quality-of-service-qos.md) →
