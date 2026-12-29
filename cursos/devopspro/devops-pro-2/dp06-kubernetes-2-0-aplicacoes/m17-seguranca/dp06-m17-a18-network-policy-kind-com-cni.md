---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 18
titulo: "Network Policy - Kind com CNI"
duracao: "05:52"
status: transcrita
conteudo_id: 869
video_id: "1eafbe48-e00c-4465-a8f7-4219fd9b560b"
temas: []
---

# Network Policy - Kind com CNI

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Network Policy - Introdução](../m17-seguranca/dp06-m17-a17-network-policy-introducao.md) · [Network Policy - Policy Simples](../m17-seguranca/dp06-m17-a19-network-policy-policy-simples.md) →

## Conteúdo

Arquivo de Configuração

```yaml
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
name: meucluster
networking:
  disableDefaultCNI: true
  podSubnet: 192.168.0.0/16
nodes:
- role: control-plane
  extraPortMappings:
  - containerPort: 30000
    hostPort: 30000
    listenAddress: "0.0.0.0"
    protocol: TCP
- role: control-plane
- role: control-plane
- role: worker
- role: worker
- role: worker
```

 

Comando para instalação do Calico

bash
 kubectl create -f https://raw.githubusercontent.com/projectcalico/calico/v3.27.3/manifests/tigera-operator.yaml

```text
kubectl create -f https://raw.githubusercontent.com/projectcalico/calico/v3.27.3/manifests/custom-resources.yaml
```

 Manifesto Inicial

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: web-color
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: web-color
spec:
  replicas: 4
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
---
apiVersion: v1
kind: Service
metadata:
  name: web
  namespace: web-color
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 80
  type: ClusterIP
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: nginx
spec:
  selector:
    app: nginx
  ports:
  - port: 80
    targetPort: 80
  type: ClusterIP
```

## Transcrição

**[00:00]** Para a gente rodar na prática o Network Policy, ver como é que ele funciona, é importante alguns detalhes aqui. Nem todos os softwares que implementam CNI, o Container Network Interface, eles funcionam com o Network Policy. Por exemplo, o Flannel, que é do K3D, ele não aplica, não trabalha com o Network Policy. Tem diversos softwares que não vão funcionar. Então é importante você verificar se o software que você está utilizando de CNI, ele implementa network policy. O WaveNet, Calico, esses caras implementam e você pode utilizar tranquilamente. Mas é importante você sempre ver. Para a gente trabalhar aqui na prática com o Network Policy, a gente vai montar aqui um ambiente utilizando o Kind e o Calico, mas você pode utilizar qualquer cluster Kubernetes que tenha um CNI que implemente o Network Policy.

**[00:59]** O K3D não vai implementar, então não adianta utilizar ele aqui, mas dá para utilizar o Kind numa boa. Mas para utilizar o Kind, tem aqui alguns pulos do gato que eu vou mostrar aqui para você. Tem algumas configurações que tem que ser feita, tá? Então, eu vou fazer o seguinte. Eu vou abrir aqui o meu VS Code, certo? E aqui eu não tenho nenhum cluster Kubernetes ainda, porque eu vou criar do zero com o kind. Mas para fazer a configuração correta, eu preciso criar o arquivo de configuração do kind, porque por padrão ele utiliza um CNI que não implementa o network policy. Então a gente vai ter que criar o cluster Kubernetes com o kind, sem utilizar o CNI padrão e instalar o Calico.

**[01:47]** Então, eu vou fazer o seguinte, eu vou criar aqui o Kind config para fazer essa configuração, certo? Eu já tenho aqui um IAMO pronto, que vai estar aí embaixo na plataforma. E basicamente eu estou criando aqui um Cl cluster Kubernetes com o mapeamento de porta com três control planes e três certo? E aqui eu tô fazendo a configuração que justamente vai desabilitar o CNI e eu vou botar aqui uma subnet pra os meus então é essa configuração aqui que você precisa fazer então eu vou ver aqui vou criar agora o cluster com o kind create cluster certo passando aqui o config que vai ser o meu arquivo kind config.yml e ele vai fazer a criação pra mim quando terminar a gente vai seguir aqui bom aqui terminou então sobre aqui agora cubectl get nodes eu tenho aqui todos os nós do meu cluster criados mas aqui estão como not ready eles não estão prontos para serem utilizados porque está faltando o CNI então agora a gente vai executar aqui o comando os dois comandos para fazer a instalação do cálico.

**[03:06]** Os comandos vão estar aí embaixo também, então não precisa se preocupar. Eu só vou copiar aqui e colar. Certo? A gente vai fazer aqui toda a instalação. E aí agora eu vou executar aqui o watch kubectl get nodes. para a gente ver aqui eles vão ficar aqui assim que terminar todo o processo de instalação do CNI com o Carico ele processar e fazer todas as configurações iniciais ele vai entrar aqui como ready eles vão ficar aqui com status ready e a gente vai conseguir já trabalhar vamos lá deixei terminar aqui aqui olha já começou a ficar com o ready em alguns aqui dos nós daqui a pouco vai estar aqui com todos e aí a gente vai conseguir trabalhar beleza já está aumentando e aí tá tudo certo agora eu vou fazer o seguinte eu vou também mostrar pra você o nosso manifesto aqui que a gente vai utilizar que a gente vai fazer aqui de exemplo já vou criar aqui o meu depoimento ponto e amo certo vou colocar aqui vai estar aí na plataforma também e o que eu vou fazer aqui eu vou criar é um namespace chamado aqui o web colo vou criar aqui o nem o uma aplicação chamada web colo nesse namespace chamado aqui WebColor, vou criar aqui uma aplicação chamada WebColor nesse namespace aqui WebColor e vou criar também o service WebColor, para expor aqui essa aplicação tudo isso vai estar no namespace WebColor e eu vou criar aqui também um deploy do Nginx no namespace default, a gente vai trabalhar com esses caras aqui inicialmente

**[04:48]** certo então eu já vou fazer aqui o deploy deles se eu executar aqui kubectl get nodes eu já vou estar aqui com todos prontos vou executar aqui kubectl kub ctr apply menos f deployment beleza vou criar aqui clube ctr get all já vai estar aqui rodando o nginx eu não preciso me preocupar aqui com o node port nada disso que a gente não vai utilizar a gente não vai acessar externamente eu executo aqui o clube ctr get ns de namespace, botei aqui o get duas vezes, faz certo que dá certo, beleza, a gente vai ter aqui o namespace default, tem aqui o do calico, que ele criou, e também tem o webcolor, então agora, com o ambiente montado, a gente pode já começar a trabalhar com o network policy, começar a trabalhar com o Network Policy. Lembrando, você pode utilizar qualquer cluster Kubernetes que tenha um CNI que implemente o Network Policy, mas aqui você pode utilizar esse ambiente como base.

---

← [Network Policy - Introdução](../m17-seguranca/dp06-m17-a17-network-policy-introducao.md) · [Network Policy - Policy Simples](../m17-seguranca/dp06-m17-a19-network-policy-policy-simples.md) →
