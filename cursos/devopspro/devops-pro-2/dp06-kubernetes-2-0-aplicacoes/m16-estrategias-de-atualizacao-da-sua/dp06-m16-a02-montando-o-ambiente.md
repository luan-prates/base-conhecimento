---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Estratégias de Atualização da sua Aplicação"
aula: 2
titulo: "Montando o Ambiente"
duracao: "04:38"
status: transcrita
conteudo_id: 842
video_id: "673b90d1-8836-4421-adf4-5ce4f960bde0"
temas: []
---

# Montando o Ambiente

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Estratégias de Atualização da sua Aplicação](dp06-m16-estrategias-de-atualizacao-da-sua.md)

← [Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a01-introducao.md) · [Recreate - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a03-recreate-introducao.md) →

## Conteúdo

Manifesto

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
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 80
    nodePort: 30000
  type: NodePort
```

## Transcrição

**[00:00]** Bom, então agora vamos fazer o seguinte, vamos montar o nosso ambiente aqui para aprender como trabalhar com o deploy no Kubernetes, com as estratégias de deploy no Kubernetes. Você pode montar qualquer tipo de ambiente, você pode rodar na cloud, você pode rodar local, você pode rodar on-premise, não tem problema nenhum. Mas aqui eu vou montar com você um ambiente utilizando o K3D e os arquivos de manifesto que vão estar aí embaixo na plataforma, certo? Então vamos lá. Eu vou criar aqui, deixa eu compartilhar aqui minha tela. Eu vou criar aqui o Cluster Kubernetes com K3D Cluster Create, certo? Não vou colocar aqui nenhum nome. Eu vou utilizar aqui com três servers ou seja três control planes e três agents que vão ser três worker nodes você pode colocar a quantidade que você quiser eu gosto de trabalhar dessa forma já falei algumas vezes aqui no curso então vou fazer dessa forma e aqui como eu tô trabalhando no ambiente local eu vou fazer o port bind aqui da porta 30.000 da minha máquina com a porta 30.000 aqui da do container que vai ser o load balancer certo a gente já criou aqui algumas vezes o cluster kubernetes dessa forma com o K3D novamente você pode utilizar o K3D pode utilizar a Kind pode utilizar minikube pode utilizar ambiente de cloud não tem problema nenhum vou executar aqui e deu ruim aqui porque eu botei server né só na verdade são servers certo faz certo que dá certo deixa eu colocar aqui corretamente ok vamos lá agora sim ele vai criar deixa ele terminar aqui

**[01:48]** de criar o cluster kubernetes bom show de bola terminei aqui de criar o cluster kubernetes se eu executar agora kubectl get nodes tem aqui o meu cluster kubernetes completo vou abrir aqui agora o vscode e vou fazer aqui o uso do meu manifesto da aplicação que a gente vai rodar então vou colocar aqui deployment.yml certo vou colocar aqui o manifesto nada mais é do que a nossa aplicação webcolor que é uma excelente forma aqui de mostrar para vocês porque vai ter ali a mudança de cor, o fundo vai ser o azul e o verde. Eu vou criar aqui um service do tipo NodePort utilizando a porta 30000, já que eu estou usando aqui o K3D.

**[02:40]** Mas, se você estiver utilizando um ambiente de cloud, tem todo aquele esquema. Vai trocar aqui o type pra load balancer e vai conseguir ali ter o acesso, certo? Então eu vou pegar aqui todo esse manifesto aí vai estar aí embaixo na plataforma eu agora vou pegar aqui e vou executar kubectl apply-f deployment, ele vai criar aqui vamos ver aqui kubectL get pods aqui já começou a criar eu vou fazer aqui o seguinte eu já vou na colocar aqui uma quantidade de réplicas nesse deployment vou botar aqui réplicas igual a 10 vou botar aqui 10 pods e eu vou tirar aqui o resource por conta da quantidade de pods que eu vou colocar na hora de escalar pode ter aqui problema de entrar em pending e tal como objetivo agora não é esse eu vou tirar esse cara vai ficar aqui o warning mas não tem problema e eu vou executar aqui de novo o manifesto já vai estar certinho embaixo para você vou executar aqui de novo o manifest já vai estar certinho embaixo pra você vou executar aqui kubectl get pods tá aqui ó criando os meus 10 pods já está terminando aqui na que eu estava executando antes com o resource deixa ele terminar aqui tá lá já está já tá terminando, beleza, beleza, então a gente vai ter aqui os 10 pods, deixa eu pegar aqui agora, abrir aqui no navegador, localhost, 30 mil, vamos ver, tá aqui ó, a minha página de teste já funcionando com fundo azul, e se eu atualizar direto lá ele vai alternar

**[04:27]** aqui com todos os podes é esse ambiente que a gente vai começar sempre quando for ver as estratégias de depósito então todas as estratégias que a gente for ver vamos começar com esse manifesto aqui

---

← [Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a01-introducao.md) · [Recreate - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a03-recreate-introducao.md) →
