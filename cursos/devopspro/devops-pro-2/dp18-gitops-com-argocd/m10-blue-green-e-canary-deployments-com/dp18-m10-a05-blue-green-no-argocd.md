---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Blue-Green e Canary Deployments com Argo Rollouts"
aula: 5
titulo: "Blue-Green no ArgoCD"
duracao: "06:35"
status: transcrita
conteudo_id: 1150
video_id: "617c2d9b-b005-43b2-bfe0-925ad41bcf22"
temas: []
---

# Blue-Green no ArgoCD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Blue-Green e Canary Deployments com Argo Rollouts](dp18-m10-blue-green-e-canary-deployments-com.md)

← [Rollouts Dashboard](../m10-blue-green-e-canary-deployments-com/dp18-m10-a04-rollouts-dashboard.md) · [Canary Deployment](../m10-blue-green-e-canary-deployments-com/dp18-m10-a06-canary-deployment.md) →

## Conteúdo

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: webcolor-blue-green
  namespace: argocd
spec:
  project: default
  source:
    repoURL: https://github.com/fabricioveronez/web-color-deploy.git
    targetRevision: HEAD
    path: teste
  destination:
    server: https://kubernetes.default.svc
    namespace: webcolor
  syncPolicy:
    syncOptions:
    - CreateNamespace=true
    automated:
      selfHeal: true
      prune: true
```

## Transcrição

**[00:00]** Antes da gente ir para o canal de deployment, vamos fazer o seguinte. Aqui, a gente fez todo o processo aqui na minha máquina, rodando aqui direto com o Apply. Agora vamos fazer o seguinte. Eu vou vir aqui e vou criar a application aqui para o meu Blue Green. Vou botar aqui app.bluegreen.yml E eu vou utilizar aqui o mesmo repositório que a gente está utilizando. Certo? Deixa eu acessar ele aqui. Deixa eu abrir ele aqui. Certo? Deixa eu ver aqui. GitHub.com Deixa eu acessar ele aqui.ithub.com acessar ele aqui webcolor webcolor cadê cadê cadê cadê cadê webcolor deploy aqui e aí eu vou criar aqui uma nova pasta certo e eu vou colocar aqui certo vamos ver deixa eu botar aqui beleza vou botar aqui é o green certo e eu vou Blue Green Certo?

**[01:27]** E eu vou colocar aqui o meu Deployment Ponto YAML Ok? E aí Vou pegar aqui o conteúdo Certo? Vou colocar ele aqui E aí eu vou subir aqui Blue Green aqui e aí vou subir aqui blue green e aí eu faço o commit e o push agora eu vou fazer o seguinte eu vou colocar ele aqui na vou deletar esse cara e vou criar aqui a application Deixa eu deletar ele aqui primeiro. Kubectl. Delete. Menos F. Certo? Coloco aqui. E aí eu vou agora fazer o seguinte.

**[02:16]** Eu vou pegar aqui a application. Que eu já tenho aqui. Vou deixar disponível aí para vocês também. E aí no caso aqui o path. Eu vou colocar o que eu coloquei aqui para o blue green. Dessa forma. Aqui. Pá. Beleza. E aí vamos ver aqui a magia acontecendo. Eu vou executar esse cara. E ainda está deletando aqui. Eu deixei o dashboard ativo. Vamos ver aqui. Está tentando carregar porque provavelmente deve ter deletado já vamos ver aqui elite já foi eu vou executar aqui agora como ctr apply menos f app blue green executo E aí beleza se eu vir aqui agora no Argo CD vamos ver aqui, onde é que está o Argo CD está aqui, vamos atualizar, olha lá, eu estou com o Argo CD rodando e se eu olhar aqui agora, olha lá na verdade, ele não está aqui com o deployment ele está com o rollout e aí, como é que eu faço aqui para promover ou fazer a alteração da mesma forma que eu faria fazendo aqui localmente aqui a idéia é só mostrar pra você ó ele mostra que os podes aqui o mapeamento eu vou botar aqui o ip do active que há pouquinho aparece aqui vou botar aqui também o preview beleza lá eu tenho aqui tem aqui também lá e aí tá funcionando de boa se eu quiser alterar eu vou lá no repositório deixa eu até vir aqui direto acessando o repositório e aí eu venho aqui, blue green, deployment, ok, beleza, e aí eu venho aqui, blue, e aí eu boto aqui agora o green, fazendo aqui o commit, certo, e aí, ok, roda aqui, vamos ver, vamos ver o que vai rolar aqui. Vou atualizar. Deu algum problema aqui no meu...

**[04:26]** Deixa eu ver aqui. Executar de novo. Foi o meu dashboard. Vamos ver aqui. Está dando algum ruim aqui na hora de carregar. Vamos ver. Ah, é porque está o namespace. Aqui eu tenho que ir no namespace webcall. Faz certo, dá certo. Aí aqui, beleza Vamos ver aqui agora Ah lá Eu tenho aqui o rollout Ele atualizou? Ah não Tem aqui fazer o refresh Pra ele atualizar, beleza Faz certo que dá certo Acontece Aqui, vamos ver como é que tá aqui. Olha lá, ele já fez. E aí, deixa ele terminar, deixa eu abrir aqui.

**[05:12]** Eu consigo agora fazer o promote. Deixa eu ver aqui, ele tá ainda carregando. Vamos ver lá no Argo. Aqui ele ainda tá carregando aqui, ele tá esperando aqueles 30 segundos né a lá beleza estabilizou tá pausado a lá e aí aqui eu posso vir e fazer aqui simplesmente alteração, vai fazer aqui o chaveamento, vai rolar aqui o contador, e aí daqui a pouco esse cara vai embora lá. Já chaveou aqui para mim, deixa eu ver aqui no serviço, se eu olhar aqui no serviço, já chaveou o ative, eu vou atualizar aqui, está com o win, e aqui ele está com o win também que eu promovi certo então no arco-íris e você vê que cara alteração é bem simples de fazer você colocou application você vai ter aqui o mesmo comportamento mesmo comando mesmo dashboard é só você ter aqui a automação via application mas é da mesma forma como se você tivesse executando de forma local agora sim vamos ver lá o canary deployment

---

← [Rollouts Dashboard](../m10-blue-green-e-canary-deployments-com/dp18-m10-a04-rollouts-dashboard.md) · [Canary Deployment](../m10-blue-green-e-canary-deployments-com/dp18-m10-a06-canary-deployment.md) →
