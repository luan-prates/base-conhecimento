---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 9
titulo: "Autoself Heal Pratica"
duracao: "04:01"
status: transcrita
conteudo_id: 18968
video_id: "470ba48f-5f04-42c9-977c-d0af44e3ecc5"
temas: []
---

# Autoself Heal Pratica

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Autosync Teoria](../m06-gitops-deploy-pratica-argocd/f425-m06-a08-autosync-teoria.md) · [Auto Prune](../m06-gitops-deploy-pratica-argocd/f425-m06-a10-auto-prune.md) →

## Transcrição

**[00:00]** Bom, e aqui agora na tela do nosso editor de código, da nossa IDE, então a gente vai vir aqui e vai ativar a nossa política de sincronização automática. E para isso a gente vai adicionar aqui as nossas propriedades, lembrando que como é uma informação que é do Sync Policy, eu tenho que colocar ela para dentro dessa propriedade Sync Policy. Se ela ficar para o lado... no mesmo nível aqui, o arquivo de interpretação aqui, YAML, vai entender que ele não faz parte do Sync Policy. Bom, então aqui no Automate a gente vai colocar o nosso comando prune e setar ele como true e o self-heal a gente também vai colocar como true. E aí a gente salva o arquivo e, mais uma vez, como esse arquivo é uma configuração para o funcionamento do Argo, eu tenho que executar o comando kubectl apply, porque ele está modificando as configurações do Argo.

**[01:11]** Então eu vou dar um apply aqui, ele vai me informar que a demo app foi configurada, e aí a gente vem aqui, dentro da nossa aplicação, vou dar um refresh, aparentemente aqui não mudou nada, mas... Se a gente for no nosso terminal e aumentar o número de pods, a gente vai ver que quando ele subir aqui novas pods, ele não vai conseguir instanciar e vai manter sempre duas pods. Vamos lá no nosso terminal aumentar esse número de pods. Bom, aqui no nosso terminal, a gente vai dar o comando kubectl scale deployment demo app, a quantidade de réplicas e o nosso namespace aqui, que é o demo, que a gente quer aumentar. Então, eu vou dar o enter.

**[02:07]** Ele vai informar que escalou. Quando a gente vem para cá, ele instancia novas três pods aqui, mas ele fica aqui executando. Faz poucos segundos que instanciou, está carregando. Essa mudança que a gente faz direto no servidor, ela não consegue subir. Por quê? Porque o estado original é que tem duas apps. Então, aqui, como a gente viu, ele fica rodando aqui, ele tenta inicializar uma nova pod, só que como o nosso self-heal está ligado, como a sincronização automática está ligada, ele não permite que essas pods fiquem executando. Então ele vai lá, não deixa inicializar, ou enquanto ele está subindo, ele já vai lá e derruba, mantendo o estado original do que tem no Git, de apenas duas pods.

**[03:08]** E agora que a gente viu que as nossas duas pods aqui estão rodando, que o Self-Heal manteve o estado do nosso Git, a gente vai fazer um teste no Prune. Que é o quê? A gente vai deletar. Então, aqui no nosso repositório de configuração, a gente vai vir no arquivo service. Eu vou deletar o arquivo e vou dar um Git status. Vou atualizar lá no nosso repositório. O kit delete service E é meu vou Dar um quick push e O nosso repositório foi atualizado

---

← [Autosync Teoria](../m06-gitops-deploy-pratica-argocd/f425-m06-a08-autosync-teoria.md) · [Auto Prune](../m06-gitops-deploy-pratica-argocd/f425-m06-a10-auto-prune.md) →
