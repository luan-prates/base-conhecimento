---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 15
titulo: "Pod Affinity - Prática"
duracao: "11:42"
status: transcrita
conteudo_id: 836
video_id: "c1483139-8de2-47c3-988b-f889df69311b"
temas: []
---

# Pod Affinity - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Pod Anti Affinity - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a14-pod-anti-affinity-pratica.md) · [Taint e Tolerations - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a16-taint-e-tolerations-introducao.md) →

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

**[00:00]** Bom, então agora vamos trabalhar com o pod Affinity. Eu quero criar afinidade entre os meus pods. Eu quero que um pod fique perto de outro. Então agora a gente vai ter dois pods diferentes. Daí a gente simula aqui uma aplicação e uma outra aplicação, um outro microserviço onde eles precisam ter comunicação ou um banco de dados. E eu quero esses caras juntos para diminuir a latência, diminuir o tempo de resposta, fazer com que seja mais rápido e ganhar muito mais eficiência pra minha arquitetura. Então, o que eu vou fazer aqui na verdade agora é isso aqui ó, eu tenho duas aplicações e eu quero colocar elas aqui pertinhos, uma pertinho da outra. Eu não quero, por exemplo, que aconteça isso aqui onde um ataque em um ok no de outra do outro o que a gente vai fazer isso pra o que hoje também para a região para a gente ver isso é com mais detalhes no caso aqui eu agora tenho duas aplicações eu tenho a web com o gol ea web color green e aí cara novamente é vai ser aqui, vamos botar que seja uma aplicação de banco de dados e a sua aplicação web, ou uma aplicação web se comunicando com o microserviço, o que importa aqui é você visualizar a aproximação deles através da afinidade.

**[01:20]** Eu vou rodar aqui duas réplicas de cada um, e aí vamos executar aqui, réplicas de cada um e aí vamos executar aqui kubectl apply-f deployment ele vai aplicar aqui e eu vou executar o kubectl get nodes para a gente ver aqui o que... ou melhor, kubectl get pods para a gente ver o que vai acontecer botar aqui o "-o wide", né? faz certo que dá certo para a gente ver a distribuição e aqui, olha o que vai acontecer. Vou colocar aqui o "-o wide", faz certo que dá certo pra gente ver a distribuição. E aqui olha o que aconteceu, a gente só pegou um caso que o blue ficou aqui junto com o green no mesmo worker node. Vamos mudar essa parada agora aqui criando a afinidade. Então eu vou utilizar aqui a mesma estrutura que eu fiz antes, só que ao invés de anti-affinity eu vou utilizar o affinity.

**[02:09]** Então vamos lá, vamos fazer aqui. Mesmo nível aqui do container, porque é a configuração do pod. Vou definir aqui o affinity. Vou definir aqui como pod affinity ao invés de anti-affinity. E eu vou fazer o seguinte seguinte vou colocar aqui como required né porque eu quero que seja obrigatório o topology que eu vou utilizar o deixa eu voltar lá que agora já não lembro mais de cabeça na minha cabecinha de vento cubicetr describe pode describe node certo a gente vai ver aqui qual é o topology do hostname vamos lá é kubernetes.io barra hostname é sempre bom você consultar para confirmar é comum esquecer gente faz parte e eu vou colocar aqui topology que vai ser o hostname e agora eu vou colocar aqui o label selector onde eu vou utilizar o match expressions e aqui vai ser um pouquinho diferente porque aqui eu vou continuar com o app key na da mesma forma eu vou colocar aqui o in também mas o valores vai ser diferente agora porque eu não vou colocar a label do meu próprio pode na porque eu não tô criando uma antes afinidade eu também não quero que um pode da minha aplicação fique perto do outro quero que o da aplicação web green seja próximo do web então vou colocar aqui a regra do app WebGreen. E aí os pods do Blue vão querer ficar perto aqui do Green.

**[03:48]** E aqui embaixo eu vou fazer a mesma coisa. Vou pegar aqui o Affinity, vou colocar aqui, certo? E agora eu vou mudar do Green, vou botar aqui como Blue, certo? E aí eu vou criar uma afinidade entre esses dois pode lembrando que eu tô trabalhando com o topology de hostname então se eu executar aqui agora deixa eu ver aqui o bictr apply menos f deployment executa lá configurou beleza cubit CTR get pode menos ó o aid vamos ver agora olha só que interessante eles vão ficar aqui próximos aqui ó tenho dois do Green no mesmo worker Node aqui ó do Blue a Fabrício mais putz os dois estão no mesmo então no mesmo worker Node né Eu tenho aqui um problema. Olha só que legal.

**[04:45]** Eu tenho aqui um problema dos dois worker nodes, ou melhor, dos dois pods estarem aqui no mesmo worker node. Beleza, não tem problema. Eu posso criar uma regra aqui também de anti-afinidade em conjunto para fazer com que eles não fiquem ali no mesmo worker node. Não estava previsto aqui não, mas vamos fazer. Eu não estava prevendo colocar aqui, porque esse cenário, como eu disse, às vezes não acontece. Mas vamos fazer aqui, para ficar legal. Vamos botar aqui nos dois, vamos combinar esses dois. Vamos botar aqui o pod anti-affinity. E aí eu vou colocar, na verdade, aqui o preferred, porque eu não quero que isso seja obrigatório. E aí eu vou colocar aqui, ó, Kubernetes hostname.

