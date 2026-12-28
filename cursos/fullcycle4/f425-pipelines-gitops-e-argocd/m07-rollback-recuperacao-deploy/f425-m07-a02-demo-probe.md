---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Rollback Recuperação Deploy"
aula: 2
titulo: "Demo Probe"
duracao: "04:01"
status: transcrita
conteudo_id: 18974
video_id: "3fd1dd92-0c0e-4fc0-b303-097ea6bbfef5"
temas: []
---

# Demo Probe

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Rollback Recuperação Deploy](f425-m07-rollback-recuperacao-deploy.md)

← [Introdução](../m07-rollback-recuperacao-deploy/f425-m07-a01-introducao.md) · [Demo Probe](../m07-rollback-recuperacao-deploy/f425-m07-a03-demo-probe.md) →

## Transcrição

**[00:00]** De novo aqui na tela da nossa IDE, do nosso terminal. Então, a gente vai adicionar aquelas nossas propriedades para fazer a verificação da saúde da nossa aplicação. E aqui é um ponto importante. A nossa verificação é feita dentro da especificação do nosso container. Ou seja, ela não é uma informação, ela fica dentro do nosso manifesto de deployment, mas ela fica dentro aqui. do nosso parâmetro containers, ou seja, quando a gente vai especificar as informações aqui que a gente tem no nosso container, a gente também vai colocar aqui as validações que a gente quer que ele faça de segurança, então aqui a gente vai colocar esse aqui, ó, tá como warning, porque eu não configurei nenhuma informação de memória.

**[00:53]** Algumas informações aqui que essa que tem de validação aqui para utilização do Kubernetes aqui dentro da minha IDE. A gente não precisa dessas configurações agora. Mas aqui o que é importante a gente garantir são essas informações aqui, o Readiness Probe e o Liveness Probe. Então, eles vão começar a fazer as validações, ele vai começar a bater aqui nessa URL aqui do Spring Actuator. Para fazer a validação da nossa aplicação. Para ver se ela está saudável. Se ela está de pé. Se ela foi inicializada bem. Para ele começar a poder receber tráfego. Então eu vou atualizar aqui.

**[01:40]** Esse arquivo. Aqui a nossa aplicação está trabalhando com 5 pods. Eu também vou alterar aqui o nosso arquivo de customização, para diminuir um pouco. Vou colocar só 3. Para não ficar muito grande aqui na nossa tela. Quando a gente for visualizar as novas, pode subir, bom aqui eu vou fazer o commit dentro do nosso, então agora eu vou fazer aqui o commit das nossas alterações lá para o nosso GitHub, git status, git add, git commit -m e aqui eu vou colocar adicionando Verificação Probe.

**[02:44]** Agora um Git Push. Bom, o nosso repo foi atualizado. E aqui a gente vai aguardar. Vou dar um refresh aqui. Para ele ver que o nosso repositório foi atualizado. Ele deu um Out of Sync. Ou seja, ele já viu que tem uma divergência no nosso cluster. Então, aqui ele começou. Aqui ele começa a aplicar a nova versão. Ou seja, ele está derrubando a antiga e está subindo uma nova. No nosso caso aqui. A gente já está subindo uma nova saudável, porque a gente, ele instanciou, ligou aqui uma pod, aí está ligando a segunda pod aqui também.

**[03:39]** Enquanto as duas pods não estão. As duas saudáveis, ele ainda mantém essas daqui de pé. Ou seja, aqui, internamente, o Argo vai balanceando e redirecionando o tráfego. Então, por enquanto, essa daqui está respondendo. Quando essa daqui for inicializada, ela vai e derruba a outra daqui.

---

← [Introdução](../m07-rollback-recuperacao-deploy/f425-m07-a01-introducao.md) · [Demo Probe](../m07-rollback-recuperacao-deploy/f425-m07-a03-demo-probe.md) →
