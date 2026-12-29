---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 14
titulo: "Resource Limits - CPU"
duracao: "11:39"
status: transcrita
conteudo_id: 739
video_id: "a0a02e8c-cdc7-4095-9015-d20550f6c5a8"
temas: []
---

# Resource Limits - CPU

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Resources - Metrics Server](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a13-resources-metrics-server.md) · [Resource Limits - Memória](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a15-resource-limits-memoria.md) →

## Conteúdo

Manifesto:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: simulador-do-caos
spec:
  replicas: 1
  selector:
    matchLabels:
      app: simulador-do-caos
  template:
    metadata:
      labels:
        app: simulador-do-caos
    spec:
      containers:
      - name: simulador-do-caos
        image: kubedevio/simulador-do-caos:v1
        ports:
        - containerPort: 3000
---
apiVersion: v1
kind: Service
metadata:
  name: simulador-do-caos
spec:
  selector:
    app: simulador-do-caos
  type: LoadBalancer
  ports:
  - port: 80
    targetPort: 3000
    name: http
    protocol: TCP
    nodePort: 30000
```

## Transcrição

**[00:00]** Então vamos lá, vamos começar aqui a entender como gerenciar os recursos no nosso pod aqui dentro do cluster Kubernetes. Primeiro que eu quero mostrar para você é a limitação de recursos, ou seja, limitar CPU e memória dentro dos meus pods. A limitação de recursos, por mais que eu esteja falando aqui sobre pod, a limitação é definida por contender, ou seja o processo executando dentro do meu pode e pra fazer isso pra fazer essa limitação de recursos eu vou utilizar o seu se limite então para definir a limitação de cpu e memória no meu contêiner dentro do pódio eu utilizo o seu limite eu vou mostrar pra você aqui na prática, mas antes vamos fazer o seguinte. Eu tenho aqui rodando o cluster Kubernetes, certo?

**[00:48]** Aqui, opa, janela errada. Eu tenho aqui rodando o cluster Kubernetes dentro da DigitalOcean. Como eu disse, é importante aqui fazer o teste no ambiente de Cloud, no ambiente de Kubernetes com o kubectl, ter o kubernetes não utilizando o kind ou o k3d por conta da definição real de cpu que eu vou estar realmente trabalhando com uma máquina então eu aqui no caso estou utilizando a distocean porque é o serviço mais barato aí mais em conta para você criar como serviço cluster kubernetes pode Pode utilizar AWS, pode utilizar Azure, Google, Oracle, não tem problema nenhum. Vai funcionar da mesma forma. Aqui no caso, eu já tenho, aqui, o kubectl top nodes.

**[01:38]** O metric serve é instalado aqui no Cluster Kubernetes. Você pode fazer a instalação da mesma forma que eu mostrei no vídeo anterior, e eu tenho aqui o consumo de cada nó aqui do meu Cluster, certo? Como exemplo, eu já acabei soltando um spoiler aqui na tela anterior, eu tenho aqui o nosso simulador do caos, que é a aplicação que simula vários cenários caóticos em containers. Eu já mostrei aqui o simulador do caos antes, aqui nas nossas aulas de Kubernetes e também tem lá na aula de Docker. Inclusive, eu utilizei o simulador do caos também para limitação de CPU lá no curso de Docker. Certo? Então, eu fiz o deploy desse cara o manifesto que eu utilizei aqui vai tá aí embaixo na plataforma e se eu executar aqui kubectl get all eu tenho aqui ele rodando certo aqui uma réplica do simulador do caos rodando aqui e eu tenho aqui também o ip externo na que eu estou utilizando aqui cadê aqui na pra acessar a aplicação beleza então agora nesse momento eu não tenho nada definido aqui de limite de recurso computacional nem de cpu e nem de memória eu vou fazer o seguinte, eu vou aumentar o consumo de CPU aqui do meu pod, no caso aí do container dentro do meu pod.

**[03:13]** Mas antes deixa eu fazer o seguinte, eu vou executar aqui um kubectl get pod menos o wide, pra gente ver aonde que esse cara tá rodando. Tá rodando o OSD78. Então, eu vou fazer o seguinte, eu vou executar aqui um watch, listando aqui, CTL, top, pod, ou melhor, top nodes, pra gente ver o consumo de recursos dos nós. No caso aqui, ele tá rodando, Aonde mesmo que ele estava rodando? Acabou que eu esqueci. MCTL, GET POD, menos O, WIDE. Aqui, no OSD78, aqui nesse aqui do meio. Então, eu vou estressar a CPU do meu POD e ver o que vai acontecer.

**[04:01]** Vou botar aqui alto consumo e vamos ver o que que vai rolar aqui ó tá em 3% ali 59 é mini cores né mini CPUs vai aumentando aqui né ele vai começar a aumentar aqui vamos lá beleza agora ele começou aqui ó tá em mil depois tá em 53 em 53%, em algum momento ele vai estourar ali para 100%. Vamos esperar mais um pouquinho, ele vai bater aqui seus 100% de CPU, ou seja, já está consumindo todo o recurso computacional do meu nó do cluster. Se eu olhar aqui na DigitalOcean, eu vou ver aqui o perfil das máquinas aqui ó a máquina tem duas vcpus ou seja aqui eu estourei não mais porque ele já voltou mas bota aqui de novo eu estava estourando aqui o consumo de cpu do nó E o que vai acontecer aqui?

**[05:08]** Esse nó, quando ele bate 100%, quando ele está consumindo todo o recurso dele, ele vai entrar em Node Pressure Eviction. O que quer dizer esse termo em inglês muito louco que você está vendo eu tentando pronunciar? Quando o pod entra em Node Pressure Eviction, ele vai começar a eliminar alguns pods que estão sendo executados dentro dele para começar a liberar recurso computacional. Ou seja, a minha aplicação que está sendo executada ali no meu nó, ela vai ser eliminada e vai ser executada em outro nó. Caso eu tenha um nó com um perfil que consiga executar ali o meu pod. Se não tiver, cara, ele não vai ser executado em outro lugar, aí eu vou ter que escalar o meu cluster, enfim.

**[05:58]** Cara, eu começo a comprometer o meu ambiente por conta de um pod com um processo que está ali consumindo todo o recurso do meu ambiente. Então, para isso, eu vou definir o resource limit para poder fazer esse controle e evitar que isso aconteça. Então, eu vou vir aqui no meu manifesto e eu vou começar a definir o meu resource limit, ou seja, o meu limite de consumo de recurso, que no caso aqui eu vou começar a definir o meu resource limit ou seja o meu limite de consumo de recursos que no caso aqui eu vou começar com CPU então eu vou colocar aqui ó é resources certo vou definir aqui os recursos na e é importante eu colocar isso por container não é aqui não pode então a identificação tem que estar correta não é aqui isso é junto com container na no mesmo nível dos containers é dentro do de cada container e aqui eu coloco o limite tá E aí eu vou começar aqui com CPU para definir o limite de CPU eu posso fazer de duas formas eu posso definir por mili cpus por mil segundos de cpus na que eu vou consumir lembrando que quando eu coloco é mil mil segundos assim dessa forma eu tô pegando uma cpu inteiro pegando uma vez cpu inteiro pegando um núcleo ali da minha CPU igual eu fiz lá com o curso de dock eu peguei lá uma CPU, parte de uma CPU pra ser utilizada quando eu coloco aqui dessa forma em mini CPUs eu trabalho sempre aqui com 1000 sendo 1, se eu colocar

**[07:40]** aqui 1500 é uma CPU e meia e por aí vai, certo? Então eu posso colocar aqui em tempos de mil cpus se eu botar aqui por exemplo 100 eu estou utilizando 100 milissegundos de mil milissegundos da CPU então pegando 10% e por aí vai certo então eu posso definir dessa forma ou posso botar em mini cores seria por exemplo aqui a mesma coisa que eu colocasse aqui ó 0.1 para representar 10 por cento de uma CPU eu posso colocar aqui um sendo a CPU inteira eu posso colocar dois ou 1.5 então eu posso representar dessas duas formas aqui no caso eu vou botar aqui como 500 vou botar aqui 500 mcpus ou seja vou pegar metade de uma cpu de um core de uma vcpu e aí agora que eu vou fazer eu vou aplicar esse cara eu vou entrar aqui no meu diretório aula e aplicar aqui, ó, kubectl apply-f deployment, certo? E aí, dessa forma, eu tô limitando o recurso computacional ali do meu container. Pubctl Describe Describe pod Claro Vou botar aqui o pod Executo aqui Ele vai mostrar Limite de CPU Aqui o request vamos ignorar por enquanto Mas eu já limitei aqui a minha CPU

**[09:21]** Se eu vir aqui agora Está aqui sendo processado O worker node Mas antes eu vou fazer o seguinte limitei aqui a minha cpu se eu vir aqui agora tá aqui sendo processados o worker node mas antes eu vou fazer o seguinte eu vou ver aqui ó vamos ver aqui primeiro no watch vou botar aqui o kubectl top pod pra gente ver o consumo aqui primeiro é do pod aqui está utilizando dois mini cpus né e se eu executar aqui agora no simulador do caos aqui eu vou dar um refresh se eu executar aqui agora ele vai estressar a CPU só que o que que vai acontecer agora ele não vai comprometer o nó inteiro porque eu limitei ele só pode utilizar agora metade de uma CPU então aqui ó o máximo que ele vai bater vai ser ali os 500 mil CPUs né que foi o que eu especifiquei ou seja cinquenta por cento de uma CPU ele vai tá aqui tá em 41 né deixa ele aumentar lá tá lá em 500 502 e tal que que acontece aqui quando eu imito a minha cpu quando eu faço a limitação de cpu eu faço um estrangulamento no meu processo e só vai chegar a aquela quantidade de recurso computacional de cpu que eu definir então ele vai bater aqui no máximo de 500 não vai passar disso e não vai comprometer aqui o meu nome pegar aqui o meu nó está em 27% de consumo.

**[10:46]** Está utilizando ali o pod o máximo que ele consegue. O pod está consumindo o máximo de recursos. Vou voltar aqui para o stress. Ele está consumindo o máximo dele, mas não compromete o nó. Porque ele só está utilizando metade de uma cpu do meu nó então tá a gente viu aqui que bate ali mais ou menos 27 por cento né tá batendo ali os seus 27 por cento de consumo de cpu do nó ou seja aqui no pod ele vai estar no máximo mas aqui vai bater 27, 29%. Então, dessa forma, eu consigo preservar o consumo de CPU do meu nó, limitando o recurso do meu pod.

**[11:33]** Certo? Agora, vamos ver o que acontece em relação à memória. Memória é um pouquinho diferente.

---

← [Resources - Metrics Server](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a13-resources-metrics-server.md) · [Resource Limits - Memória](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a15-resource-limits-memoria.md) →
