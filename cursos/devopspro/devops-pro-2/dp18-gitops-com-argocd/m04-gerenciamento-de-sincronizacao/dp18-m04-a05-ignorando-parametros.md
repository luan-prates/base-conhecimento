---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento de Sincronização"
aula: 5
titulo: "Ignorando Parâmetros"
duracao: "21:12"
status: transcrita
conteudo_id: 1102
video_id: "39cdf133-c0c2-4eda-a230-a7349e4d3766"
temas: []
---

# Ignorando Parâmetros

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento de Sincronização](dp18-m04-gerenciamento-de-sincronizacao.md)

← [Self-Healing](../m04-gerenciamento-de-sincronizacao/dp18-m04-a04-self-healing.md) · [Opções de Sincronização](../m04-gerenciamento-de-sincronizacao/dp18-m04-a06-opcoes-de-sincronizacao.md) →

## Conteúdo

Deployment.yaml

 

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 1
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
        image: fabricioveronez/simulador-do-caos
        ports:
        - containerPort: 3000
        resources:
          requests:
            cpu: 500m
            memory: 512Mi
          limits:
            cpu: 500m
            memory: 512Mi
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
  type: LoadBalancer
---
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: web
spec:
  maxReplicas: 10
  minReplicas: 1
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: web
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 50
```

 

Application

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: caos
  namespace: argocd
spec:
  project: default
  source:
    repoURL: https://github.com/veronez-dev/web-page-deploy.git
    path: k8s/caos
    targetRevision: HEAD
  destination:
    namespace: caos
    server: https://kubernetes.default.svc
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
```

## Transcrição

**[00:00]** Agora quero mostrar para você aqui um outro recurso muito importante no Argo CD, principalmente quando a gente vai trabalhar com a criação e a manutenção de objetos, onde alguns parâmetros vão ser alterados fora do nosso repositório, como por exemplo o HPA, o Horizontal Pod Outscaling. Quando eu trabalho com o HPA, a quantidade de réplicas vão ser alteradas dinamicamente, dependendo do consumo de recurso ou dos parâmetros que eu coloquei no HPA. Mas a quantidade de réplicas não vão ser fixas, vão ser dinâmicas. E se eu deixar simplesmente, como a gente está trabalhando aqui com o Argo CD, assim que tiver a alteração de réplicas, aumentar ou diminuir, o Argo CD vai ver essa alteração e vai voltar ao estado original.

**[00:56]** Então é importante entender como fazer o ajuste na nossa application para que isso não aconteça. Então aqui eu vou mostrar para você esse recurso, então eu vou compartilhar aqui a tela para você com você e vou fazer o seguinte eu vou adicionar aqui no nosso repositório aqui da da nossa aplicação aqui o webcolor, mais um deploy, deixa eu dar um zoom aqui para ficar melhor e eu vou adicionar aqui o caos, certo? E vou fazer aqui o deploy da nossa aplicação simuladora de caos, simulador do caos, se você já assistiu o curso de kubernetes e de docker, o simulador de caos é uma aplicação que eu desenvolvi, que faz est estresse de CPU, de memória, para ajudar a simular esses autoconsumos e alguns erros de aplicações.

**[01:52]** Se você não conhece, você vai conhecer aqui agora. Então, eu vou criar aqui um arquivo YAML. Todos esses arquivos que eu vou mostrar aqui em iniciais vão estar aí embaixo na plataforma para você pegar e aplicar também. E aí eu vou fazer aqui o seguinte, eu vou criar aqui o diretório caos, vou criar aqui o deployment, certo? Onde eu vou ter aqui a minha aplicação com o resource e o limit definido. Vou ter aqui um service para poder acessar e aqui eu vou ter o horizontal pod auto scaler onde eu vou ter aqui um mínimo de uma réplica, um máximo de 10 réplicas e aqui sempre que entrar ali na utilização de cinquenta por cento de CPU ele vai fazer para mim o skin vai aumentar e o número de réplicas certo então agora a quantidade de réplicas do meu depoimento vão ser dinâmicas eu vou alterar e baseado no consumo de CPU então vou criar aqui esse diretório e também agora eu vou colocar aqui, além do meu manifesto aqui e fazer um commit, vou botar aqui, inclusão do caos.

**[03:16]** Além de colocar esse cara aqui, eu vou fazer o seguinte, eu vou criar aqui uma outra application, vou botar aqui appcaos.eaml certo e vou utilizar esse essa application aqui deixa eu só conferir o repositório que eu vou usar o mesmo repositório esse cara também vai estar disponível aí para você. Essa application aqui. No caso, eu vou botar aqui o path correto. Beleza. Namespace caos. Tudo certo. E eu vou aplicar esse carinha. Então, vamos lá. Kubectl. Apply. Deixa eu ver se ele está aqui no namespace argocd.

