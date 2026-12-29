---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 14
titulo: "Pod Anti Affinity - Prática"
duracao: "18:47"
status: transcrita
conteudo_id: 835
video_id: "caac5e50-551a-4678-a842-3ff1e15211cf"
temas: []
---

# Pod Anti Affinity - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Pod Affinity e Anti Affinity - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a13-pod-affinity-e-anti-affinity-introducao.md) · [Pod Affinity - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a15-pod-affinity-pratica.md) →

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
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-green
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web-green
  template:
    metadata:
      labels:
        app: web-green
    spec:
      containers:
      - name: web-green
        image: fabricioveronez/web-color:green
        ports:
        - containerPort: 80
        resources:
          requests:
            cpu: 500m
            memory: 512Mi
```

## Transcrição

**[00:00]** Então vamos lá, vamos começar aqui a especificar as regras de afinidade e anti-afinidade na prática. Eu tenho aqui como exemplo, nosso primeiro exemplo, vai ser uma aplicação simples, o WebColor. E eu vou colocar aqui primeiro o WebColor Blue. Esse manifesto e o próximo que a gente vai usar vai estar aí embaixo na plataforma para você utilizar aqui junto comigo. Então eu vou fazer aqui o seguinte eu vou criar 10 réplicas certo eu tenho seis nós aqui no meu cluster eu vou criar aqui 10 réplicas e vamos ver o que que vai acontecer cubctl apply-f deployment vou aplicar aqui e aí ele vai criar aqui vários para mim, né? Vai criar todas as réplicas. Cube CTL, GetPod, vou colocar aqui "-o", Wide.

**[00:50]** E aí o que vai acontecer? Como eu tenho 10 réplicas e tenho 6 nós no meu cluster, ele provavelmente, em alguns pods, ele vai colocar aqui no mesmo worker node, certo? Aqui no caso, não tem problema porque eu tenho vários nós né e eu tenho vários podes em outros nós né então esse cenário aqui né que o meu pode ele vai ser aqui eliminado quando o worker node morrer e eu não vou ter resiliência não vai acontecer mas é muito difícil eu reproduzi um cenário como esse aqui, porque não é comum acontecer. Mas, como isso pode acontecer, a gente tem que tomar as providências para que não aconteça. A gente não trabalha só com casos em que é difícil acontecer.

**[01:37]** Cara, bate o azar, acontece, a gente tem que prevenir isso. Então, eu vou só mostrar aqui uma forma de reproduzir algo parecido para você entender o que acontece com o anti affinity então aqui no caso a gente tem aqui ó um pode dois pode aqui no zero então a gente vai trabalhar agora com a anti afinidade para fazer esse cara não acontecer criar essa repulsa pelos dois podes dentro do mesmo worker Node certo então vamos lá eu vou voltar aqui e primeiro eu vou deletar aqui esse deploy atual vou vir aqui clubectl delete pod certo e menos é o melhor delete menos f deployment ele vai deletar aqui, e aí, beleza.

**[02:26]** Agora, a gente vai trabalhar com a anti-afinidade no pod. Depois a gente vai trabalhar com a afinidade. Então, para especificar o anti-afinidade no meu pod, eu vou vir aqui no mesmo nível do container, e eu vou definir aqui o campo affinity. Pô, Fabrício, mas é o mesmo campo que eu utilizo no Node Affinity? É, trabalhando com afinidade, não importa se é Node Affinity ou Pod Affinity ou Anti-Affinity, você vai colocar aqui, certo? Mas eu posso trabalhar aqui com o Node Affinity ou com o Pod Affinity ou Anti-Affinity. A gente vai trabalhar aqui primeiro com o anti affinity, certo? E aí, quando eu trabalho tanto com o pod affinity quanto o anti affinity, eu tenho também aqui a mesma regra do preferred during scheduling ou o required.

**[03:17]** Pode ser preferencial ou pode ser obrigatório, o required. E aí, depende do cenário. Aqui, no caso, como eu quero forçar que nenhum pod seja criado ali dentro do mesmo worker node, eu vou trabalhar com o required. Required doing scheduling ignored doing execution. Nossa, inglês perfeito. Mas, enfim, você entendeu eu vou trabalhar aqui para que esse campo seja obrigatório durante o scheduling, durante a eleição daquele pode ser executado em um nó, mas quando estiver executando não tem problema então se mudar algum elemento de label dentro do cluster Kubernetes do meu worker node que tenha é influência aqui não vai acontecer nada se já tiver sendo executado beleza e aí já até apareceu aqui o primeiro campo que é o topology key que é o topology key se eu vir aqui e executar kubectl get nodes pegar aqui primeiro nome do nó certo pegar esse nome do nó aqui e eu executar kubectl get nodes, pegar aqui primeiro o nome do nó, certo?

**[04:26]** Pegar esse nome do nó aqui, e eu executar o kubectl get, ou melhor, describe nodes, certo? E verificar aqui as labels do meu cluster, se eu subir aqui, você vai ver que eu tenho diversos elementos chave e valor, onde eu tenho aqui qual é o sistema operacional, qual é a distribuição, no caso eu estou utilizando aqui o Ubuntu, o sistema operacional, no caso é Linux, tem aqui arquitetura, tem aqui instância, tem aqui, cadê, tem aqui o hostname. Onde é que está o hostname? Cadê você? Hostname, cadê você? Cadê, cadê, cadê, cadê? Difícil de achar você, hein, Rucos Neto? Aqui, hostname.

**[05:12]** Aí eu tenho aqui o nome da minha máquina. Eu tenho a zona. Aqui a zona de disponibilidade, né? A minha availability zone, né? Que eu estou trabalhando, no caso, essa máquina aqui, essa instância, está aqui no IstUS2, eu tenho que ir à região. Então, o topology vai ser um desses elementos aqui de chave, vai ser uma das chaves adicionadas aqui nas minhas labels, que vão especificar o conjunto, o contexto que eu quero incluir essa afinidade ou essa anti-afinidade. Se eu colocar aqui, por exemplo, hostname, que o topology aqui vai ser o hostname, eu estou dizendo que essa regra vai ser aplicada em cada hostname diferente, ou seja, em cada nó do meu cluster Kubernetes diferente, em cada worker node.

**[06:03]** Se eu botar região, vai ser especificado por node. Se eu botar a região, vai ser especificado por região. Se eu botar variability zone, vai ser por variability zone. Mas na frente vai ficar mais claro isso, que a gente vai trabalhar com outros topology keys, certo? E aí você vai ver melhor. Mas basicamente é a qual conjunto que essa regra de afinidade ou anti-afinidade vai ser aplicada. E aí, eu vou colocar aqui, topology key, eu vou botar o hostname a princípio, porque eu quero que essa regra seja aplicada em cada máquina aqui, em cada worker node do meu cluster Kubernetes. Então, eu venho aqui, vou dar um clear e eu vou... Opa, vou voltar aqui primeiro, né? Antes de aplicar. Mas, definido aqui o topology key, agora, o e eu vou voltar aqui primeiro antes de aplicar mas definido aqui o topology key agora o que que eu vou colocar aqui a minha regra de anti afinidade o que que eu vou aplicar aqui como regra definida aqui nesse contexto nesse topology key certo e aí é muito parecido lá com o node affinity onde eu vou colocar aqui o meu label selector certo e eu vou colocar a expressão seguindo ali a mesma estrutura de expressão do Node Affinity onde eu vou colocar aqui o match expressions vou colocar aqui a chave como aí eu tenho que pegar aqui no caso a chave que eu vou utilizar vai ser aqui a label app, né?

**[07:26]** Porque eu estou agora fazendo em relação ao meu pod. Eu vou colocar aqui o app. Vou botar aqui o operator in. E aqui embaixo eu vou colocar o values. No values aqui, no caso, como eu quero uma anti-idade com todos os podes da com os mesmos podes da minha aplicação ou seja com as réplicas da minha aplicação eu não quero que uma réplica fique junto com a outra nos worker nodes eu vou trabalhar com a label app e aqui no caso o valor web blue então coloco dessa forma aqui então dessa forma que eu estruturei aqui, o que vai acontecer? O meu pod, o pod que vai ser criado aqui, ele não vai juntar com outro pod dentro do mesmo worker node.

**[08:16]** Vai criar essa repulsa entre os pods, certo? Então, eu vou fazer até o seguinte aqui. Eu vou trabalhar com uma réplica apenas, certo? Ou melhor, eu vou trabalhar aqui com duas réplicas a princípio. E eu vou executar aqui. kubectl apply-f deployment. Aí ele vai criar aqui. kubectl get nodes. Olha lá. Beleza. Opa. Get nodes. Get pods, né? Faz certo que dá certo aqui ó ele criou vou botar aqui o menos o wide a gente vê o que que vai acontecer e olha só que legal ele tá no zero e tá no 5 então vamos ver o que que vai acontecer se eu colocar aqui seis réplicas vou botar aqui exatamente 6 réplicas aí eu aplico né deixa eu botar aqui o apply beleza configurou agora eu dou um get pods-o wide olha só que interessante cada pod ficou dentro de um aqui, ó, worker node. Aqui, ó, tá vendo?

**[09:26]** E aí, agora que vem a parada. Se eu colocar aqui 8 e aplicar, vamos ver o que que vai rolar. Aplico aqui, vou dar um get menos o wide. Olha só que legal. Aqui, ó, eu tenho dois pods que estão impending. Por quê? Porque a regra de anti-afinidade, ela é required. Ela é obrigatória. Não pode juntar um pod no outro. E aí, ele não vai deixar. A não ser que eu crie um outro worker node. A não ser que eu escale aqui o meu cluster Kubernetes iradíssimo né agora putz beleza pô legal né a ideia aqui é fazer com que isso aqui não aconteça né que um pode não esteja junto com outro worker Node e eu tenha escala eu tenho a contingência da minha aplicação aqui em outros worker nodes. Mas se eu já tenho todos os pods aqui da minha aplicação, um pod em cada worker node, isso aqui pode acontecer de boa.

**[10:33]** Se eu tenho esse cenário aqui, onde cada pod está já em um worker node, esse problema de resiliência da minha aplicação beleza não tem problema porque se tiver os dois aqui morrer eu já tenho pode aqui em outros worker Node então eu posso alterar essa regra aqui de required para prefered para preferencial e aí eu posso vir aqui ó prefered preferred during scheduling e ignore during execution. E aí, muda aqui um pouquinho, né? Você vê que agora, ó, junto com o pod affinity term, né? Que eu tenho que botar aqui a topologia, eu tenho que botar o peso também. Você vê que a estrutura é diferente. Então, eu tiro esse cara aqui, certo?

**[11:21]** Tiro esse carinha aqui. Eu vou botar o peso da mesma forma que o Preferred Que eu fiz lá no Node Affinity Coloca aqui o peso e aí é de 1 a 100, mesma coisa E aqui eu coloco o Topology Key Muda só um pouquinho aqui a forma A formatação do meu cenário Eu coloco aqui dessa forma, certo? Só muda um pouquinho, eu vou entrar aqui com o Pod Affinity Term, vou botar o peso e aí aqui dentro eu coloco o Topology, coloco tudo mais. Você vê que eu tenho igualzinho o Node Affinity, uma Collection, eu posso colocar diversas expressões, diversos termos diferentes e cada um com um peso diferente e aí ele vai fazer essa essa junção das regras e vai eleger o nó que melhor atende na porque eu tô trabalhando com preferente quando eu tô trabalhando com required eu não tenho peso porque já é obrigatório então aqui que que eu vou fazer é primeiro eu vou deletar aqui na vamos deletar aqui esse cara cubctl delete-f deployment vamos matar aqui tudo é para gente ter uma distribuição aqui do zero eu vou colocar aqui o 6 de novo e aí você vai ver que ele vai obedecer a regra e vai fazer preferencialmente essa distribuição em cada worker Node né visando ali a resiliência e aí eu venho aqui ó get pods menos o wise já tá aqui ó 02 03 251 e o 4 agora se eu colocar aqui 10, ele vai distribuir.

**[13:06]** Ele não vai ficar em pending. Por quê? Porque eu botei como preferencial, não botei como obrigatório, como required. Então, eu venho aqui, aplico aqui, cubctl, apply, menos f, deployment. Aplico aqui. Olha lá, ele vai configurar. Se eu vir aqui, kubectl get pod, menos o wide. Aqui, olha. Ele vai distribuir. Todos eles vão estar distribuídos. Ok? Agora, vamos fazer o seguinte. Eu vou mudar aqui, kubectl delete, menos F. E vou deletar esse meu deploy aqui e vamos dar uma olhada aqui no seguinte eu vou executar aqui o kubectl describe node e eu vou fazer o seguinte eu vou trabalhar agora com a zona de disponibilidade com quantos data centers eu tenho aqui no meu cluster kubernetes, onde ele está distribuído dentro dos data centers da Azure, das zonas de disponibilidade.

**[14:17]** Eu vou pegar aqui, eu tenho aqui topology aqui, ó, zona. Esse carinha aqui. Eu vou fazer o seguinte, eu vou executar kubectl get ou melhor describe node e aí eu vou usar aqui um grep usando aqui essa label. E aí vai me mostrar aqui quantas zonas de disponibilidade eu tenho. Se você ver, eu tenho aqui três, ou seja, eu estou trabalhando com três data centers do Azure aqui no meu cluster Kubernetes, para ter a resiliência entre diversas zonas. Então, eu vou fazer o seguinte, eu vou mudar aqui o topology key para ele trabalhar com, na verdade, ao invés de nome, host name ele vai trabalhar com zona e aí o que que acontece?

**[15:10]** se eu colocar aqui, né? novamente, deixa eu comentar aqui, tá? eu vou comentar esse cara, tá? vou comentar aqui esse cara e eu vou copiar ele aqui pra gente trabalhar com required primeiro mesmo esquema que a gente fez antes vou pegar aqui certo vou botar aqui o required certo e vou copiar aqui dessa forma vou botar aqui certo aqui dessa forma beleza e não tá aqui direito aí vamos ver se tá certo agora tá certo aqui ó vamos lá beleza aqui também beleza então vou trabalhar aqui com o required, mesma ideia, eu vou colocar aqui 3, tá?

**[16:06]** Vou colocar aqui em 3, porque eu estou com 3 zonas de disponibilidade diferentes, e vou aplicar esse cara, kubectl apply-f deployment, aí vai aplicar kubectl get pod- o wide certo? aqui, ele vai estar distribuído em três zonas diferentes se eu colocar novamente aqui, quatro e aplicar, o que vai acontecer? vai ficar impenso por quê? porque eu mudei agora o topology key eu mudei o contexto aqui de afinidade e anti-afinidade do pod. Agora, não importa se ele está aqui em worker nodes diferentes.

**[16:52]** O que importa é a zona de disponibilidade. E aí, eu posso ter várias máquinas numa mesma zona de disponibilidade, mas o contexto é a zona de disponibilidade. Eu tenho um, dois e três. Então, se eu vir aqui agora, get pod-o-wide, ele está impend. Ele não vai ser agendado, ele não vai ser atribuído a nenhum worker node, porque aqui ele está como required. Se eu venho aqui agora e altero, alterar aqui Certo? Dessa forma Aí ele vai funcionar Por quê? Porque agora eu botei como Preferred Opa, não apliquei ainda Aqui, ó Get your wide Ah lá, ele tá aqui Deixa eu ver se eu botei aqui o Apply Botei, cadê aqui?

**[17:45]** Cadê aqui? Deixa eu deletar esse cara kubectl delete, menos f deployment kubectl apply, menos f deixa eu verificar se eu realmente botei preferred, ok tá, beleza, vamos botar aqui o deployment, ok e agora vamos botar o o Deformant. Ok. E agora vamos botar o "-o", o Wide. Olha lá. Agora ele foi. Agora ele está aqui trabalhando com um pod em uma mesma zona. Porque eu botei isso como preferencial. Não botei isso como obrigatório. Certo? Então, sacaram. Como é que eu posso trabalhar com a distribuição dos meus pods utilizando a anti-afinidade e o topology key para trazer disponibilidade para a minha aplicação?

**[18:33]** Isso aqui é fundamental quando a gente fala em alta disponibilidade e resiliência de aplicação. Agora, para não ficar muito longo esse vídeo aqui, a gente vai para o próximo vídeo para a gente ver como trabalhar com a afinidade.

---

← [Pod Affinity e Anti Affinity - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a13-pod-affinity-e-anti-affinity-introducao.md) · [Pod Affinity - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a15-pod-affinity-pratica.md) →
