---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Rollback Recuperação Deploy"
aula: 4
titulo: "Conceito Revert"
duracao: "08:11"
status: transcrita
conteudo_id: 18976
video_id: "3dfe0e1b-3b3d-48ec-bdc7-dab2b8659e5f"
temas: []
---

# Conceito Revert

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Rollback Recuperação Deploy](f425-m07-rollback-recuperacao-deploy.md)

← [Demo Probe](../m07-rollback-recuperacao-deploy/f425-m07-a03-demo-probe.md) · [Rollback](../m07-rollback-recuperacao-deploy/f425-m07-a05-rollback.md) →

## Transcrição

**[00:00]** Que legal, a gente viu que o Probes funcionou mesmo quando ele tem uma versão boa que ele está subindo. Enquanto aquela versão boa não está 100% ativa, ele não deixa o deploy ser finalizado. Isso garante que a gente não vai subir algo que vai quebrar o nosso servidor, não vai quebrar a nossa aplicação. Mas nem sempre é assim. Às vezes, realmente, a gente está com uma versão que está quebrada. E o que acontece? A gente vai deixar ela lá rodando ad infinitum? Não, a gente precisa pegar e fazer o rollback dessa versão que está com defeito. E é aqui que a gente começa a entrar realmente no ponto do que é o rollback, das formas que a gente tem para executar esse rollback. E o primeiro ponto, a gente vai... aprender a utilizar o Git Revert.

**[00:55]** E a primeira forma que a gente vai utilizar aqui para fazer o rollback é com o Git Revert. E o que é o Git Revert? Bom, ele é um novo commit que desfaz o commit ruim. Ou seja, quando a gente faz um commit, a gente está pegando uma informação e subindo para o nosso servidor. O Git Revert faz o processo parecido, só que ao invés dele pegar... Para alterações enviar para o nosso Git, ele pega o hash, aqui do lado tem um exemplo. Bom, todo o nosso commit gera um hash. Esse hash é o identificador único daquele commit que a gente está fazendo. O que a gente vai fazer com o Git Revert é pegar esse hash da última versão boa, daquela que está funcionando, e vai aplicar novamente lá dentro do nosso Git.

**[01:50]** Por que a gente faz isso? A gente usa o Git Revert porque como ele é um commit que desfaz um commit ruim, a gente está revertendo o nosso commit para uma alteração boa que funcionava no passado. Só que isso garante que ele vai registrar um histórico lá. Então, até aqui no nosso quadro do lado, quando a gente faz um Git Revert, ele também gera lá um hash, um identificador, que aquela alteração está sendo realizada. Ou seja, ele não reescreve o histórico. Pelo contrário, a gente vai olhar lá no nosso, no Git log, a gente vai ver deploy da versão 1, deploy da versão 1.2, aí um deploy que teve o defeito, e o próximo vai ser o nosso Git Revert.

**[02:45]** Ou seja, mesmo que tenha lá... um passo que tenha dado ruim, a gente vai saber qual foi o passo que deu ruim. E aqui estão alguns benefícios do Git Revert. Bom, como eu acabei de falar, ele mantém o histórico completo. Ou seja, a gente tem rastreável ali tudo o que aconteceu, todas as alterações que foram feitas. E muitas vezes, ele pode ter até um Git Revert de algumas versões passadas. Porque como a gente pode pegar o hash e aplicar... a gente pode até aplicar uma versão saudável, muito antiga, que não deveria ter sido aplicada. Então, se isso acontece, a gente tem um histórico de qual versão foi aplicada para corrigir o problema. O segundo ponto é o auditável. Ou seja, como a gente mantém o histórico, então a gente vai saber qual foi a versão que quebrou.

**[03:39]** E também a versão que fez o revert. Outro benefício... É que ele funciona com o AutoSync ligado. Como é um commit, lembra que eu falei que todo commit atualiza, quando o commit é realizado dentro do nosso repositório de configuração, o nosso Argo CD que está olhando para esse repositório, que está analisando as modificações que acontecem nele, então ele viu que teve uma alteração, pega essa alteração e aplica ela no servidor. Ou seja, garantindo... Que as alterações de correções da nossa quebra vão ser aplicadas dentro do nosso cluster.

**[04:26]** Viu que a gente subiu uma versão que está quebrada e faz um revert de uma versão que não deveria ser feita? A gente pode reverter esse revert. É quase um trava-línguas. Mas é isso. Ele vai fazer o revert. Então, como são comandos Git que a gente está mandando para o nosso servidor, ele vai mantendo histórico e ele vai possibilitando que a gente possa trabalhar dessa maneira. Esse é um benefício do Git. Bom, e agora a gente tem os três principais exemplos aqui de rollback que a gente vai poder fazer. Bom, a gente tem o kubectl rollout undo, que ele é rápido, mas ele aplica direto lá no servidor. Está ligado? E aqui já é um spoiler, né? Se ele está ligado e acontece uma alteração que é feita direto lá com o kubectl no nosso cluster, essa alteração vai ser sobrescrita pela versão do Git.

**[05:29]** Tem o nosso, por isso que ele não é recomendado, né? Porque como ele vai ser sobrescrito pelas informações que a gente tem dentro do Git, Praticamente não faz sentido executar esse kubectl. E outro ponto também, que é um malefício, como a gente está alterando direto lá no nosso cluster de produção, isso acaba ocasionando que a gente deixa aquele drift, ou seja, a gente acaba deixando uma versão incompatível dentro do servidor, dentro do nosso cluster, incompatível com as informações do Git. Então a gente acaba perdendo... essa sincronia, ou seja, a gente deixa de ter os nossos ambientes equalizados.

**[06:21]** Esse é o ponto. A gente perde a equalização dos nossos ambientes, porque o que vai estar no cluster está diferente do Git. Bom, o próximo é o Git Revert, que é o que a gente vai fazer agora, que é através do Git, aplicando os conceitos de GitOps. Ou seja, a gente, em vez de fazer um... Esse nosso rollback é um rollback onde a gente faz um novo commit dentro do nosso repositório, atualizando o Git. Consequentemente, quando a gente atualiza o Git, reflete aqui no Argo. O Argo sabe que teve essa atualização e aplica no nosso cluster.

**[07:07]** E o próximo conceito é o Argo CD rollback, que a gente vai falar um pouquinho mais. Mais para frente. E como que a gente vai fazer? Como que a gente vai aplicar esse nosso Git Revert? Bom, a gente vai primeiro subir uma versão ruim. Então, Vou modificar lá o nosso arquivo para que ele comece A quebrar lá a inicialização das novas pods. Depois disso, A gente vai pegar e vai fazer o Git Revert Para aquela alteração onde eu criei as nossas configurações do Probes. Por quê? Porque aquela versão foi uma versão estável, Uma versão que estava rodando muito bem. Bom, e aí depois disso, quando a gente aplicar o Git Revert, A gente vai ver lá o arco, Identificando ele e voltando o cluster sozinho, Porque o nosso auto-sync lá está ligado.

**[08:06]** Então, vamos partir para mais uma prática aqui.

---

← [Demo Probe](../m07-rollback-recuperacao-deploy/f425-m07-a03-demo-probe.md) · [Rollback](../m07-rollback-recuperacao-deploy/f425-m07-a05-rollback.md) →
