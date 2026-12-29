---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Primeiros passos no ArgoCD"
aula: 2
titulo: "Conceitos Básicos do ArgoCD"
duracao: "05:09"
status: transcrita
conteudo_id: 1065
video_id: "62023aff-e09c-4e9f-a646-4a04a33bfafb"
temas: []
---

# Conceitos Básicos do ArgoCD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Primeiros passos no ArgoCD](dp18-m03-primeiros-passos-no-argocd.md)

← [Introdução](../m03-primeiros-passos-no-argocd/dp18-m03-a01-introducao.md) · [Primeira Application pela Interface Web](../m03-primeiros-passos-no-argocd/dp18-m03-a03-primeira-application-pela-interface-web.md) →

## Transcrição

**[00:00]** Bom, então antes da gente ir para a prática realmente, vamos entender os principais termos e conceitos que nós vamos utilizar no Argo CD. Até também para quando eu falar com você, você saber exatamente sobre o que é, para que serve e o que eu estou falando. Primeira coisa, Application. Application é o grupo de recurso que vai ser criado no Kubernetes. Ou seja, toda vez que você for colocar a sua aplicação para ser gerenciada pelo Argo CD, você vai criar uma application para ela. E não é só a sua aplicação. Qualquer componente que você queira que o Argo CD verifique lá no repositório Git a base de verdade, sincronize e faça ser criado no cluster Kubernetes, que o estado do repositório seja exatamente o do cluster Kubernetes, você vai criar uma application.

**[00:54]** E aí você pode criar várias applications, você pode criar applications dentro de applications, a gente vai ver mais, a gente vai entrar mais a fundo nessa complexidade. Mas application é a base. E application nada mais é do que um Custom Resource Definition, é um CRD criado pelo Argo CD dentro do Kubernetes. Então, a gente vai trabalhar muito aqui com application. Outro ponto importante é o Application Source Type. Como eu já disse antes, uma das vantagens do Argo CD é que você consegue utilizar diversas ferramentas para criar o seu deploy, para gerenciar a sua aplicação. Você pode utilizar Helm, Customize, JSONet, Manifesto e por aí vai.

**[01:42]** Então toda vez que você vai criar uma application, você vai definir o application source type, qual é a origem, o tipo de origem dessa minha definição da aplicação. E é claro, eu tenho também o tool, que é a ferramenta usada para criar o manifesto, realm, customize e por aí vai. É a ferramenta que vai ser utilizada pelo Repository Service para criar o manifesto final e fazer a sincronização. Além disso, eu tenho o Target State. O que é o Target State? É o estado desejado da aplicação. Ou seja, o estado que é declarado no repositório Git. Então, quando eu estou cri declarado no repositório Git. Então, quando eu estou criando ali o meu repositório Git, declarando tudo que eu quero que seja criado no Kubernetes, eu estou definindo o meu target state, o meu estado-alvo.

**[02:39]** E eu tenho também o live state. O live state é o estado da aplicação no Kubernetes. E o objetivo do Argo CD é o quê? Fazer com que o Target State e o Live State sejam iguais. E aí eu tenho o Sync Status, que é o status de sincronização dessa minha aplicação. Ou seja, diz como está o estado do ambiente em relação ao estado declarado no repositório Git. Esse é o sync status. A gente vai ver que tem o out of sync, que é quando não está sincronizado, sincronizado e por aí vai. A gente vai ver isso na prática. E eu tenho o sync. O sync é o processo de alteração do estado do ambiente para que ele realmente esteja igual ao desejado no repositório Git.

**[03:27]** O sync nada mais é do que o processo de sincronização entre o target state e o live state. E eu tenho o sync operation status, que vai indicar se a sincronização foi bem sucedida ou não. Eu posso fazer também um refresh, que vai verificar o código com o estado do Kubernetes. A gente vai ver isso na interface. Eu vou ter lá um botão onde eu faço um refresh na tela e ele vai me dar o estado atual e vai me falar o que precisa ser feito. E um ponto muito importante também é que toda vez que eu faço um deploy no kubernetes utilizando o argo cd que eu faço alteração ali do estado eu vou ter a verificação de saúde da aplicação e aí isso é o health é a verificação de saúde da minha aplicação e vai indicar se ela está sendo executada corretamente eu posso começar a trabalhar com ela.

**[04:26]** E por conta do Health, ele ter essa verificação de saúde da aplicação, eu consigo fazer várias estratégias de depós diferentes com o Argo CD. Eu posso fazer um Blue Green, posso fazer um Canary, onde eu vou fazer a entrega progressivamente, verificar a saúde, garantindo que o usuário tenha um downtime mínimo da aplicação. Mas tudo isso a gente vai ver na prática. A gente vai evoluir todo esse processo de deploy. Mas agora que você sabe esses conceitos, que você já sabe os principais termos do Argo CD, vamos finalmente para a prática, criar a nossa application, botar a nossa aplicação para rodar utilizando o Argo CD e o Kubernetes.

---

← [Introdução](../m03-primeiros-passos-no-argocd/dp18-m03-a01-introducao.md) · [Primeira Application pela Interface Web](../m03-primeiros-passos-no-argocd/dp18-m03-a03-primeira-application-pela-interface-web.md) →
