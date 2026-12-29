---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 4
titulo: "ReplicaSet - Introdução"
duracao: "03:28"
status: transcrita
conteudo_id: 641
video_id: "ca50e640-68a4-4425-b39d-989ee26b702d"
temas: []
---

# ReplicaSet - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [POD - Prática](../m03-primeiros-passos/dp06-m03-a03-pod-pratica.md) · [Labels selector - Introdução](../m03-primeiros-passos/dp06-m03-a05-labels-selector-introducao.md) →

## Transcrição

**[00:00]** Bom, você viu ali como é que o pod trabalha, como ele executa os containers no Cluster Kubernetes, mas também viu que ele não tem escalabilidade, não tem resiliência. E para ter isso no Kubernetes, para garantir essa escalabilidade e resiliência no meu pod, eu preciso ter um controlador acima do meu pod, que no caso aqui seria o replica 7. Como é que funciona o replica set em relação aos pods? O replica set vai ser criado acima aqui do meu pod. Aqui eu vou ter o meu replica set, certo? Dessa forma. E o replica set vai ter ali na configuração dele a quantidade de replicas que eu quero que seja executada no meu ambiente.

**[00:48]** No caso, a quantidade de réplicas do pod. Eu vou passar um template de pod, uma especificação de um pod. Eu vou falar, cara, roda, sei lá, três réplicas aqui. Vamos botar aqui, no caso, três... Opa, botei aqui errado. Mas vamos botar aqui três réplicas. réplicas igual a 3, e aí o que ele vai fazer? Ele vai criar aqui, opa, botar aqui no caso 3 réplicas, ele vai criar aqui no caso 3 cópias desse pod e vai gerenciar aqui para mim. Vai garantir que a quantidade de réplicas que eu definir vai ser a quantidade que vai estar sendo executada no cluster Kubernetes.

**[01:37]** Pode acontecer dele não conseguir colocar a quantidade de réplicas? Pode, por uma questão de falta de recurso computacional, indisponibilidade, pode acontecer algum BO, algum problema lá no cluster Kubernetes que ele não vai ter ali a quantidade de réplicas, mas ele vai sempre tentar garantir que essa quantidade seja igual. Então, o que acontece quando, por exemplo, um pod é eliminado lá no cluster Kubernetes. Seja porque alguém deletou, ou porque o nó que está executando ali, o pod morreu, caiu, perdeu conexão, enfim. Caso aconteça isso, ele vai criar aqui um outro pod aqui no lugar e vai ficar ali executando.

**[02:22]** A mesma coisa acontece se eu diminuir esse número de réplicas se eu botar aqui duas réplicas o que que ele vai fazer ele vai matar uma das réplicas e vai fazer o que com que a quantidade de réplicas que eu defini ali no meu réplica 7 seja a quantidade de pods que vão estar executando então ele garante para mim a escalabilidade, porque eu consigo aumentar aqui o número de réplicas e também garante para mim a resiliência, porque caso ali a minha réplica seja eliminada, caso delete ali a minha, alguma réplica aqui do meu pod, ele vai lá e cria outra no lugar. Lembrando, pode acontecer dele não conseguir? Pode, pode acontecer algum BO. da ruim lá no Cluster Kubernetes e não conseguir mas aí é um outro problema que você vai ter que investigar junto com a equipe de DevOps junto com a equipe de operação enfim é outro B.O. é outro problema certo bom então agora que você entendeu que o HEPCAS 7 faz o que é o controlador a função dele vamos fazer isso aqui na prática

---

← [POD - Prática](../m03-primeiros-passos/dp06-m03-a03-pod-pratica.md) · [Labels selector - Introdução](../m03-primeiros-passos/dp06-m03-a05-labels-selector-introducao.md) →