**[04:03]** Beleza. Apply. Menos F. App. Caos. Apply, deixa eu ver se ele tá aqui no namespace argocd, beleza, Apply, "-f app-cause", vamos lá, beleza, aqui ó, ele criou, e aí vamos ver agora aqui na application, ele tá aqui criando, deixa eu ver aqui o que que houve, ah, não tem aqui o namespace caos. Inclusive, a gente vai ver como resolver esse problema daqui a pouquinho. Kubectl. Create namespace caos. Ok. Vamos lá. Vamos ver aqui agora. Deixa eu ver aqui. Beleza, agora sim. Está sincronizando E ok Agora você vê que mudou Mudou um pouquinho Os nossos objetos aqui Da Application Calls Eu tenho aqui A Application, tenho aqui o Service O Deploy e eu tenho aqui o HPA Certo? E junto aqui eu tenho O meu Pod em execução Se eu pegar aqui O Service certo? E junto aqui eu tenho meu pod em execução. Se eu pegar aqui o service que eu posso pegar aqui, o IP externo, vamos pegar aqui na visão do service, eu posso pegar esse cara e acessar ele aqui. Vamos lá, deixa ele abrir. Beleza olha se você não conhece a aplicação simulador do caos ela é isso aqui é uma aplicação de eu simulo aqui ó para quebrar aplicação botar aplicação indisponível por 60 segundos encerrar aqui a aplicação com sucesso e tudo mais mas o que importa aqui para gente agora é esse carinha aqui ó alto consumo de CPU e alto consumo

**[05:45]** de memória então a gente vai acompanhar aqui vou botar aqui ó clube CTR top pode menos n caos opa caos a gente vê aqui a aplicação rodando aqui com o com as métricas opa aqui ainda não tá beleza agora sim e eu vou vir aqui ó vou botar aqui um watch a cubi ctr top podes para caos aqui né e aí a gente vai ver esse carinha aqui rodando. Agora eu vou fazer o seguinte, eu vou dar uma estressada aqui nessa aplicação, vou botar aqui ó, auto consumo de CPU, vou executar aqui de novo, e aí o que que vai acontecer? Em teoria, o que que eu deveria fazer a minha aplicação aqui ela vai ter um pico de CPU em algum momento aqui eu vou ter um estresse de CPU e eu vou precisar escalar essa aplicação na ou seja vou ter que criar outras réplicas aqui do meu pode o inicial é dois na que está definido aqui no hpa mas aqui vai rolar um estresse de cpu e esse cara vai escalar ela já tava com aumento aqui ó é um 190 na verdade eu deveria colocar aqui né clube ctr get é hpa certo para a gente ver aqui acontecendo com o horizontal pod de auto scale.

**[07:29]** Vou botar aqui "-n", caos, certo? Olha lá, ele está aqui com 38%, 38% aqui de target. Daqui a pouco ele aumenta, não sei se ele de repente já está diminuindo de novo, mas não tem problema, a sei se ele de repente já está diminuindo de novo, mas não tem problema. A gente vê aqui de novo e eu vou aumentar aqui a CPU de novo. Vamos lá, ele está aqui com 38. O que deveria acontecer aqui? O número de réplicas tem que aumentar, tem que ir para 2, para 3, para 4 e por aí vai. Só que o Argo CD não vai deixar isso acontecer. Deixa ele aumentar aqui para a gente ver na prática. Tem um delay sempre aqui quando a gente trabalha.

**[08:16]** Já bateu aqui 100% de CPU. Só que ele não escala, brother. Ele continua aqui com um pod apenas. Ele não vai aumentar lá. Ele vai aumentar e depois o próprio Argo CD vai fazer a alteração aqui. Vai fazer o rollback para voltar aqui com só uma réplica. Porque ele não vai deixar estar declarado lá no repositório só uma réplica, e aí ele vai forçar para que isso aconteça, ele vai manter o estado do repositório igual ao estado corrente no meu ambiente então aqui, você vê que eu vou aumentar, olha lá, ele vai ficar out of sync ele vai sincronizando até ter aqui uma réplica de novo. Ficou até mais claro aqui se você voltar caso não tenha visto, ele entra aqui, de novo, ele entra como out of sync, porque eu estou aumentando o número de réplicas, e depois ele vai forçar aqui para que ele volte ao estado que estava antes, ou melhor, o estado que está lá no repositório.