**[05:31]** Vou botar aqui o peso como... Eu posso botar aqui como peso 100, porque isso é muito importante. E aqui eu coloco a mesma estrutura. Deixa eu pegar aqui o o método e o label selector certo e aí a gente vai fazer aqui a mesmíssima coisa certo aqui ó beleza tá aqui ó vou botar aqui o match labels só que aqui no caso diferente do que eu fiz com o afim de eu tenho que botar o Anti-Affinity e aí vai ser aqui a label do meu próprio Pod. Então eu vou colocar aqui Green e aí eu coloco aqui dou um Apply, vou executar ele vai trocar aqui a configuração do Blue posso botar aqui no Green, ou melhor botei aqui no Blue e vai alterar, vou botar aqui no Blue também, certo? cadê aqui?

**[06:26]** tá aqui opa! faz certo dá certo, então vou colocar aqui beleza, e aí no caso eu vou pegar aqui o web glue, é legal esses exemplos que não estavam previstos mas vamos fazer não vou cortar nada aqui, vai ficar no vídeo eu quero que você veja isso aqui então agora, cubectl não estavam previstos mas vamos fazer vamos fazer eu não vou cortar nada aqui vai ficar no vídeo eu quero ver eu quero que você veja isso aqui então agora a cubicetl get cadê get pode tá aqui ó ele tá rodando vamos ver aqui o menos o wide pode ser que ele esteja mesmo assim ó ele ainda está porque porque como já tinham pode dizer ignorou mas vamos fazer do zero para ficar melhor né clube CTR delete menos f deployment beleza agora eu vou ver aqui ó clube CTR é a pai menos f deployment beleza ele tá aqui ó já criou vou me executar aqui cl kubectl get pod, menos o wide, e aí aqui vamos ver agora o que aconteceu ele está aqui em pending, porque ele está em pending deixa eu ver o que eu coloquei aqui, botei o pre-found, botei o pre-found required que eles estejam juntos deixa eu conferir aqui, que eu fiz posso ter feito uma besteirinha o required que ele esteja perto do green Aqui é que ele esteja isolado do blue, né?

**[07:50]** O preferred... Ah, o pod anti-affinity pre-fund Required Aqui o required pre-fund Ok Ué, por que que ele ficou aqui em pending? Vamos ver aqui de novo Cubicetr Lilith-f Deployment Beleza, ó Ok, ué, porque que ele ficou aqui Em impending, vamos ver aqui de novo Kubectl Nilit-f Deployment, beleza, ó Matei Kubectl Apply-f Deployment, vamos ver Kubectl get pod Aqui ele está impending, vamos ver aqui o que aconteceu Kubectl Describe Pod Beleza ele está em pente, vamos ver aqui o que aconteceu kubectl describe pod beleza deixa eu ver aqui, 6 nodes que não batem com a pod affinity rules ah, o que acontece eu não tenho ainda o pod do green eu não tenho nenhum eu não tenho pod nenhum então na verdade o que eu vou fazer nenhum de eu não tenho pode nenhum então na verdade que eu vou fazer aqui eu vou criar eu vou tirar a afinidade de um deles é pra ele e pro nó e depois ele agendando ou então é a que eu botei required então vou fazer o seguinte eu vou botar preferred, porque caso não tenha nenhum pod do green em lugar nenhum, ele vai agendar de qualquer forma, né? Esse é o problema tá vendo o problema do required e do preferred? Se eu colocar required, se não tiver o pod do green em lugar nenhum, ele não vai fazer ali o scheduling, então eu vou fazer o seguinte, eu vou botar o preferred em um deles, certo?

**[09:26]** E o outro eu posso colocar o required, eu posso colocar preferencial e required em um deles, aí a gente vai conseguir fazer uma combinação que eles consigam ser executados, então aqui, por exemplo, eu vou mudar, eu vou alterar esse cara aqui. Vou recortar aqui. Certo? E aí eu vou botar aqui o preferred. Certo? E aí eu coloco aqui o topology. Beleza? Aqui no caso eu coloco dessa forma. O peso eu vou botar como 1. Certo? E aí agora ele vai funcionar porque ele não vai ter beleza e vai colocar em qualquer lugar e aí agora depois ele vai ser agendado não o riquide vai ser agendada lá faz certo que dá certo então é importante ter cuidado em relação ao prefeito de riquide por conta disso como eu botei required nos dois se não tiver o outro pod já agendado no worker node ele não vai ser criado então é importante fazer isso um deles apenas tem que ser o required certo? então agora get pod menos o wide ele vai fazer aqui a troca pra mim vou ter aqui ó ó que bonito eu tenho cada um deles aqui acabou que ele ainda não tá com preferir ainda não colocou aqui no outro né mas enfim deixa eu pegar aqui qual é é o green green deixa eu botar aqui o peso, deixa eu botar aqui o anti-affinity

**[11:08]** beleza, deixa eu deletar aqui um deles e você vai ver que ele vai mudar, o ctr delete pod beleza, aqui aí se eu der um get menos all wide, agora ele foi para o 1, certo? E eu posso fazer isso também a nível de região, eu posso mudar aqui o topology key para ao invés de fazer por hostname, fazer por região, vai ter aqui o mesmo efeito, certo? Então ficou claro aí o uso do anti-affinity e do affinity.

---

← [Pod Anti Affinity - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a14-pod-anti-affinity-pratica.md) · [Taint e Tolerations - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a16-taint-e-tolerations-introducao.md) →
