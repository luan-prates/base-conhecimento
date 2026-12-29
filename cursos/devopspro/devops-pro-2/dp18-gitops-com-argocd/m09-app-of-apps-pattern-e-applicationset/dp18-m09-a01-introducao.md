---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "App of Apps Pattern e ApplicationSet"
aula: 1
titulo: "Introdução"
duracao: "02:04"
status: transcrita
conteudo_id: 1140
video_id: "fb3044d3-8c32-4136-8e3a-fb1af3fbff01"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [App of Apps Pattern e ApplicationSet](dp18-m09-app-of-apps-pattern-e-applicationset.md)

← [Applications em Múltiplos Clusters](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a03-applications-em-multiplos-clusters.md) · [O que é o App of Apps ?](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a02-o-que-e-o-app-of-apps.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui do nosso curso de GitOps com Argo CD. Bom, você já viu muita coisa aqui em relação ao Argo CD. E você já deve ter percebido que por mais que o Argo CD ajude a gerenciar as nossas aplicações, gerenciar os elementos que também vão compor ali a nossa infraestrutura, as ferramentas que a gente vai utilizar, conforme vai crescendo aí o ambiente, conforme vai aumentando a complexidade, vai ficando difícil de gerenciar, né? São várias applications, app projects, outros clusters Kubernetes para gerenciar e cara, o Argo CD vai ficando complexo também então esse capítulo aqui ele tem como objetivo ajudar você a lidar com essa complexidade, eu vou mostrar para você aqui, diversos recursos e práticas que você pode utilizar aqui com o Argo CD para você simplificar o seu gerenciamento.

**[01:08]** Então esse capítulo vai ser dedicado para a gente falar sobre o padrão App of Apps que é amplamente utilizado no mercado quando se fala em Argo CD e que vai fazer você se diferenciar como um profissional que sabe utilizar corretamente o Argo CD. E a gente vai ver também como trabalhar com o Application Set para você conseguir com uma application só, ou melhor, um manifesto só, criar e gerenciar várias applications. Então, esse capítulo aqui é justamente para ajudar você a lidar com essa complexidade e você vê também as vantagens em relação à utilização do app of apps e também o application set você vai ver que a gente vai simplificar muito aí a complexidade em ambientes escaláveis e ambientes de grande porte então vamos

---

← [Applications em Múltiplos Clusters](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a03-applications-em-multiplos-clusters.md) · [O que é o App of Apps ?](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a02-o-que-e-o-app-of-apps.md) →