**[09:30]** Então, quando eu trabalho com esse tipo de recurso que é dinâmico, que não vai ser estático ali exatamente o que está no repositório Git eu preciso utilizar aqui um recurso onde eu ignoro certos parâmetros dos meus resources do meu depoimento do meu certo seu qualquer outro objeto que eu esteja criando e gerenciando lá no meu repositório para que o argo ele ignore parâmetros, caso eles sejam alterados dinamicamente, e mesmo assim você consiga gerenciar utilizando o argocidin. Então eu preciso adicionar aqui o ignore difference para que ele faça essa gestão, para que ele ignore esses parâmetros.

**[10:26]** E aí, para isso, eu vou botar aqui, ignore differences. Opa, faz certo que dá certo, né? Aqui, differences. E aí, eu vou adicionar aqui, exatamente o grupo dos meus objetos, o tipo do meu objeto também e quais são os parâmetros que eu vou ignorar. Então, por exemplo, na prática fica melhor de visualizar. Eu vou colocar aqui o grupo. O grupo, eu vou botar aqui apps, que é o meu API version, o meu API groups. É basicamente aqui o meu apps, o meu API virtual meu API groups basicamente aqui né o meu apps aqui certo o meu grupo de API vou botar aqui o kind que é o tipo no caso aqui vai ser o meu objeto...

**[11:28]** Opa! Ah, está lá no meu repositório. Vai ser aqui, web. Certo? O nome aqui vai ser o web. Cadê? Beleza. Então, vou botar aqui, name vai ser o web. E eu vou definir aqui o JSON pointers, botar aqui ó, opa, JSON pointers, opa, tá aqui ó, JSON pointers, certo? E aqui eu vou definir quais são os campos que eu vou fazer com que ele ignore. No caso aqui do deployment, eu quero que ele ignore o número de réplicas.

**[12:13]** Então eu vou pegar aqui, ó, spec e réplicas e vou botar aqui para ele ignorar. Então eu boto aqui, ó, barra spec, barra réplicas e aí ele vai ignorar pra mim esse campo certo então aqui no deployment eu faço isso acabou não como eu estou trabalhando com hpa eu tenho que colocar aqui também os parâmetros do hpa então eu vou definir aqui o grupo alto scaling certo vou definir aqui o grupo auto scaling, certo? Vou definir aqui o horizontal pod auto scaler.

**[13:03]** O nome Vai ser aqui Deixa eu pegar o nome lá Do meu HPA Que vai ser Web Então tá tudo certo, já tá aqui E aqui no caso O JSON Pointers Eu vou botar o status Barra Corrente Réplicas E aqui também Barra corrente réplicas. Certo? E aqui também. Barra status. Barra desired réplicas. Certo? E aí dessa forma. Ele vai ignorar esses campos. Eu vou conseguir gerenciar. esses campos, eu vou conseguir gerenciar, ele vai conseguir manter o estado desejado em relação ao meu repositório Git, mas esses campos que são alterados dinamicamente, ele vai ignorar.

**[13:56]** E aí, qualquer objeto que você esteja trabalhando no Kubernetes que precisa disso, você vai fazer isso aqui, você vai pegar o grupo de API, você vai pegar o tipo de objeto, o nome do objeto e o campo aqui, onde você vai declarar com o JSON pointers aqui para você definir e aí você vai garantir mais segurança na hora de você trabalhar aqui com o Argo CD. Na verdade, você vai garantir que você vai estar trabalhando da maneira correta então agora eu posso ver aqui no ctr apply menos f ep caos executa aqui e aí opa Fiz alguma coisa aqui O que eu fiz aqui? Ignore Ah, é Diferences Ah Faz certo, dá certo, né?

**[14:52]** Tá aqui, botei o S aqui, é Ignore Diferences Faz certo, dá certo, né? Beleza, vamos lá, configurou Então, já tá certo Agora, vamos lá Vamos sincronizar aqui, beleza? Sincronizou, então já está certo. Agora, vamos lá, vamos sincronizar aqui, beleza? Sincronizou, né? Vamos ver aqui o HPA de novo, certo? Aqui, ele está com duas réplicas, beleza? Eu vou até fazer o seguinte, eu vou vir aqui, vou executar aqui um cubictl delete deixa eu botar aqui um delete no app caos tá aqui ó um delete pra ele deletar aqui geral certo e aí agora eu vou executar de novo ah deixa eu executar aqui também limpando cubectl get ns aqui, ó, o caos.

