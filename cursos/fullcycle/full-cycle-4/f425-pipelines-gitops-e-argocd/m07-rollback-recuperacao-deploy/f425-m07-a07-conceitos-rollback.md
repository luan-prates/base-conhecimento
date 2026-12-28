---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Rollback Recuperação Deploy"
aula: 7
titulo: "Conceitos Rollback"
duracao: "02:15"
status: transcrita
conteudo_id: 18980
video_id: "5dea8e49-2293-4224-b0de-c631726e0e2c"
temas: []
---

# Conceitos Rollback

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Rollback Recuperação Deploy](f425-m07-rollback-recuperacao-deploy.md)

← [Demo Revert](../m07-rollback-recuperacao-deploy/f425-m07-a06-demo-revert.md)

## Transcrição

**[00:00]** E agora que a gente já viu como é a estrutura do nosso arquivo, a gente vai agora entender como é feita a análise para ele saber se a app está apta a receber os dados, o acesso na aplicação ou não. E isso é feito através do análise template. Ele utiliza e ele é setado através de métricas, ou seja, ele usa métricas para saber se a nossa app está estável. Ou seja, ele busca taxa de sucesso através das ferramentas de observabilidade, como, por exemplo, o Prometheus. E aí, o que ele entende? A gente coloca lá os parâmetros que a gente quer colocar, ou seja, a gente pede para ele, se a taxa de sucesso está maior ou igual a 95%, então pode promover esse rollout.

**[00:54]** Se não, aborta esse rollout. Esse deploy da nossa aplicação, essa mudança para a nova pod e retorna para estável. Então, quando a gente não tem métrica, então a gente vai gerenciar isso como? Através do sucesso do nosso probe, ou seja, a gente vai adaptar as configurações que a gente já tem para validar se ela está apta para receber o nosso fluxo e aplicar assim, seguir com o deploy. Da nossa atualização do nosso pacote. E como isso vai funcionar? Como que a gente vai fazer isso? Bom, a gente vai dar um comando lá no nosso servidor, no kubectl, então a gente vai aplicar o nosso rollout e a gente vai ver que ele não vai responder, porque a gente vai aplicar, a gente vai setar uma versão ruim, ou seja, a gente vai ver isso aqui lá no nosso terminal.

**[01:55]** Como ele vai funcionar, ou seja, ele não vai ficar pronto para receber o tráfego, vai gerar o erro, então a gente vai pegar, vai abortar esse processo e aí a gente vai ver ele retornando para a versão estável. E agora vamos para a nossa última parte prática.

---

← [Demo Revert](../m07-rollback-recuperacao-deploy/f425-m07-a06-demo-revert.md)
