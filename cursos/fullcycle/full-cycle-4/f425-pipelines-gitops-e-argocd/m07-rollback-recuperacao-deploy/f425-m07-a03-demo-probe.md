---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Rollback Recuperação Deploy"
aula: 3
titulo: "Demo Probe"
duracao: "03:14"
status: transcrita
conteudo_id: 18975
video_id: "06a048a8-fa5e-49c4-8c95-4fe280281c2c"
temas: []
---

# Demo Probe

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Rollback Recuperação Deploy](f425-m07-rollback-recuperacao-deploy.md)

← [Demo Probe](../m07-rollback-recuperacao-deploy/f425-m07-a02-demo-probe.md) · [Conceito Revert](../m07-rollback-recuperacao-deploy/f425-m07-a04-conceito-revert.md) →

## Transcrição

**[00:00]** Eu pausei o vídeo aqui, porque ele não estava ficando healthy, porque ele demorou um pouquinho aqui para fazer o deploy, mas aqui, olha que interessante, ele fez a verificação, depois que ele estava tudo ok, aí sim ele desligou todas as pods que estavam aqui desse lado. Então, mesmo a gente subindo uma versão estável da nossa aplicação, porque a gente ainda não modificou nada do nosso arquivo, a gente não colocou uma versão ruim, mas mesmo assim, enquanto a nossa versão saudável, a nossa nova versão não estava 100% estável aqui e garantindo que as três pods estão executando ok, ele não desativou a versão anterior. Ou seja, ele garantiu que enquanto essa pod, esse pod aqui com as novas versões não estivesse atualizado, e 100% funcionando, ele não permitia, ele não desligava a versão antiga, garantindo assim a saúde da nossa aplicação e a disponibilidade para os usuários da nossa aplicação. Ou seja, mesmo sem a gente precisar modificar aqui, colocando uma versão ruim, a gente já viu na prática o benefício da utilização do probe.

**[01:24]** Agora a gente vai voltar para os slides e a gente vai ver... é um outro o nosso próximo conceito, né e agora que a gente já comprovou, né, a utilização do probes, viu na prática como que ele consegue ser benéfico para o uso da nossa aplicação, a gente vai para o próximo tópico, vem do Robert, né, e agora que a gente mesmo subindo uma versão saudável, a gente viu que a nossa aplicação ela não para de verificar e não desliga as pods da versão anterior, enquanto a da nova versão não está 100% saudável, isso garante a consistência do nosso ambiente. Ou seja, mesmo que essa daqui esteja subindo sem erro, e por algum motivo o servidor ficou lento, ou ele não conseguiu instanciar, ou demorou para instanciar aqui as nossas pods, ligar, instanciar, deixar...

**[02:25]** saudável essas versões, ele não desativa a versão anterior, então mesmo a gente colocando essa versão boa, 100% a gente pode ver na prática o benefício do probes funcionando aqui, então ele validou, não permitiu que essa nova versão estivesse defeituosa, gerando assim problemas para a gente em produção, e depois que ele conseguiu garantir que tava tudo ok, tudo saudável, estando aqui com o nosso app status, aqui como health, aí sim, ele desativou as portas antigas. Bom, aqui foi um exemplo muito legal que a gente pôde ver na prática o benefício do probes. Agora, vamos avançar e passar para o nosso próximo conceito.

---

← [Demo Probe](../m07-rollback-recuperacao-deploy/f425-m07-a02-demo-probe.md) · [Conceito Revert](../m07-rollback-recuperacao-deploy/f425-m07-a04-conceito-revert.md) →