**[15:49]** Vou deletar esse cara aqui também. kubectl delete ns que é o namespace. Beleza. Vou deletar aqui o namespace todinho. Demora aqui um pouquinho, mas vai de boa. Deixa eu ver aqui. Olha lá, já foi. Deixa ele terminar aqui. Deixa eu ver aqui. O caos, ele está terminando aqui ainda, né? Deixa ele terminar. Está aqui deletando. Eu vou cortar aqui para quando ele terminar, para ficar melhor, aqui ó, ele terminou de excluir aqui, se eu vir aqui agora, getns, não tem nada, e aí eu vou criar de novo aqui o meu namespace, caos, depois a gente vai ver como não precisar disso e aí eu vou executar aqui, kubectl apply-f app caos, beleza e aí agora se eu pegar aqui ó ele criou novamente e eu vou pegar aqui o meu service, né? Mudou aqui o meu service, certo?

**[17:06]** Deixa ele completar aqui. Opa! Fiz besteira? O que houve aqui? Ah, eu fui no webcaller. Putz, é aqui, né? Faz certo, dá certo. Tá aqui, né? Faz certo, dá certo. Vou pegar aqui. Vamos lá. Voltando aqui, ó ó tá aqui o HPA na beleza o simulador do caos eu vou executar aquele mesmo comando certo a cubiceteria HPA caos a lá ele daqui a pouco ele vai pegar aqui o consumo de CPU. Vamos esperar. Eu vou deixar aqui. Vou cortar quando ele volta. Pronto. Aqui, ó. Ele já pegou a CPU, o consumo de CPU e por enquanto está de boa.

**[17:53]** 0%. O ponto aqui é 50%. Vamos agora estressar esse cara. Vamos vir aqui, ó. Vamos estressar aqui. Acho que eu já estressei que ele não tá nem agora já deu uma travada aqui beleza vamos esperar agora ele aumentar que o consumo de CPU deixa eu ver aqui ó botar de novo alto consumo e aí agora o hpa ele vai escalar o número de réplicas, mas o Argo CD vai deixar. Ele vai liberar por quê? Porque eu botei para ele ignorar os campos que estão relacionados ao HPA, à escalabilidade. Está demorando aqui a exibir, mas às vezes demora mesmo para pegar o consumo de CPU Beleza, deixa eu ver aqui Está certo, já foi 48 Deixa eu aumentar aqui de novo E aí a gente vai ver aqui o número de réplicas aumentando Inclusive aqui também A gente vai ver aqui ele fazendo a criação de novos pode cadê ó ele tá aqui ainda 48 por cento deixa eu atualizar aqui e aumentar o consumo de CPU de novo botar ali para estressar minha máquina ele a minha máquina não, o meu pode. Mas ele está aqui, 48.

**[19:26]** Vai aumentar. Vai, meu filho. Vamos lá. Aumenta aí. Deixa eu ver aqui. Vamos lá. Deixa eu atualizar aqui, ver se vai. Ainda está processando aqui. Está bem lento. Já começou aqui a dar o est de CPU vamos lá ainda tá aqui em 48 vamos ver aqui ó já bateu 100 então tá bem estressado aqui a CPU e aí agora ele vai aumentar aqui o número de réplicas a gente vai ver ele escalando horizontalmente, mas agora ele vai funcionar. Já está com dois. Vamos ver aqui no largo. Ele está com dois, certo?

**[20:12]** Só que ele não fica out of sync. Ele está sincronizado, está de boa. Por quê? Porque eu botei para ignorar os campos. Isso aqui é a chave para você trabalhar com os campos sendo alterados dinamicamente. Cada campo que for sofrer alteração de cada tipo de objeto que você está gerenciando com o Argo CD, você precisa colocar isso na sua application. Isso vai fazer toda a diferença quando você estiver trabalhando com ambientes complexos onde você está trabalhando com Operators, com HPA e outros recursos que fazem essa alteração dinâmica que provavelmente daria problema aqui com o Argo CD. Então toda vez que acontecer isso você pode adicionar aqui o Ignore Difference.

**[21:01]** E aí você vê que aqui ó, ele está aumentando aqui a quantidade de réplicas. Aqui, ó, foi pra dois. Daqui a pouco ele vai pra mais e depois ele vai diminuir aqui de novo e aí tá tudo certo.

---

← [Self-Healing](../m04-gerenciamento-de-sincronizacao/dp18-m04-a04-self-healing.md) · [Opções de Sincronização](../m04-gerenciamento-de-sincronizacao/dp18-m04-a06-opcoes-de-sincronizacao.md) →
