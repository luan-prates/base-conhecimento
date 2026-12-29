---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 9
titulo: "Node Selector - Prática"
duracao: "08:35"
status: transcrita
conteudo_id: 830
video_id: "9156cb73-44fb-4af5-b920-739b1f1e6529"
temas: []
---

# Node Selector - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Gerenciamento de Labels em Nodes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a08-gerenciamento-de-labels-em-nodes.md) · [Node Affinity - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a10-node-affinity-introducao.md) →

## Conteúdo

Manifesto de Exemplo

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 10
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: fabricioveronez/web-color:blue
        ports:
        - containerPort: 80
        resources:
          requests:
            cpu: 500m
            memory: 512Mi
```

## Transcrição

**[00:00]** Bom, então vamos ver aqui na prática como trabalhar com o Node Selector. Eu tenho aqui uma aplicação, certo? Aqui eu tenho o manifesto de uma aplicação. É a aplicação WebColor, tão simples quanto isso, que a gente já fez aqui diversas vezes. Inclusive eu botei aqui um resource request de propósito para ele ter ali alguns requisitos para endereçar os pods dentro dos meus worker nodes e eu vou fazer o seguinte, eu vou fazer o deploy desse cara, kubectl apply-f deployment. O arquivo de manifesto, esse arquivo que eu estou utilizando vai estar embaixo na plataforma. E aí se eu visualizar aqui agora com o kubectl get pods, eu vou ter aqui a minha réplica sendo executada.

**[00:55]** Vou executar aqui o kubectl get pods menos o wide, para a gente ver aqui em qual worker node ele foi endereçado. Aqui, no caso, ele está no AKS, default, parará aqui 05. Beleza? no caso ele está no AKS, default parará aqui 05, beleza? Então aqui ele vai endereçar em qualquer worker node, em qualquer máquina aqui do meu cluster Kubernetes. Se eu vir aqui e colocar, sei lá, 10 aqui e aplicar novamente, ele vai fazer aqui a criação de todas as outras répteis E vai endereçar aqui em qualquer worker node E vai colocar lá em qualquer máquina que faz parte do meu cluster Kubernetes Porque eu não tenho nenhum requisito especial Não tenho nenhuma alteração aqui de seleção dos meus worker nodes Agora eu vou fazer o seguinte Eu tenho 6 worker nodes agora eu vou fazer o seguinte eu tenho seis worker nodes aqui eu tenho seis máquinas aqui formando o meu cluster eu vou fazer o seguinte eu vou pegar aqui do 0 ao 2 0 1 e 2 e vou colocar o disk type como ssd e nos outros três aqui eu vou colocar como HD Beleza então vamos lá vou utilizar aqui o comando kubectl label certo Node e vou colocar a label nodes e vou colocar aqui cada uma das máquinas aqui do meu crosta kubernetes eu vou botar aqui o disk type certo como ssd certo beleza aí alterou aqui vamos botar aqui o 1 beleza adicionei aqui também, vou botar aqui o 2, e aí ok, foi lá, jáar agora aqui o 4, beleza?

**[03:08]** E aqui o 5, certo? Então, coloquei aqui label em cada worker node. Para verificar se realmente eu coloquei em todos, eu posso executar aqui o kubectl describe node, certo? E ele vai mostrar aqui para mim né todos né vai mostrar todos aqui eu posso verificar ou eu posso fazer aqui o seguinte ctrl describe node e rodar aqui um grep onde eu coloco aqui o disk disk type certo e aí ele vai mostrar aqui para mim. Eu tenho três máquinas com SSD e três com o HD, certo? Então, ok.

**[03:54]** Agora eu vou fazer aqui o seguinte. Eu vou voltar aqui no meu manifesto e eu vou adicionar o Node Selector para a gente trabalhar aqui e fazer a distribuição desses pods otimizando aqui pra utilizar o node selector. Vamos supor que esse meu pod aqui, ele tem como requisito executar, ou melhor, ser executado em um ambiente onde eu tenho um disco SSD, porque consome muito I.O.U, como por exemplo um banco de dados, então eu preciso de alta performance e eu quero rodar ele em uma máquina que tenha SSD. Eu vou utilizar o Node Selector. Para isso eu venho aqui e coloco Node Selector, aí tem que estar no mesmo nível aqui dos containers, no mesmo nível aqui dos containers, que é uma configuração do pod, e você vai colocar aqui disk type, botar aqui como SSD. Pô, Fabrício, é só isso? É tão simples quanto isso, né? Como eu disse, é a forma mais simples de você selecionar os nós que você vai executar a sua aplicação no Kubernetes. Então, eu venho aqui agora, e agora agora vou fazer o seguinte kubectl apply-f deployment e eu vou combinar aqui com a execução do watch pra gente ver essa troca acontecendo kubectl get pod e eu vou colocar aqui o "-o wide", pra gente ver ele fazendo essa alteração aqui.

**[05:30]** Vamos lá, ele aplicou, e agora a gente vê aqui, ele terminando, e criando essa nova versão agora com o Node Selector. o node selector e se você reparar ele vai começar a executar as minhas réplicas somente naqueles worker nodes que eu tenho lá ó aqui ó que eu tenho né o a label como o disk type ssd e aí olha só que interessante você vê que mesmo eu colocando o selector e eu tendo aqui ó alguns pods entrando em pending ou seja eu não tenho nenhuma máquina que obedeça a todos os requisitos para rodar esse pod ele vai ficar aqui pendente ele não vai executar em nenhum outro worker node ah fabrício mas eu tenho os worker nodes lá que tem recurso computacional disponível tudo bem não importa não interessa ele não tem aqui né esse essa label aqui disk type como ssd e como eu defini aqui o resource request eu defini aqui recurso mínimo para ele se pode ser executado ele vai ver que cara não tem nenhuma máquina que tenha essa disponibilidade não tem nenhum nó aqui no meu curso da kubernetes que tem essa disponibilidade ele vai ficar aqui em pending e aí ou eu coloco label em alguma máquina aqui em algum worker node para ele obedecer esse requisito ou eu vou ter que realmente

**[07:17]** esperar ou diminuir aqui a quantidade de réplicas eu no caso caso posso vir aqui, botar 8 e aí ele vai fazer aqui a redução de réplicas e vai ficar aqui tudo certo. Mas se eu aumentar ele vai entrar em pending porque não tem nenhum worker node que obedeça todos os requisitos de recurso computacional e também ter o node selector então de novo onde é que você vai utilizar esse recurso quando você quiser especificar um perfil de máquina para executar o seu pod e essa forma aqui é a forma mais simples, mas também é a forma menos flexível de você trabalhar, porque se você não tiver nenhuma máquina que tenha essas condições, ele simplesmente não vai executar.

**[08:14]** Agora vamos fazer o seguinte, vamos ver como trabalhar com o Node Affinity, que é uma forma muito mais flexível e também rebuscada, onde você consegue colocar muito mais recursos muito mais inteligência na hora de decidir a forma de executar sua aplicação no kubernetes baseado no nós do seu

---

← [Gerenciamento de Labels em Nodes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a08-gerenciamento-de-labels-em-nodes.md) · [Node Affinity - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a10-node-affinity-introducao.md) →
