---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Passos práticos"
aula: 4
titulo: "Control Plane e Workers"
duracao: "03:34"
status: transcrita
conteudo_id: 17806
video_id: "46f6a8cb-a61e-480e-adc2-b9c8923d8713"
temas: []
---

# Control Plane e Workers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Passos práticos](f423-m02-passos-praticos.md)

← [Criando Clusters K8S](../m02-passos-praticos/f423-m02-a03-criando-clusters-k8s.md) · [Criando PODs e escalando](../m02-passos-praticos/f423-m02-a05-criando-pods-e-escalando.md) →

## Transcrição

**[00:00]** Então aqui nesse arquivo que a gente criou, esse kind.yaml, ele é a declaração não do Kubernetes, mas do kind, que ainda não tem a ver com o Kubernetes. A estrutura é a mesma porque a gente está falando de um arquivo YAML, mas eu escrevi especificamente do kind. Então se eu estivesse utilizando um Minikube, seria outra solução. Isso aqui é só para deixar registrado como o kind vai criar. Então vamos agora entender um pouquinho desses conceitos que eu já acabei trazendo. Então a gente tem aqui um Control Plane e um Worker, dois Workers. Vamos ali para a nossa lousa para ficar mais fácil de entender. Então, o que é o Control Plane? Vou colocar aqui o nosso Control Plane. Esse cara aqui nada mais é do que o cérebro do nosso cluster.

**[00:50]** É o cérebro do Kubernetes. Então tudo é gerenciado por ele. Então toda vez que você vê um Kubernetes, não necessariamente você precisa mexer nesse carinha. mas é ele que controla tudo. Então, por exemplo, quando você está em um ambiente gerenciado, GKE, EKS, enfim, ele tem um Control Plane, onde ele gerencia tudo isso. Então, ele tem alguns recursos bem importantes, como, por exemplo, um API Server, um Scheduler, Control Manager e um etcd, que ele mantém o estado do nosso cluster. Não se preocupe com esses conceitos, a gente vai ver isso nas práticas, mas você entenda que é um Control Plane. Então, pensa aqui. Deixa eu abrir nosso Docker aqui só para ficar mais fácil de entender. Então tem esse Control Plane aqui.

**[01:36]** Pensa nele como uma máquina onde tem o cérebro do Kubernetes rodando. E a gente tem aqui os nossos Workers, que são os nossos Nodes. Temos aqui os nossos Workers. Lembrando que eu posso ter vários Workers. Normalmente costuma ter três Workers. E quem gerencia esses Workers, ou seja, quem atrelou esses Workers, essas nossas máquinas, os nossos Nodes, a esse Control Plane. Então ele vai gerenciar tudo isso aqui. Então eles estão ligados. Então está tudo ligado a ele aqui. Tudo está ligado.

**[02:26]** Então o nosso Control Plane, ele tem todas as informações de todos os Workers que estão atrelados a ele. Então esses Workers são os nossos Nodes, que ele vai gerenciar aqui. Aí aqui dentro ele vai controlar onde ele vai colocar cada Pod, ele vai falar assim, ó, esse Pod. Eu não tô falando Pod, mas entenda por enquanto Pod como sua aplicação. Essa aplicação vai rodar duas cópias aqui, mais outras duas aqui, outras duas aqui. Ou se você quiser falar, não, tem como você também colocar um White Label aqui, um Label nesses Nodes. Falar, não, essa aplicação em específico vai rodar apenas nesse Node aqui porque ele tem um CPU mais otimizado para rodar certos processos. Enfim, então tudo isso no Control Plane ele consegue fazer essas distinções.

**[03:12]** Então ele tem todos esses estados, ou seja, Todas as informações armazenadas aqui e ele consegue gerenciar isso. Então, isso aqui de forma bem resumida é assim que funciona. Então, eu vou tentar trazer a teoria necessária e a prática realmente que funciona ao longo desse nosso treinamento. Beleza? Então é isso aí e bora continuar.

---

← [Criando Clusters K8S](../m02-passos-praticos/f423-m02-a03-criando-clusters-k8s.md) · [Criando PODs e escalando](../m02-passos-praticos/f423-m02-a05-criando-pods-e-escalando.md) →
