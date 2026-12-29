---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento de Sincronização"
aula: 7
titulo: "Alterando o Reconciliation Loop"
duracao: "03:15"
status: transcrita
conteudo_id: 1104
video_id: "e14ae060-dd78-46af-9eee-044fa4dc6676"
temas: []
---

# Alterando o Reconciliation Loop

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento de Sincronização](dp18-m04-gerenciamento-de-sincronizacao.md)

← [Opções de Sincronização](../m04-gerenciamento-de-sincronizacao/dp18-m04-a06-opcoes-de-sincronizacao.md) · [Reconciliation Loop por WebHook](../m04-gerenciamento-de-sincronizacao/dp18-m04-a08-reconciliation-loop-por-webhook.md) →

## Transcrição

**[00:00]** Legal, mostrei aqui para você como fazer a reconciliação automática das suas applications, dos seus recursos que vão estar lá no repositório Git com o seu ambiente. E esse processo de reconciliação é feito periodicamente. O Argo CD vai, de tempos em tempos, verificar nos repositórios se teve alteração. Se tiver out of sync, ele vai lá e vai aplicar. Ele vai de tempos em tempos verificar nos repositórios se teve alteração. Se tiver out of sync ele vai lá e vai aplicar. Isso é o que a gente chama de reconciliation loop. E por padrão o período é de 3 minutos. Mas será que dá para fazer a alteração desse período para poder aumentar ou diminuir esse tempo? É claro que dá e eu vou mostrar para você agora. Para a gente fazer esse tipo de alteração, eu tenho aqui o config map do Argo CD. Se eu executar aqui, kubectl get config map, aqui "-n argo-cd", ele vai mostrar aqui alguns config maps que são criados na instalação do Argo CD.

**[01:08]** E eu tenho aqui o Argo CD CM, que é esse cara aqui que eu vou alterar. Então eu venho aqui, clubectl, edit, config map, coloco aqui o nome do config map, "-n argo cd", e aí ele vai abrir aqui a edição desse config map, você vê que não tem inclusive dado nenhum, não tem nenhum data aqui, não tem nenhum campo que está configurado, então a gente vai configurar agora, eu vou botar ele para editar, você pode pegar aqui o arquivo, colocar no VS Code para atualizar, mas aqui eu vou fazer direto no editor, então eu adiciono aqui o arquivo, colocar no VS Code para atualizar, mas aqui eu vou fazer direto no editor. Então eu adiciono aqui o campo data, que vão ter as informações do config map. E vou adicionar aqui o timeout.reconciliation.

**[02:02]** Certo? Aqui, timeout.reconciliation. reconciliation certo aqui ó time out reconciliation eu vou colocar aí embaixo certinho o nome do campo para você colocar vou botar um exemplo aí do config map e por padrão ele vai estar aqui ó é com um período de três minutos certo mas eu posso por exemplo colocar aqui para sei lá botar aqui 120 segundos na 120s e vai fazer aqui a cada dois minutos eu posso botar sei lá a cada dez minutos colocando aqui sei lá 600 segundos e por aí vai então dependendo do que você colocar aqui certo ele vai vai definir aqui quanto tempo que você vai ter na cada uma do que vai ser o reconciliation loop certo então é só alterar aqui time out reconciliation e aí atualiza aqui Opa e aí vai dar tudo certo você vai ver que vai mudar o período de reconciliação vai deixar de ser três minutos para ser o período que você colocou ali

---

← [Opções de Sincronização](../m04-gerenciamento-de-sincronizacao/dp18-m04-a06-opcoes-de-sincronizacao.md) · [Reconciliation Loop por WebHook](../m04-gerenciamento-de-sincronizacao/dp18-m04-a08-reconciliation-loop-por-webhook.md) →
