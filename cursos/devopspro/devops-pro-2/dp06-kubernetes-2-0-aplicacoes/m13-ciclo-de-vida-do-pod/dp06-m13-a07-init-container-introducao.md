---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ciclo de Vida do Pod"
aula: 7
titulo: "Init Container - Introdução"
duracao: "01:41"
status: transcrita
conteudo_id: 801
video_id: "067e5cf9-f072-44fb-8672-402d489f2bdd"
temas: []
---

# Init Container - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ciclo de Vida do Pod](dp06-m13-ciclo-de-vida-do-pod.md)

← [Post Start e Pré Stop - No Kubernetes](../m13-ciclo-de-vida-do-pod/dp06-m13-a06-post-start-e-pre-stop-no-kubernetes.md) · [Init Container - Implementação](../m13-ciclo-de-vida-do-pod/dp06-m13-a08-init-container-implementacao.md) →

## Transcrição

**[00:00]** O post-start e o pré-stop, a gente viu que eles funcionam como interceptadores dos eventos de criação ali do meu container e do meu pod. Mas tem casos que eu realmente tenho que executar um processo ou mais de um processo na inicialização do meu pod. Isso precisa ser executado de forma independente, antes mesmo do meu container ser criado dentro do meu pod. E é para isso que eu vou utilizar o init container. O init container eu consigo relacionar uma sequência de containers que vão ser criados antes do meu container principal ou dos meus containers dentro do meu pod. É como se eu estivesse botando o meu carro para pegar no tranco. O init container dá aquela empurrada lá e eu pego ali, boto o meu pod para funcionar no tranco.

**[00:49]** O importante aqui é que quando eu defino os containers no meu init container para ser executado antes, eles vão ser executados de forma sequencial e eles precisam ser executados com sucesso para inicializar ali o meu pod. E basicamente eu estou criando realmente containers. Então resource limit, resource request tudo entra também aqui no init container e influencia na inicialização do seu pod e da sua aplicação. E você pode colocar o que você quiser. Você pode, por exemplo, fazer uma chamada de NSLOOKUP para verificar se você conecta, se você tem conectividade com elementos externos que são dependências da sua aplicação. Você pode baixar arquivo, você pode fazer o que você quiser no init container. Vamos ver na prática como utilizar esse cara.

---

← [Post Start e Pré Stop - No Kubernetes](../m13-ciclo-de-vida-do-pod/dp06-m13-a06-post-start-e-pre-stop-no-kubernetes.md) · [Init Container - Implementação](../m13-ciclo-de-vida-do-pod/dp06-m13-a08-init-container-implementacao.md) →
