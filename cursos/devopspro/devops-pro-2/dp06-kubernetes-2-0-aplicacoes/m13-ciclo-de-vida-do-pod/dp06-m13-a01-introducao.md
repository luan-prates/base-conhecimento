---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ciclo de Vida do Pod"
aula: 1
titulo: "Introdução"
duracao: "01:01"
status: transcrita
conteudo_id: 795
video_id: "bb1cffd8-ecd5-4b1a-928e-fe9c1f5d6662"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ciclo de Vida do Pod](dp06-m13-ciclo-de-vida-do-pod.md)

← [Executando na nuvem](../m12-ingress-controller/dp06-m12-a10-executando-na-nuvem.md) · [Os Ciclos de vida do Pod e dos Containers](../m13-ciclo-de-vida-do-pod/dp06-m13-a02-os-ciclos-de-vida-do-pod-e-dos-containers.md) →

## Conteúdo

Link para a documentação:

https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo ao nosso capítulo do Ciclo de Vida do Pod. Porque é tão importante quanto você saber criar um pod, saber utilizar os objetos corretamente para criar o seu pod e executar a sua aplicação, é importante você saber também o processo que o Kubernetes faz para criar o pod e também para fazer ali todo o processo de exclusão e eliminação do pod. E você vai ver que dá para fazer muita coisa e entender melhor esse processo e otimizar a sua aplicação. Então, aqui nesse capítulo, você vai entender sobre o ciclo de vida do pod e dos containers dentro do pod. Você vai saber como implementar o signterm e o signq nas suas aplicações e como isso impacta na execução aqui no cluster kubernetes vai entender o que é o post start e o pré-stop e também o init containers certo então vamos lá que tem muito conteúdo nesse capítulo aqui pra gente ver

---

← [Executando na nuvem](../m12-ingress-controller/dp06-m12-a10-executando-na-nuvem.md) · [Os Ciclos de vida do Pod e dos Containers](../m13-ciclo-de-vida-do-pod/dp06-m13-a02-os-ciclos-de-vida-do-pod-e-dos-containers.md) →
