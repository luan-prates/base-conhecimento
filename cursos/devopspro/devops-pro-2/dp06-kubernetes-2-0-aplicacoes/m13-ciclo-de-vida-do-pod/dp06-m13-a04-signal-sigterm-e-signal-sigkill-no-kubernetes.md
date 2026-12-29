---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ciclo de Vida do Pod"
aula: 4
titulo: "Signal SIGTERM e Signal SIGKILL - No Kubernetes"
duracao: "07:15"
status: transcrita
conteudo_id: 798
video_id: "ea194811-a816-4d98-aea3-7330ede5b5ad"
temas: []
---

# Signal SIGTERM e Signal SIGKILL - No Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ciclo de Vida do Pod](dp06-m13-ciclo-de-vida-do-pod.md)

← [Signal SIGTERM e Signal SIGKILL - Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a03-signal-sigterm-e-signal-sigkill-introducao.md) · [Post Start e Pré Stop](../m13-ciclo-de-vida-do-pod/dp06-m13-a05-post-start-e-pre-stop.md) →

## Conteúdo

Manifesto Kubernetes

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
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
        image: fabricioveronez/simulador-do-caos:v1
        env:
          - name: SIGTERM_SECONDS
            value: "20"
        ports:
        - containerPort: 3000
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
    targetPort: 3000
    nodePort: 30000
  type: NodePort
