---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 2
titulo: "Criando Cluster"
duracao: "01:50"
status: transcrita
conteudo_id: 18961
video_id: "9d1194dc-5e41-438c-82f6-3ed181d43d47"
temas: []
---

# Criando Cluster

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Introdução](../m06-gitops-deploy-pratica-argocd/f425-m06-a01-introducao.md) · [Argo CD Interface](../m06-gitops-deploy-pratica-argocd/f425-m06-a03-argo-cd-interface.md) →

## Transcrição

**[00:00]** Bom, agora chegou à parte prática de verdade, onde a gente vai criar o nosso cluster, né? Então, para isso, a gente vai usar a nossa ferramenta kind e vai dar o comando kind create cluster. Bom, e ele faz um monte de coisa por debaixo dos panos. Ele vai baixar uma imagem que contém o Kubernetes, ele sobe um container que vai ser o nó do nosso cluster, inicializa o control plane, que é o cérebro do nosso Kubernetes, E, importante, ele já configura também o kubecfg. Ele já configura o kubecfg para auxiliar o apontamento para o nosso cluster novo, que está sendo recém-criado. Bom, aí a gente executa. Ele pede permissão para acessar a nossa página.

**[00:46]** Bom, aqui ele está baixando a imagem, preparando os nós, descrevendo as configurações, startando o control plane que a gente já conversou. Aqui está a nossa aplicação já instalada, já rodando todos os comandos certinho. Então aqui ele foi, preparou os nós, escreveu as configurações, startou o nosso control plane, instalou o CNI, instalou o StorageClass, ou seja, ele instalou tudo aquilo que ele precisava para executar o nosso cluster local. Bom, e agora a gente vai rodar o nosso comando kubectl get nodes, ou seja, a gente vai verificar o estado que está o nosso cluster. Então aqui a gente pode ver, ele dá o name, coloca o status, ou seja, Ready, ou seja, ele está pronto para ser utilizado, os segundos aqui que ele já está todo, 68 segundos de vida, e a role control plane, e a versão que a gente está utilizando dessa nossa imagem.

**[01:43]** Pronto, o nosso cluster já está no ar e pronto para a gente fazer o deploy das nossas aplicações.

---

← [Introdução](../m06-gitops-deploy-pratica-argocd/f425-m06-a01-introducao.md) · [Argo CD Interface](../m06-gitops-deploy-pratica-argocd/f425-m06-a03-argo-cd-interface.md) →
