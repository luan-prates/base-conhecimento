---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 8
titulo: "Autosync Teoria"
duracao: "05:02"
status: transcrita
conteudo_id: 18967
video_id: "326d7e87-f612-43a7-a36d-c7209877d4b2"
temas: []
---

# Autosync Teoria

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Manifest](../m06-gitops-deploy-pratica-argocd/f425-m06-a07-manifest.md) · [Autoself Heal Pratica](../m06-gitops-deploy-pratica-argocd/f425-m06-a09-autoself-heal-pratica.md) →

## Transcrição

**[00:00]** Bom, a parte manual de atualizar o nosso cluster foi interessante. Bom, a gente pôde entender como é a capacidade do Argo de lidar com as mudanças dentro do nosso cluster. Então, quando o nosso status ficava sync out, a gente ia lá e atualizava através do comando sync. Porém, isso em produção fica muito inviável. Por quê? Porque a gente não tem o propósito. É a gente ter essa automação funcionando, rodando, poder usufruir de todas essas capacidades do Argo para ele poder fazer essa reconciliação de uma forma automática. Então, agora a gente vai ativar a nossa sincronização automática. E para isso, a gente vai utilizar um novo parâmetro dentro da nossa Sync Policy, que é o Automated. A partir de agora, sem precisar a gente clicar lá no botão de Sync, todo commit, toda alteração vai ser aplicada. Ou seja, a gente vai desligar a parte manual e começar a deixar ele de uma forma automática.

**[01:08]** Agora, no nosso fluxo, todo commit vira um deploy automático. E esses são os parâmetros que a gente vai adicionar agora no nosso manifesto application. Então, a gente vai passar o parâmetro automated. A gente vai passar agora... o parâmetro automated. E dentro desse parâmetro a gente tem duas propriedades, que é o prune e o self-heal. O prune basicamente remove o que saiu do Git. O self-heal é aquele que reverte as nossas mudanças manuais. Essas três linhas vão mudar o comportamento de como funciona a nossa sincronização automática. E essas três linhas mudam todo o comportamento de como funciona o nosso fluxo de sincronização.

**[01:58]** Self-heal e prune. O que eles significam? Bom, o self-heal é o responsável por gerenciar as mudanças dentro do nosso cluster. Ou seja, o que acontece lá manualmente, se a gente aumentar os números das nossas pods que estão em execução, ele vai olhar, ver que houve a modificação no nosso servidor, comparar com o que está no Git e... deixar da forma como está no Git, ou seja, ele vai garantir que aquilo que está no Git, o estado que está no Git, permaneça no nosso cluster. Então, resumindo, se algo é modificado no nosso cluster, ele é revertido para o estado como está no Git.

**[02:47]** E o prune? O prune é como se fosse uma poda, ou seja, arquivos que foram deletados, recursos que já não precisam mais existir, ele vai lá, remove do Git, ele remove do nosso cluster. Isso acontece quando a gente precisa atualizar os nossos arquivos, quando a gente precisa fazer alguma modificação onde não faz mais sentido ter alguns recursos. Então, a gente vai lá e realmente remove o que tem no Git, ele garante que vai ser removido dentro do nosso cluster. E junto, os dois garantem que o nosso cluster sempre vai estar igual ao nosso Git. Garantindo assim a igualdade. E aqui, por padrão, Esse intervalo de health check que ele fica fazendo de validar se a aplicação está igual do cluster com o Git, é de 3 minutos.

**[03:47]** Aqui, para o nosso treinamento, está ótimo. Poderia ser também configurado um webhook para toda alteração. Assim, no momento que acontecer a alteração, que ele identificou que houve alguma modificação, ele já equaliza de forma automática. O que a gente vai fazer agora? Agora a gente vai para uma parte prática, onde a gente vai aplicar essas correções. A gente vai aplicar essas alterações. A gente vai ativar... o nosso automate, vai colocar lá como true no nosso self-heal e no nosso pruning, e depois a gente vai subir as nossas máquinas via comando kubectl. Depois a gente vai olhar e ver dentro da nossa interface do Argo as pods sendo startadas, mas logo na sequência sendo podadas, ou seja, sendo desligadas, para que não fique um valor diferente daquilo que tem no Git.

**[04:43]** E o pruning, o que a gente vai fazer? A gente vai pegar, acessar o nosso repositório de configuração e vamos deletar lá também um arquivo. E aí a gente vai olhar na nossa interface também, dentro da nossa interface web e vai ver esse arquivo sumindo lá do nosso servidor.

---

← [Manifest](../m06-gitops-deploy-pratica-argocd/f425-m06-a07-manifest.md) · [Autoself Heal Pratica](../m06-gitops-deploy-pratica-argocd/f425-m06-a09-autoself-heal-pratica.md) →
