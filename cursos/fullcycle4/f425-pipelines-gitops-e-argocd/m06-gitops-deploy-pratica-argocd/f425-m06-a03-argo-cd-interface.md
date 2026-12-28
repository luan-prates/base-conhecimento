---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 3
titulo: "Argo CD Interface"
duracao: "03:01"
status: transcrita
conteudo_id: 18962
video_id: "0fcde785-19b3-42c7-9b79-5a993c899a54"
temas: []
---

# Argo CD Interface

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Criando Cluster](../m06-gitops-deploy-pratica-argocd/f425-m06-a02-criando-cluster.md) · [Argo CD Install](../m06-gitops-deploy-pratica-argocd/f425-m06-a04-argo-cd-install.md) →

## Transcrição

**[00:00]** Bom, e agora que a gente instalou o nosso Argo CD, o que compreende, né? Quais são os recursos que são instalados lá junto com o nosso Argo CD? Bom, a primeira parte é a interface gráfica e as linhas de comando. Ou seja, a gente consegue gerenciar lá o nosso Argo CD através da interface gráfica, que é o que a gente vai acessar daqui a pouquinho, e também via linha de comando. E essa parte de interface gráfica e linha de comando... É chamada de API Server. Ele é a nossa porta de entrada para gerenciar o nosso Argo. Então a gente pode usar tanto a parte gráfica quanto a parte de linhas de comando. Ele é a nossa porta de entrada. Outro componente que também sobe junto com o Argo CD é o Repo Server. E o segundo componente que sobe junto com o nosso Argo CD, que faz parte do nosso Argo CD, é o Repo Server. E ele é o responsável por clonar o nosso repositório Git.

**[00:57]** E transformar os arquivos que estão lá, ou seja, processar os manifestos que estão lá, os arquivos de configuração, em manifestos finais. Sendo o Customize ou o Helm, que a gente vai ver um pouquinho mais para frente. Ou seja, ele acessa o repositório, entende o que tem dentro do repositório. Bom, e com esses manifestos prontos para serem utilizados, quem é que vai consumir esses recursos? Aí é o nosso terceiro componente, que é a Application Controller. Ele é de fato o agente que fica constantemente em execução, comparando o que tem no Git com o que está dentro do nosso cluster. Ou seja, ele pega o arquivo que foi o manifesto que foi processado ali no nosso Repo Server, analisa e verifica se o nosso ambiente, se o nosso cluster continua em conformidade com a informação do nosso Git.

**[01:50]** Caso ele não esteja, ou porque o Git está diferente, e foi atualizado, então ele aplica essa alteração do Git dentro do nosso cluster, ou se o Git não foi modificado, não tem nenhuma alteração, e o nosso cluster sofreu qualquer tipo de alteração, ele pega as informações que tem no Git e aplica novamente no nosso cluster, fazendo aquele processo de reconciliação. E além desses três principais componentes, alguns outros componentes... com adjuvantes também sobem, que é o caso de um Redis, o Dex para autenticação e alguns controllers para recursos como Application Set e Notifications. Mas, por hora, esses três primeiros são os essenciais que a gente vai usar e trabalhar bastante agora na parte prática.

**[02:43]** E agora que a gente já entendeu tudo o que envolve, tudo o que sobe em conjunto lá no nosso Argo CD, a gente vai lá para a tela do terminal. e vai vasculhar um pouquinho, vendo as pods, o que está em execução e como a gente vai criar a nossa aplicação lá dentro.

---

← [Criando Cluster](../m06-gitops-deploy-pratica-argocd/f425-m06-a02-criando-cluster.md) · [Argo CD Install](../m06-gitops-deploy-pratica-argocd/f425-m06-a04-argo-cd-install.md) →
