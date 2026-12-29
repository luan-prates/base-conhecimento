---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ciclo de Vida do Pod"
aula: 5
titulo: "Post Start e Pré Stop"
duracao: "01:19"
status: transcrita
conteudo_id: 799
video_id: "a5928196-005e-4ce7-98a7-bd9c97ceb6ba"
temas: []
---

# Post Start e Pré Stop

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ciclo de Vida do Pod](dp06-m13-ciclo-de-vida-do-pod.md)

← [Signal SIGTERM e Signal SIGKILL - No Kubernetes](../m13-ciclo-de-vida-do-pod/dp06-m13-a04-signal-sigterm-e-signal-sigkill-no-kubernetes.md) · [Post Start e Pré Stop - No Kubernetes](../m13-ciclo-de-vida-do-pod/dp06-m13-a06-post-start-e-pre-stop-no-kubernetes.md) →

## Transcrição

**[00:00]** Agora eu quero falar com você sobre o post-start e o pré-stop. O que são esses dois caras? O post-start e o pré-stop nada mais são que interceptadores do ciclo de vida do pod. O post-start é executado logo depois que o meu pod, o meu container, ele é inicializado. E o pré-stop é executado antes do meu pod entrar em estado terminated, antes de encerrar os containers do meu pod. E aí eu consigo colocar eventos para tratar qualquer tipo de situação vinculado ao meu container. E o que você pode fazer aqui com o post-start e o pré-stop? Você pode executar qualquer comando. Então vamos dizer que você queira disparar a notificação para algum lugar, ou você queira baixar algum arquivo para ser utilizado ali no container, você pode utilizar o poststat, no caso vai ser depois que o container inicializou, e o pré-stop você pode utilizar, por exemplo, para notificação ou alguma manipulação dentro do container que você precise, algum comando de encerramento ou algo do tipo.

**[01:08]** É importante o seguinte, a execução dele é feita apenas uma vez, mas não existe ali uma garantia de execução sempre. Então, toma cuidado com a utilização dele.

---

← [Signal SIGTERM e Signal SIGKILL - No Kubernetes](../m13-ciclo-de-vida-do-pod/dp06-m13-a04-signal-sigterm-e-signal-sigkill-no-kubernetes.md) · [Post Start e Pré Stop - No Kubernetes](../m13-ciclo-de-vida-do-pod/dp06-m13-a06-post-start-e-pre-stop-no-kubernetes.md) →
