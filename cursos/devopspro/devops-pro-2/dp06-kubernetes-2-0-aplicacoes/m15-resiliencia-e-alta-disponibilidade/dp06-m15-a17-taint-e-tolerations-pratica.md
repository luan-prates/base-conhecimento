---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 17
titulo: "Taint e Tolerations - Prática"
duracao: "11:13"
status: transcrita
conteudo_id: 838
video_id: "01277337-0582-4d02-ba54-9b12a0878520"
temas: []
---

# Taint e Tolerations - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Taint e Tolerations - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a16-taint-e-tolerations-introducao.md) · [Taint e Tolerations - Padrão do Kubernetes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a18-taint-e-tolerations-padrao-do-kubernetes.md) →

## Conteúdo

Manifesto Inicial

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-blue
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web-blue
  template:
    metadata:
      labels:
        app: web-blue
    spec:
      containers:
      - name: web-blue
        image: fabricioveronez/web-color:blue
        ports:
        - containerPort: 80
        resources:
          requests:
            cpu: 500m
            memory: 512Mi
```

 Documentação sobre Taint e Tolerations
 https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/#taint-based-evictions

## Transcrição

**[00:00]** Então vamos lá, vamos trabalhar aqui com o Tent e o Toleration. Eu tenho aqui os meus nós do cluster Kubernetes. Kubectl, GetNodes, eu vou ter aqui os meus worker nodes, certo? Nenhum deles tem aqui um Tent ou um Toleration. A gente pode ver aqui, ou melhor, tem um Tent, um Toleration, quem vai ter pode. Se eu vir aqui, Kubectl,ectl describe node, a gente consegue ver aqui todas as informações aqui do meu worker node. E se você verificar aqui, ó, eu não tenho nada. Aqui, ó, tem o tente nenhum. A gente consegue ver isso no describe dos meus nós, certo? E aí eu vou fazer agora o seguinte. Eu vou adicionar um tente aqui em um worker Node então eu vou colocar aqui no primeiro vou colocar aqui no primeiro worker Node kubectl get nodes aqui novamente porque eu tenho que pegar aqui o nome do meu no meu worker node e eu vou executar aqui também o kubectl tent nodes, botar aqui o nome do meu worker node, ok?

**[01:11]** Aqui, e vou adicionar aqui o tent. O tent, eu vou colocar o elemento chave valor, como se fosse uma label e também o efeito que esse tent vai ter. Se vai ser no scheduler, se é prefer no scheduler ou no execute. Então, a princípio, eu vou fazer aqui o seguinte, eu vou botar GPU, certo? Igual a verdadeiro. E eu vou colocar aqui como no scheduler, certo? E aí, opa, caramba, com C não, scheduler. Certo? D dessa forma aqui e aí não vai aí não vai permitir o agendamento aqui no nesse o que é no dia que a não ser que eu tenho uma tolerância ou no meu pode se eu executar aqui o cubo ctr describe Node colocar aqui o meu nó agora a gente vê lá eu vou ter aqui um tente no meu worker node cadê cadê tá aqui ó tente tá aqui ó eu já tenho o gpu no esquerdo e agora eu vou fazer o seguinte eu vou executar uma aplicação no meu cluster kubernetes aqui ó eu tenho é uma aplicação web color é justamente aqui o que a gente já utilizou de exemplo.

**[02:27]** E eu vou fazer o seguinte, eu vou criar aqui 10 réplicas, tá? Porque eu quero, cara, eu quero estourar aqui a capacidade do cluster Kubernetes. Vou executar aqui, o domínio cria, kubectl, apply-f deployment. Esse manifesto aí vai estar aí na plataforma aqui embaixo no vídeo, mas cara, normal é simplesmente um deployment aqui como a gente já fez com o request só pra gente limitar aqui o recurso computacional e conseguir escalar até um certo limite, se eu vir aqui cubectl get pods, eu vou ter aqui os meus pods rodando, e vamos ver o que vai rolar aqui. kubectl get pods, menos o wide, e aí vamos ver.

**[03:14]** Aqui, ó, todos os pods, eles não estão sendo executados no meu primeiro que tem um final zero. Por quê? Porque aí tem ali um tent. Então, se eu aumentar aqui porque eu ainda não cheguei no limite botar aqui 12 o que vai acontecer? provavelmente ele vai entrar aqui em impending, ah, aqui eu não apliquei ainda, aqui agora apliquei, vou dar um get pods e aí vamos ver aqui ainda não atingiu o limite, deixa colocar aqui vai 16 aumentar aqui mais um pouquinho e vamos ver que o que vai rolar e atipo agora assim ó já entrou aqui em penge eu tenho dois aqui em penge então aqui três na verdade e se eu vir aqui agora CubeCTL GetPod Menos o wide E colocar aqui Ele vai mostrar aqui para mim Que está impending E eu não tenho nenhum sendo executado aqui No meu cluster 0 Ou melhor, no meu worker node 0 Por quê?

**[04:22]** Porque ele está ali com o utente Então agora, o que eu vou fazer? Eu vou adicionar uma eu vou adicionar aqui pra ele suportar, né? O o agendamento ali naquele meu então eu venho aqui na na definição do meu e eu vou adicionar aqui, ó, certo? E aí, como é que vai funcionar aqui? eu vou adicionar aqui ó toleration certo e aí como é que vai funcionar aqui eu vou especificar aqui exatamente a label na vou botar aqui o que que no caso é o é o gpu igual a verdadeiro né gpu e o outro então vou botar aqui gpu vou adicionar aqui o operator certo que no caso vai ser o equal certo vou botar aqui o operador igual e vou botar aqui o valor o value que vai ser aqui no caso opa vai ser aqui no caso é verdadeiro eu vou botar aqui o true e aí eu tenho que botar também o efeito o effect que vai ser no caso o no schedule que foi justamente o efeito que a gente colocou lá no tente e aí eu vou executar esse cara se eu executar aqui agora o apply-f ele vai ficar aqui o configurou, e aí se eu vir aqui agora, ó, menos o wide, vamos ver aqui o que vai acontecer, vamos ver aqui, no caso aqui, aí já foi terminando aqui alguns pods, vamos ver aqui, ó, agora estão todos aqui em running, e se a gente olhar aqui, ó, agora eu estou rodando aqui no zero também.

**[06:05]** Certo? Agora eu vou fazer o seguinte. Eu vou criar aqui um outro Tent no meu Worker Node no zero. Eu vou adicionar aqui, utilizando o CubeCTL. Deixa eu limpar aqui para ficar melhor de enxergar. Aumentar aqui também. E vou executar o CubeCTL. é tente botar aqui tente o nome do meu nojo deixa eu ver se eu tenho aqui ó tem aqui o nome do meu nojo é isso eu fiz besteira que nós digitar o bctl é tente no de coloca aqui o nome e vou colocar aqui a bota aqui xpto tá xpto igual a verdadeiro e aqui eu vou adicionar como no executa executa vou adicionar aqui beleza cubicpr describe pode e aí eu coloco aqui ó ele opa a não não é pode o node putz faz certo dá certo né vem aqui node executo ele vai mostrar aqui para mim cadê cadê cadê cadê cadê cadê cadê cadê cadê cadê o meu tente tá aqui ó agora eu tenho o gpu verdadeiro no schedule e o no execute vamos ver o que vai acontecer aqui agora, kubectl get pod, vamos ver aqui, ele está em running mas olha só, aqui ele entrou em impending novamente por que? porque eu estou dizendo aqui, que ele não pode executar dentro desse worker node, se eu vir aqui, kubectl describe pod,

**[07:51]** coloco aqui, ele vai mostrar para mim aqui, ah, no caso aqui é porque não tem CPU na verdade, mas vamos lá, vamos matar esse carinha aqui, deixa eu vir aqui, kubectl, binit, menos f, botar aqui o deployment, certo? E eu vou executar aqui de novo, kubectl, apply, menos f, deployment, certo? E aí o que vai acontecer aqui? Kubectl, get pod, vamos ver aqui o que vai acontecer. Esse aqui está impede Por falta de recurso Então vamos fazer aqui o seguinte Ctl Get pod Menos o wide Vamos ver o que vai acontecer aqui Eu tenho Cadê aqui, cadê, cadê, cadê Eu tenho aqui Nenhum sendo executado aqui no meu cluster ou melhor no meu worker Node porque eu tô falando olha não pode executar não pode executar ali dentro desse dessa minha máquina certo então é importante você entender o que que você vai executar e quais são as regras que você vai utilizar se eu colocar aqui na deixa eu alterar aqui vamos tirar aqui o tente cl Node colocar aqui o meu worker Node e adicionar GPU e tirar aqui o esquerdo ele vai

**[09:42]** Ah, faz certo que dá certo Eu tenho que botar o nome Do meu worker node Kubectl Get node Peguei aqui o nome do pod Se eu vir aqui agora e executar aqui Tent node Colocando aqui Botar aqui o gpu E tirar esse cara Olha lá, eu vou tirar o tentent, vir aqui em get nodes e vamos ver o que que vai acontecer aqui com os pods. Cadê meu get pods aqui. Ele ainda vai estar em pending porque eu não quero que ele seja executado lá e aí ele vai ficar vendo constantemente e eu posso vir aqui, se eu vir aqui no Tent Node e tirar também o XPTO, ele vai funcionar, certo?

**[10:32]** Então, basicamente, é assim que eu trabalho com o Tent e o Toleration, agora eu tenho aqui tudo rodando. Quando eu trabalho com o Prefer Scheduling, eu coloco para ele não ter preferência. Quando eu defino para ele Prefer No Scheduling, eu coloco para ele não ter a preferência, mas ele vai acabar schedulando caso eu queira. Então, você vai trabalhar dessa forma com o Tent e com o Toleration. Vai estar a documentação aí embaixo, do Tent e do Toleration aí embaixo também, para você verificar, junto com o arquivo vai estar a documentação aí embaixo do template toleration aí embaixo também para você verificar junto com o arquivo de manifesto aqui beleza

---

← [Taint e Tolerations - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a16-taint-e-tolerations-introducao.md) · [Taint e Tolerations - Padrão do Kubernetes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a18-taint-e-tolerations-padrao-do-kubernetes.md) →
