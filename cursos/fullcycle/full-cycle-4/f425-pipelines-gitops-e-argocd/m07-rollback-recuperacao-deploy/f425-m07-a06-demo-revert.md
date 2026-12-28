---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Rollback Recuperação Deploy"
aula: 6
titulo: "Demo Revert"
duracao: "05:16"
status: transcrita
conteudo_id: 18978
video_id: "021d6df0-662b-4d09-b7b0-2db14680928a"
temas: []
---

# Demo Revert

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Rollback Recuperação Deploy](f425-m07-rollback-recuperacao-deploy.md)

← [Rollback](../m07-rollback-recuperacao-deploy/f425-m07-a05-rollback.md) · [Conceitos Rollback](../m07-rollback-recuperacao-deploy/f425-m07-a07-conceitos-rollback.md) →

## Transcrição

**[00:00]** Bom, e agora a gente vai vir na parte prática aqui do nosso Git Revert. Então aqui está a nossa pod, né? Que está sendo executada com sucesso. Eu vou vir aqui e vou alterar a nossa versão da nossa imagem. Com isso, como a gente alterou a versão da nossa imagem, colocando lá, só mudando uma letra, ele vai estar buscando uma imagem que não existe lá no nosso Docker Hub. Logo... não vai subir a nossa aplicação e vai acabar quebrando ela, então aqui eu vou dar um git add ponto e um git commit menos m e colocar um comentário: quebrando a app. Vou dar um git push aqui, um git pull pra garantir que o que tá no servidor é o que tá na nossa máquina, e dar um clear e agora eu vou dar um refresh aqui na nossa ferramenta do Argo CD pra ele fazer a verificação lá.

**[01:10]** Aí, ó. Ele buscou a sincronia. Viu que a gente quebrou aqui a app. Colocou, né? Puxou lá o último comentário do último commit que a gente fez. Deu aqui o comando out of sync, ou seja, que ele não tá sincronizado com o nosso cluster. E aqui, subiu as informações quebradas. Bom, e como que a gente faz pra aplicar o nosso revert, né? Então a gente vai vir aqui, vai dar um git, para a gente saber qual foi o hash do nosso commit, então eu vou dar um git log, menos menos o online. Aqui, então, ele traz todas as versões que a gente já mexeu, todos os commits que a gente já criou. No nosso caso, esse é o commit que está quebrando a nossa app, ou seja, eu tenho que reverter esse commit.

**[02:08]** O commit que acabou quebrando. Ou seja, como eu vou reverter, eu vou tirar esse commit. Só que quando eu faço esse revert, eu volto para a versão estável da app. Porém, ao invés de eu apagar essa linha aqui, eu vou gerar uma nova com a informação do revert. Então aqui eu vou fazer um git revert. E o nosso hash. Vou dar um enter. Ele mostra aqui o que está sendo alterado. Então aqui eu vou dar só uma informação: Q. E ele reverteu aqui o nosso valor.

**[02:55]** Só que esse valor que ele reverteu, ele reverteu aqui localmente. Então eu preciso pegar e enviar esses dados aqui. Your branch is ahead by one commit. Ou seja... Ele reverteu o valor, fez o commit e agora eu preciso fazer esse push para enviar lá para o nosso servidor Git de novo. Então, aqui as apps estão quebradas, né? Então, ele vai dar um refresh aqui. Ele estava syncado, está com o status ok, ou seja, é a mesma versão, só que a nossa app não está healthy, porque ela está quebrando. Bom, agora ela está syncando de novo.

**[03:43]** Tá fazendo a sincronização lá com o nosso repositório grid. Tá aqui, ó. Revertendo, quebrando a app. E aqui, ó. Ela voltou aqui para a versão estável. Ou seja, a gente já aprendeu a nossa primeira forma de rollback. Ou seja, quando o nosso arquivo aqui... Quando a gente implanta uma versão ruim que prejudica... A execução das nossas pods. Essa é a primeira forma. Da gente fazer o rollback. Retornando a uma versão estável. E se a gente vem aqui no nosso. Nosso log. No git.

**[04:33]** Log. Menos menos. One line. Aqui no nosso histórico. A gente tem a versão estável. Tem o commit da gente quebrando a app, ou seja, a gente mantém o histórico aqui de tudo que foi feito, que foram todos os testes que eu fiz. Então, cada vez que eu fiz o revert, comitei, ele gerou aqui o histórico das alterações que a gente fez dentro do nosso repositório. Bom, e assim a gente conclui a parte prática de como funciona o git revert. Agora a gente vai aprender o próximo estilo de rollback.

---

← [Rollback](../m07-rollback-recuperacao-deploy/f425-m07-a05-rollback.md) · [Conceitos Rollback](../m07-rollback-recuperacao-deploy/f425-m07-a07-conceitos-rollback.md) →
