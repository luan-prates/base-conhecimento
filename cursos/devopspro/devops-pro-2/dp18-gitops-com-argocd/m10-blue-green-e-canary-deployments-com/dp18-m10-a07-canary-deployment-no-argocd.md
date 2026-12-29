---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Blue-Green e Canary Deployments com Argo Rollouts"
aula: 7
titulo: "Canary Deployment no ArgoCD"
duracao: "03:55"
status: transcrita
conteudo_id: 1152
video_id: "79102dcb-5d08-4327-8c90-cd1cf96767fa"
temas: []
---

# Canary Deployment no ArgoCD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Blue-Green e Canary Deployments com Argo Rollouts](dp18-m10-blue-green-e-canary-deployments-com.md)

← [Canary Deployment](../m10-blue-green-e-canary-deployments-com/dp18-m10-a06-canary-deployment.md) · [Analysis](../m10-blue-green-e-canary-deployments-com/dp18-m10-a08-analysis.md) →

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

**[00:00]** Então vamos lá, para botar aqui esse cara para rodar lá no Argo CD, o que eu vou fazer? Eu vou pegar aqui o manifesto, vou lá no meu GitHub, certo? E vou alterar aqui, na verdade eu vou, ao invés de alterar, eu vou colocar aqui mais uma pasta, vou chamar aqui uma pasta de canary. Certo? E aí eu vou botar aqui deployment.yaml. Certo? Vou colar aqui. Beleza. E vou fazer o seguinte. Deixa eu dar um commit aqui. Canary. Certo? e aí eu vou fazer o seguinte, agora eu altero aqui o app vou botar aqui pra vou deixar aqui o webcolor vou botar aqui a pasta como canary e aí é isso vou aplicar aqui agora um kubectl apply, menos f o app e aí Vamos lá, beleza, ele criou Se a gente olhar aqui Vamos lá Ok, ó, vamos ver aqui Criou, certo Ele tá aqui criando O meu rollout Se eu olhar aqui Né, ele Vai tá vazio Porque eu não estou no namespace Aqui é o webcolor, beleza Ele vai criar Aqui ele está considerando Um novo, uma alteração Porque provavelmente Tinha aqui o meu O meu blue green

**[01:40]** Mas aqui Ele já criou Na verdade ele considerou uma alteração Mas aqui ele já criou, na verdade ele considerou uma alteração, mas aqui ele já pausou, deixa eu deletar esse cara, deixa eu matar esse carinha, kubectl aqui o menos f a gente faz aqui de novo o limite n opa ns web color para matar aqui tudo Tá certo E aí aqui vamos lá de novo deixa eu só ver se foi já tá indo Deixei terminar aqui de deletar. Pronto. Aqui, ó. Ele deletou, né?

**[02:26]** E aí, vou dar uma verificada aqui. Ver o que aconteceu. Beleza. Vamos agora. Cube CTR. Apply. Menos F. App. E aí, vamos lá. Beleza. Aplication. Agora, aparentemente, ele vai do zero. Vamos ver aqui. Agora foi zerado. Vamos ver aqui o rollout. Olha lá. Zerado. Beleza. E aí agora eu posso alterar aqui. Deixa eu alterar aqui no meu repositório. A versão aqui. No canary. Vou botar aqui deployment. Atualizo aqui. E aí eu boto aqui o green. Faço aqui o commit. ok E aí agora se eu vir aqui agora né ele já começou não aqui não foi mas eu se eu atualizar aqui ó ele vai vai começar na de novo eu posso esperar aqui três minutos poderia colocar aqui webhook ou fazer o sim que pelo arco-íris e de também se a lá e sem problema mas aqui ó ele foi E aí agora o processo é manual ou melhor o primeiro aqui é manual eu vou ter que você tá aqui o promote E aí ele vai fazendo mas cara comportamento é basicamente esse aqui ó, dá pause e aí vai fazendo aqui a promoção.

**[03:49]** Então é assim que funciona ele integrado no Argo CD utilizando o Canary deployment.

---

← [Canary Deployment](../m10-blue-green-e-canary-deployments-com/dp18-m10-a06-canary-deployment.md) · [Analysis](../m10-blue-green-e-canary-deployments-com/dp18-m10-a08-analysis.md) →
