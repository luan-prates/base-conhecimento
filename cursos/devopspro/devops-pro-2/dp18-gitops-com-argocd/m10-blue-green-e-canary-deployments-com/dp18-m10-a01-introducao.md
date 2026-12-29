---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Blue-Green e Canary Deployments com Argo Rollouts"
aula: 1
titulo: "Introdução"
duracao: "03:58"
status: transcrita
conteudo_id: 1146
video_id: "5f4507cc-803a-4ec1-9233-3978483b2489"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Blue-Green e Canary Deployments com Argo Rollouts](dp18-m10-blue-green-e-canary-deployments-com.md)

← [Diferenças entre App of Apps e ApplicationSets](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a06-diferencas-entre-app-of-apps-e-applicationsets.md) · [Instalação](../m10-blue-green-e-canary-deployments-com/dp18-m10-a02-instalacao.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui no nosso curso de GitOps com Argo CD. Esse capítulo aqui, ele é voltado para estratégias de deploy. E aí você deve estar se perguntando agora, Fabrício, o que é estratégia de deploy? Vamos lá. Sempre que a gente vai fazer o deploy da nossa aplicação no ambiente, e aqui, beleza, a gente vai falar sobre Kubernetes, mas VM qualquer ambiente a gente tem que pensar em como vamos entregar esse software Fabrício, como assim? Quando nós vamos entregar um software no ambiente mudar a versão da aplicação fazer uma entrega eu corro o risco de ter um downtime, eu corro o risco de ter um downtime.

**[00:50]** Eu corro o risco de que aquela troca de versão faça com que, em algum momento, eu não tenha a minha aplicação disponível para fazer o processamento, para receber requisições. E isso é um problema, porque nesse período, o usuário não vai ter acesso. Então, as estratégias de deploy são abordagens, são táticas, são estratégias que eu utilizo para garantir que eu não tenha esse downtime. E aí, é claro que eu tenho uma série de estratégias como o recreate, esse recreate, ele recria tudo, então eu vou ter downtime. Eu tenho rampage deployment, euria tudo, então eu vou ter downtime, eu tenho ramped deployment, eu tenho blue-green, eu tenho canary, eu tenho diversas estratégias. Cada uma delas tem as suas características, umas consomem mais ou menos recurso computacional, são mais rápidas, são mais demoradas, possibilitam testes e não possibilitam testes, possibilitam testes e possibilitam testes e não possibilitam testes, possibilitam testes e possibilitam testes de outra forma e por aí vai.

**[01:50]** Então é importante saber as estratégias de deploy. No curso de Kubernetes, eu falo sobre as principais estratégias de deploy sobre o recreate, o rampage, o bluegreen, o canary e a gente implementa tudo lá utilizando os recursos do kubernetes e alguns deles a gente implementa ali de uma forma até ruim mas aqui nesse capítulo eu vou mostrar para você como fazer as duas principais estratégias de deploy utilizadas no mercado, o Blue Green e o Canary. Tudo isso utilizando aqui o Argo CD. E aí você pode estar pensando, pô Fabrício, mas o Argo CD consegue fazer isso?

**[02:36]** Eu consigo aplicar GitOps e também aplicar essas estratégias? Não, você não vai fazer só com o Argo CD. Na verdade, a gente vai utilizar aqui um outro projeto que faz parte da solução Argo, que é o Argo Rollout. Deixa eu abrir aqui. Certo? Aqui. Ele é um projeto que, na verdade, é um projeto de controladores, nada mais são do que um conjunto de CRDs, de Custom Resource Definition, que ajudam a fazer essa estratégia de deploy a Canary e também a Blue Green. Então, aqui eu vou utilizar o Argo Rollout. Basicamente, a gente vai utilizar aqui o Argo Rollout no lugar do deployment.

**[03:25]** Pô, Fabrício, mas a gente vai deixar de usar o deployment do Kubernetes? Vamos, porque o Argo Rollout vai ajudar a fazer essa troca e vai fazer a gerência dos repcassets. Tem muito mais coisa, a gente vai ver aqui. E ele vai tornar possível fazer de uma forma muito mais eficiente o Blue Green e o canary deployment então esse capítulo aqui é tem como objetivo fazer aí as duas estratégias de deploy utilizando os recursos do ar você de e do arco colar certo então bora lá

---

← [Diferenças entre App of Apps e ApplicationSets](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a06-diferencas-entre-app-of-apps-e-applicationsets.md) · [Instalação](../m10-blue-green-e-canary-deployments-com/dp18-m10-a02-instalacao.md) →
