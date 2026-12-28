---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 10
titulo: "Auto Prune"
duracao: "03:57"
status: transcrita
conteudo_id: 18969
video_id: "09c90b5d-b22d-4e61-be2e-4d8485ed155c"
temas: []
---

# Auto Prune

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Autoself Heal Pratica](../m06-gitops-deploy-pratica-argocd/f425-m06-a09-autoself-heal-pratica.md) · [Kustomize](../m06-gitops-deploy-pratica-argocd/f425-m06-a11-kustomize.md) →

## Transcrição

**[00:00]** Agora sim, começando. Bom, e agora que a gente já viu aqui as nossas pods aqui executando o self-heal funcionando na prática, a gente vai testar o prune. O prune, o objetivo dele é remover todo o arquivo que é removido do Git, ele é removido aqui de dentro da nossa aplicação. Então, a gente vai remover essa propriedade aqui, o service. Então, a gente vai vir aqui no nosso arquivo do Git. Para não precisar deletar, eu só vou renomear ele. Quando eu renomeio aqui e dou um git status, ele identifica que foi deletado o nosso arquivo. Então, eu vou fazer o commit dessa informação, ou seja, deletando o nosso arquivo. Então, vou adicionar só essa informação, que o nosso arquivo foi deletado.

**[00:51]** Vou dar um git commit, menos m, e vou colocar delete service email. E vou mandar as alterações para o nosso repositório Git. Bom, agora que o nosso repositório Git foi alterado, aqui o Argo CD vai ver que essa operação aconteceu. Vou dar um refresh para ir mais rápido. E vai sincronizar aqui. Viu? Ele identificou que o arquivo havia sido alterado e já atualizou aqui o nosso servidor. Ou seja... E aqui é como o Tio Ben falava para o Peter Parker, grandes poderes trazem grandes responsabilidades.

**[01:41]** Qualquer coisa que a gente alterar, deletar, excluir no nosso repositório Git, ele também vai ser excluído aqui dentro do nosso cluster. Isso é muito bom, mas também pode ser perigoso, porque se a gente altera algum arquivo errado, se a gente por algum motivo vai lá e leva... alguma alteração incorreta para dentro do nosso Git, isso vai refletir aqui dentro do nosso cluster. Agora a gente vai voltar o nosso arquivo aqui para o nome dele original. Vou fazer também o git status. Vou adicionar de novo esse arquivo para a gente ver ele voltando lá para a nossa aplicação e porque ele também é importante para o restante do nosso treinamento.

**[02:32]** Aí aqui eu vou colocar git commit menos m, restore service. E vou mandar essas alterações para o nosso servidor. Agora que ele foi restaurado aqui, ele vai aparecer aqui dentro do nosso Argo CD, sendo atualizado de novo o nosso recurso service dentro do nosso cluster. Aqui, o AutoSync está ativado. Vou dar um refresh para ele mais rápido. Bom, aí ele viu que estava fora de sincronia e já sincronizou de novo. Bom, aqui a gente finaliza essa parte de configuração do nosso Argo.

**[03:21]** A gente deixou ele configurado, a nossa aplicação está rodando, ele está enxergando o que é modificado no Git e atualizado dentro do nosso servidor. O que a gente altera aqui dentro do nosso cluster, dentro do nosso servidor. Também volta ao estado original dele, ou seja, mantém aqui a sincronia dos nossos ambientes. E agora a gente vai aprender um outro componente importante que serve para a gente, que ajuda a gente em aplicações de grande porte, que é o Customize.

---

← [Autoself Heal Pratica](../m06-gitops-deploy-pratica-argocd/f425-m06-a09-autoself-heal-pratica.md) · [Kustomize](../m06-gitops-deploy-pratica-argocd/f425-m06-a11-kustomize.md) →
