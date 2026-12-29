---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Estratégias Avançadas de Implantação"
aula: 5
titulo: "Sync Windows Introdução"
duracao: "02:49"
status: transcrita
conteudo_id: 1123
video_id: "31ead581-15c3-4196-ae19-029fa9e4a1ab"
temas: []
---

# Sync Windows Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Estratégias Avançadas de Implantação](dp18-m05-estrategias-avancadas-de-implantacao.md)

← [AppProjects com White List](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a04-appprojects-com-white-list.md) · [Sync Windows - Prática](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a06-sync-windows-pratica.md) →

## Transcrição

**[00:00]** Bom, legal. Então até aqui a gente aprendeu diversos recursos diferentes do App Project. Só para a gente revisar aqui o que vimos até agora, você viu aqui como liberar ou bloquear repositórios, como liberar ou bloquear também destinos das suas aplicações, clusters, kubernetes e namespaces, e também como liberar ou bloquear a criação de objetos pelas applications, namespaces, deployment e por aí vai. atualização no meu repositório quando eu vou alterar alguma característica ali na minha aplicação essa alteração ela vai ser aplicada no Argo CD praticamente de forma imediata quando eu altero lá no repositório eu vou ter ali o período de intervalo entre a verificação do Argo CD e o repositório, que por padrão é 3 minutos, ou eu posso alterar e botar o webhook também para fazer imediatamente, mas podem ter cenários que eu fazer a sincronização ou eu atualizar a minha aplicação não seja o ideal por quê? Porque o meu usuário pode estar em um período, em um horário do dia, ou em um dia do mês, que é um período crítico, como por exemplo, um sistema de folha de pagamento.

**[01:33]** Fazer a alteração, fazer o deploy de uma nova versão no dia 5, que normalmente é o dia de pagamento, ou em um horário específico do expediente, não seja o ideal. E aí, essa atualização tem que ser bloqueada. Ela não pode acontecer naquele momento e eu vou fazer aquilo em outro horário. E é aí que entra o recurso do Argo CD chamado Sync Windows, ou seja, janela de sincronização, chamado Sync Windows, ou seja, janela de sincronização, onde eu consigo especificar períodos do meu dia, do meu mês, do meu ano, onde eu vou permitir ou bloquear as atualizações, as sincronizações. E por que eu falei que é período do dia, do mês, do ano?

**[02:20]** Porque o Sync Windows trabalha com o padrão Chrome, ou seja, aquela mesma anotação que eu utilizo no crontab no Linux, que eu utilizo também no cronjob no Kubernetes, eu vou utilizar aqui também, fazendo o bloqueio ou a liberação dessa janela de sincronização. Eu posso configurar isso a nível de namespace, a nível de cluster e por aí vai. Para ficar mais claro, vamos ver na prática isso acontecendo.

---

← [AppProjects com White List](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a04-appprojects-com-white-list.md) · [Sync Windows - Prática](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a06-sync-windows-pratica.md) →
