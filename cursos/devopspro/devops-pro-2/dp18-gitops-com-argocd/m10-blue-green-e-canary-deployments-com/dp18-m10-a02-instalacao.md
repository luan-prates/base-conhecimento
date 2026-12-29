---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Blue-Green e Canary Deployments com Argo Rollouts"
aula: 2
titulo: "Instalação"
duracao: "02:37"
status: transcrita
conteudo_id: 1147
video_id: "f1ccb952-25c7-4062-9912-7629c27a12dc"
temas: []
---

# Instalação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Blue-Green e Canary Deployments com Argo Rollouts](dp18-m10-blue-green-e-canary-deployments-com.md)

← [Introdução](../m10-blue-green-e-canary-deployments-com/dp18-m10-a01-introducao.md) · [Blue-Green](../m10-blue-green-e-canary-deployments-com/dp18-m10-a03-blue-green.md) →

## Conteúdo

Link para a instalação

https://argoproj.github.io/argo-rollouts/installation/

## Transcrição

**[00:00]** Antes da gente começar aqui a utilizar o Argo Rollout junto com o Argo CD, eu preciso fazer a instalação, porque ele não vem junto com o Argo CD. Então eu preciso, na verdade, fazer aqui duas instalações. Eu preciso fazer a instalação dos controladores, que é o controlador que eu vou utilizar no Kubernetes, os CRDs, e também do plugin para o Kubectll então são duas instalações que eu tenho que fazer uma no cluster kubernetes e outra na minha máquina que é o plugin do kubectl então para isso eu vou seguir aqui ó o passo a passo mesmo de instalação eu tenho aqui ó o controlador e eu tenho aqui também cadê o kubectl plugin Então aqui eu já vou fazer essa instalação Seguindo aqui o passo a passo Que eu vou colocar aí embaixo o link Abaixo do vídeo E aí eu vou fazer aqui o meu deploy Primeiro eu vou criar o namespace Certo?

**[01:04]** E aí depois eu vou vir aqui e vou criar aqui os meus CRDs e os outros componentes do Argo rollout ponto importante aqui eu tô utilizando um cluster Kubernetes apenas e aqui você pode utilizar o ambiente local sem problema nenhum aqui eu tô utilizando o AKS certo só para mostrar aqui ó como CTL get nodes tô utilizando aqui o AKS com três nós mas você pode utilizar aí outro sem problema e eu tenho aqui já o Argo CD instalado então mesma coisa você faz aqui a instalação e vai dar tudo certo no caso aqui é eu tenho a instalação aqui do cubctl plugin né do rollout mas é só seguir aqui o passo a passo da documentação aqui no caso para instalação com o Linux tem aqui também para utilizando série do Docker e outras instalações no meu caso aqui eu não vou fazer essa instalação. Por quê?

**[02:07]** Porque eu já tenho ela aqui instalada. Então, se eu pegar aqui o comando, eu já consigo ver a versão que eu estou utilizando. Então, eu não vou fazer a instalação. Mas, você seguindo aí, você consegue fazer de boa a instalação e consegue trabalhar sem problema nenhum, certo? Então, agora, tudo instalado, vamos para a parte prática e entender mais sobre as estratégias de deploy, Blue Green e o Canary aqui com o Argo CD.

---

← [Introdução](../m10-blue-green-e-canary-deployments-com/dp18-m10-a01-introducao.md) · [Blue-Green](../m10-blue-green-e-canary-deployments-com/dp18-m10-a03-blue-green.md) →
