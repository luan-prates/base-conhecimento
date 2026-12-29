---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciando a distribuição dos Pods"
aula: 4
titulo: "Pod Affinity e Pod Antiaffinity"
duracao: "01:43"
status: transcrita
conteudo_id: 142
video_id: "c5803e3d-54ee-4a92-bfb6-51d0096362f4"
temas: []
---

# Pod Affinity e Pod Antiaffinity

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciando a distribuição dos Pods](dp15-m19-gerenciando-a-distribuicao-dos-pods.md)

← [Node Affinity](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a03-node-affinity.md) · [Pod Affinity AntiAffinity Exemplo](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a05-pod-affinity-antiaffinity-exemplo.md) →

## Transcrição

**[00:00]** Eu já falei muito sobre regras de afinidade e seleção em relação ao nó, mas eu posso ter também regras referentes a um pod. É isso aí, eu posso ter um pod que tem regras de afinidade, mas com o que? Com outro pod. Pô Fabrício, mas onde é que eu vou utilizar esse cara? Imagina o seguinte cenário, você tem uma API e você tem um cache dessa API, você tem lá um redis, por exemplo não faz sentido eu colocar o meu pod no mesmo nó que o redis, para garantir menos latência? Faz total sentido, então utilizar a regra de afinidade me dá esse controle e você consegue também criar uma anti-afinidade, que dois pods não fiquem juntos no mesmo nó.

**[00:46]** Aí você me pergunta de novo, para quê? Vamos imaginar o seguinte cenário. Você tem a mesma API e você quer ter alta disponibilidade dessa API. Não faz sentido você ter uma réplica, você ter pelo menos dois pods desse cara. Mas e se eles forem endereçados no mesmo nó? Isso pode acontecer. Para isso você cria uma regra de anti-afinidade. Eu não quero que os mesmos pods, os mesmos tipos, os mesmos valores sejam endereçados no mesmo nó. É claro, você não pode colocar isso escrito em pedra. Não pode ser algo obrigatório porque pode acontecer algum caso que ele seja necessário agendar no mesmo nó mas aí você coloca isso como uma regra preferencial assim você consegue garantir alta disponibilidade da sua API vamos dar uma olhada

---

← [Node Affinity](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a03-node-affinity.md) · [Pod Affinity AntiAffinity Exemplo](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a05-pod-affinity-antiaffinity-exemplo.md) →