```

## Transcrição

**[00:00]** Você já sabe agora como é que funciona o SignTerm e o SignKill no seu sistema operacional. Mas como é que a gente faz para controlar isso a nível de Kubernetes, na execução dos meus pods? Porque nem todas as aplicações têm o mesmo comportamento. Algumas aplicações demoram mais que outras para serem encerradas. Tem mais processo, conexão com banco de dados, serviços externos ou algum workload que esteja executando ali naquele momento. Então é importante controlar isso. Primeiro passo é você entender a sua aplicação. Quanto tempo mais ou menos a sua aplicação leva para ser encerrada? É importante você entender isso e ter também a tratativa do sign-in term caso você precise. Então, cada linguagem de programação tem ali a forma de tratar isso, é só você procurar na documentação da sua linguagem e da plataforma que você está desenvolvendo, certo? do kubernetes eu tenho para isso uma especificação no pod que é o termination grace period seconds é difícil de falar mas o que que é esse cara eu termination grace period seconds é o intervalo de segundos que tem entre o signterm e o signkill por padrão 30 segundos, mas você pode especificar isso no manifesto.

**[01:26]** A gente vai ver como fazer isso aqui agora. Eu tenho aqui um Cluster Kubernetes criado. Estou utilizando aqui o K3D, mas funciona em qualquer Cluster Kubernetes. E aqui eu tenho um manifesto com o simulador do caos aqui sendo executado. E eu defini aqui o SignTerm Seconds de 30 segundos, ou seja, ele vai levar mais ou menos uns 30 segundos para encerrar a aplicação, certo? E agora vamos fazer o seguinte, vamos testar ele aqui sozinho sem definir o terminationGracePeriodSeconds. Eu vou executar aqui, kubectl, get pod e aqui eu tenho o meu pod em execução e eu vou fazer o seguinte, eu vou vir aqui, vou executar aqui um watch kubectl get pod vai ter aqui a execução do meu pod e agora eu vou abrir aqui um outro terminal certo, dessa forma aqui, cadê, deixei ele abrir aqui, tá aqui, deixa eu abrir aqui, beleza, e eu vou executar aqui um delete para esse pod, vou executar, kubectl delete pod, colocar aqui, e ele vai fazer aqui o processo de encerramento, e ele vai levar aqui em torno de 30 segundos para minha aplicação ser executada, que eu coloquei lá.

**[02:46]** E você vai ver aqui que ele está em processo de terminating. Ele está, além disso, claro, encerrando o pod e outros processos de encerramento do pod. Mas o sign-term, ele está ali envolvido também, né? Esse período até o encerramento. Então, ele vai ficar aqui terminando. Vamos ver aqui mais ou menos o tempo já está aqui a termination e aí ele terminou, agora vamos fazer o seguinte eu vou colocar aqui a definição do termination grace period seconds então vou colocar aqui deixa eu botar aqui vai, vou botar 10 segundos, vai, vou colocar aqui, deixa eu botar aqui, vai vou botar 10 segundos, vai colocar aqui 10 segundos então agora o período entre o sign term e o sign kill vai ser aqui de 10 segundos ou seja, a minha aplicação não vai ter sido encerrada antes de passar aqui esse período e ele vai disparar o sign kill, ou seja, ele vai forçar o encerramento da minha aplicação.

**[03:49]** Então eu vou vir aqui, vou executar aqui um apply, cadê? Deixa eu pegar ele aqui, o meu terminal, certo? Deixa eu executar aqui um apply, ctr apply,os f deployment Aqui ele está Configurando, é claro Ele vai estar aqui recriando Já até acabou de recriar E agora eu vou fazer o seguinte Vou vir aqui E vou executar aqui também Ctl delete pod Colocando aqui Ele vai fazer o processo de encerramento Terminating Você vai ver que o processo de encerramento terminate você vai ver que o processo vai ser muito mais rápido ele vai encerrar com uma velocidade muito maior porque eu diminuir o tempo já foi encerrado em seu hotel antes do anterior e aí você pode estar pensando assim por favor eu quero ver o log, eu quero ver lá o log dele sendo encerrado.

**[04:45]** Aqui, com o kubectl logs, ele acaba não mostrando o porquê, porque a aplicação é encerrada antes. Então, para você visualizar aquela flag que eu coloquei lá no código, você vai precisar de um centralizador de logs para visualizar essa informação. Um grafana lock, um elastic stack e por aí vai. Aqui, infelizmente, a gente só vai ter essa percepção mesmo aqui no tempo de encerramento. Mas você vê que foi muito mais rápido. E eu posso não só colocar aqui no meu pod, onde ele vai pegar o escopo do meu pod inteiro, todos os containers, mas eu posso também definir aqui, quando eu coloco o live nesse probe, eu posso por exemplo termination grace period seconds até com um tempo menor.

**[05:48]** Posso botar aqui 5 segundos e ele vai fazer aqui essa tratativa também naquele container, levando em consideração o escopo do liveness probe. Ou seja, se o meu container falhar ali no liveness probe, ele vai ter um termination grace period seconds menor. Para a gente ver isso aqui na prática configurada, eu vou fazer o seguinte eu vou executar aqui, kubectl apply-f deployment, ele vai alterar aqui e aí eu vou fazer o seguinte, kubectl get pod já está até aqui em execução e eu vou fazer o seguinte, kubectl get pod, aqui ó, já tá até aqui em execução, e eu vou fazer o seguinte, eu vou vir aqui, kubectl get pod, pegar aqui o nome do meu pod, menos o e emol, pra gente pegar aqui o formato dele, o retorno dele em formato de manifesto.

**[06:39]** E aí eu consigo ver aqui ó, a definição do termination grace period seconds pro pod, eu consigo ver aqui ó a definição do terminação deles pode a nível do pode e eu vejo aqui também ó o terminação no então você pode configurar tanto em um quanto no outro a dica que eu dou aqui de novo é cara entenda a sua aplicação entende quanto tempo ela precisa pra ser encerrada faz a tratativa correta de encerramento da sua aplicação e define aqui o melhor valorcerramento da sua aplicação e define aqui o melhor valor para que a sua aplicação não seja impactada quando estiver sendo encerrada e também o usuário está utilizando a sua aplicação também não seja

---

← [Signal SIGTERM e Signal SIGKILL - Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a03-signal-sigterm-e-signal-sigkill-introducao.md) · [Post Start e Pré Stop](../m13-ciclo-de-vida-do-pod/dp06-m13-a05-post-start-e-pre-stop.md) →
