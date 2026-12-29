---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Introdução GitOps"
aula: 5
titulo: "Ferramentas de GitOps"
duracao: "03:08"
status: transcrita
conteudo_id: 1048
video_id: "cfa7f0b2-58cd-44ca-aea8-894aa38a400f"
temas: []
---

# Ferramentas de GitOps

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Introdução GitOps](dp18-m01-introducao-gitops.md)

← [GitOps vs CI/CD](../m01-introducao-gitops/dp18-m01-a04-gitops-vs-ci-cd.md) · [Ferramentas de GitOps - Links](../m01-introducao-gitops/dp18-m01-a06-ferramentas-de-gitops-links.md) →

## Transcrição

**[00:00]** Quando a gente fala em aplicar as práticas de GitOps, assim como o DevOps, não tem jeito. Você vai ter que utilizar algumas ferramentas. E a primeira delas é que você precisa ter um repositório Git para você armazenar todo o código, versionar e ter ali todo o fluxo de criação. Agora, aonde você vai colocar esse seu repositório Git? Você pode utilizar qualquer serviço, GitLab, GitHub, você pode criar no seu ambiente on-premise sem problema nenhum. Aqui, no caso, no nosso treinamento, eu vou utilizar o GitHub, mas pode utilizar qualquer um. Outro ponto importante, você precisa ter o cluster Kubernetes, que vai ser utilizado para fazer a criação da aplicação.

**[00:47]** Você pode utilizar qualquer cluster Kubernetes, inclusive você pode fazer testes com o seu ambiente local, utilizando o K, K3D, não tem problema. Agora, agentes de GitOps. Eu tenho diversos no mercado. Eu quero mostrar para você aqui os principais. O primeiro é o Flux. O Flux foi a primeira ferramenta de GitOps criada pela Waveworks, certo? Cada vez mais ele tem entrado em desuso, ainda mais que a Waveworks não existe mais, então perdeu o principal mantenedor. Ainda é bastante utilizado, tem apoio da comunidade, mas tem perdido cada vez mais para o Argo CD, que é a ferramenta que a gente vai utilizar aqui no treinamento.

**[01:37]** Eu tenho também o Flat, que é a ferramenta criada pela Suzy, barra Rancher, e sinceramente eu utilizei ele bem pouco, tá, então assim eu não vejo tanta adoção dele no mercado, eu vejo muito mais do próprio Argus CD que a gente vai falar mais nos próximos capítulos. E uma outra dica que eu dou pra você aqui é que você siga, certo, a Open GitOps. O que siga a Open GitOps. O que é a Open GitOps? São os padrões de código aberto que determinam aqui os princípios do GitOps. Então toda aquela parte que eu falei para você de princípios do GitOps, de que ele é declarativo, versionável e mutável, pool automático de código, reconciliação contínua, tudo isso faz parte aqui dos padrões do Open GitOps.

**[02:35]** Então, aqui você vai ter mais notícias, você vai ter as alterações nos princípios. Então, eu aconselho que você acompanhe aqui, principalmente o blog deles aqui que eles possuem bastante conteúdos legais aqui em relação a GitOps, certo? Então agora que você entendeu o GitOps, a diferença dele em relação a Pipeline CI e CD, as ferramentas e o OpenGitOps, vamos entender mais sobre o Argo CD que é a ferramenta que a gente vai utilizar aqui.

---

← [GitOps vs CI/CD](../m01-introducao-gitops/dp18-m01-a04-gitops-vs-ci-cd.md) · [Ferramentas de GitOps - Links](../m01-introducao-gitops/dp18-m01-a06-ferramentas-de-gitops-links.md) →
