---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Rollback Recuperação Deploy"
aula: 5
titulo: "Rollback"
duracao: "10:10"
status: transcrita
conteudo_id: 18977
video_id: "ec48199b-2770-479e-83e7-a7049857c744"
temas: []
---

# Rollback

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Rollback Recuperação Deploy](f425-m07-rollback-recuperacao-deploy.md)

← [Conceito Revert](../m07-rollback-recuperacao-deploy/f425-m07-a04-conceito-revert.md) · [Demo Revert](../m07-rollback-recuperacao-deploy/f425-m07-a06-demo-revert.md) →

## Transcrição

**[00:00]** Bom, agora que a gente já fez a nossa camada de proteção, Os troubles, fizemos o nosso primeiro rollback através do Git revert, Bom, agora a gente vai falar do rollback de emergência. E como que é que esse rollback de emergência funciona? Bom, ele é uma versão rápida e prática, mas que a gente precisa ter acesso ao nosso cluster para executar esse comando. Por quê? Qual que é o... objetivo dele. Esse rollback de emergência, ele vai pegar dentro do nosso cluster, dentro do nosso servidor, uma versão estável e vai retornar para essa versão. Isso tudo através de linha de comando. Porém, essa versão anterior não vai mexer no Git.

**[00:49]** Ela usa o histórico que está dentro do nosso Argo CD. Isso pode acontecer quando a gente tem acesso ao nosso servidor e também quando o processo para o Git travou de alguma forma, não está funcionando, não está subindo, muitas vezes o Git pode sofrer uma instabilidade e a gente precisa prontamente recuperar a nossa aplicação. Ou seja, quando a nossa aplicação parou de vez, não tem como recuperar ela e a gente precisa acessar o servidor para fazer ela voltar a funcionar. Bom, e aqui um exemplo. Interessante, porque se foi a alteração do nosso Git que alterou e acabou quebrando a nossa aplicação, esse comando aqui não vai funcionar. Por quê?

**[01:46]** Porque a gente está acessando direto o servidor, ou seja, a gente está gerando uma inconsistência entre o nosso cluster e o nosso GitHub. Ou seja, quando tem essa inconsistência, O nosso Argo, como ele está setado lá com o AutoSync, ele trabalha para manter os nossos ambientes equalizados. Ou seja, tanto o nosso repositório Git, quanto o nosso cluster. Então, se a versão quebrada está dentro do Git, esse comando não funciona com o nosso AutoSync ligado. Porque sempre que a gente retornar para uma versão estável, ele vai aplicar a versão do Git com problema. E aí, se a gente desliga esse AutoSync antes de aplicar esse nosso comando, a app fica fora de sincronia, ou seja, ela fica lá com o status Out of Sync, informando que ela não sincronizou, porém, a gente fica com a app estável.

**[02:50]** Isso só é utilizado em casos extremos, quando o Git não está funcionando, a versão de correção vai demorar um pouco mais para subir e a gente precisa de alguma forma retornar para uma versão estável e aqui é um exemplo de como que o comando funciona, né? Então, primeiro a gente tem que buscar o histórico e, para buscar o histórico, a gente vai usar o comando argocd app history demo app ou seja, ele vai listar o histórico das datas e das versões que foram aplicadas. Então, ele guarda o histórico da data e as versões que foram aplicadas lá dentro do nosso cluster, né? Dentro do nosso gerenciador Argo CD. Bom, e como seria o passo a passo na sequência, né? Primeiro, a gente precisa desligar a sincronia automática.

**[03:44]** Depois a gente executa o comando de rollback através lá da nossa interface LI. A nossa app vai ficar com out of sync. pelo Git, que é um resultado esperado, porque a gente colocou uma versão no servidor antiga e diferente do que tem no Git, e depois a gente vai lá e corrige o Git, aplicando o revert e executando a sincronia de novo da nossa aplicação, onde a gente religa o AutoSync e faz com que o próprio Git envie a atualização. e o Argo aplique a versão correta, deixando o nosso ambiente totalmente equalizado. Bom, e esse passo a passo a gente está colocando aqui de uma forma informacional, porque é bom a gente saber como pode ser utilizado.

**[04:42]** Mas esses são uso extremo, porque o correto é que a gente utilize ou o Git Revert ou o próximo passo, que é... através da ferramenta Argo Rollouts. Bom, e o que é o Argo Rollouts, né? O Argo Rollouts é um controller que adiciona duas capacidades aos nossos Kubernetes para a gente poder gerenciar a forma que a gente faz o deploy das nossas aplicações, que é o Canary e o Bluegreen. Bom, e ele usa... Bom, e qual é a diferença desse processo para os anteriores que a gente viu? Bom, porque ele usa... algumas análises e vai fazendo o processo de aplicação da nova versão de forma bem faseada.

**[05:30]** Ou seja, ele primeiro aplica, depois ele verifica se a aplicação está rodando com sucesso, ele espera alguns minutos, depois ele vai, valida de novo. Esse é um bom exemplo de quando acontece, quando a gente precisa estar gerenciando a nossa aplicação e ela precisa... fazer uma verificação tardia da saúde dela. Então, por exemplo, aqui no nosso caso, que a gente está utilizando uma versão de uma aplicação Java. Bom, se eu estivesse usando alguma versão um pouco antiga da versão do Java, por exemplo, a versão 11, e fosse atualizar para a versão 21, possivelmente, poderiam ocorrer alguns problemas de consumo de memória.

**[06:21]** de utilização de bibliotecas, que às vezes a gente não consegue pegar durante o ambiente de desenvolvimento, que a gente não consegue pegar durante os testes tradicionais. Então, quando a nossa aplicação entra em produção, entra no ar, às vezes ela pode sofrer um aumento muito brusco da quantidade de usuários, ou ela pode estar sendo vítima de uma tentativa, de ataque, enfim, pode acontecer vários problemas em produção que a gente não previu antes. E o que acontece nesses casos? Bom, a aplicação até sobe, começa a executar, começa a rodar, mas por algum motivo ela cai, ela não suporta a quantidade de acessos quando sobe muito e ela precisa fazer o rollback.

**[07:13]** É aí que entra a nossa ferramenta. É por isso que a gente usa ela. É a forma... Como a gente já declarou aqui. É um rollback automático. E aqui uma frase interessante. Os probes não pegam e a gente reverte por métrica. Ou seja, quando a gente vê que a app lá não está respondendo da forma que a gente espera que seja adequada. Bom, e quais são os benefícios que a gente tem desse rollback automático? Primeiro, a nova versão vai subindo aos poucos. Ela sobe de forma gradativa. Ou seja, ela sobe uma parte. O tráfego é redirecionado para a nossa aplicação, ela aguarda alguns momentos e assim ela vai subindo de novo os próximos pods até que todo o tráfego, 100% do tráfego lá da nossa aplicação esteja na nova versão.

**[08:06]** E qual que é a diferença básica aqui dessa nossa validação para os probes que a gente fez logo no começo desse módulo? Bom, é que os probes validam pontualmente. Ou seja, se ela subiu e está ok, posteriormente ela não vai validar de novo. Ou seja, pode ser que no momento da implantação ela conseguiu subir com sucesso, mas por diversos motivos que a gente pode ter em produção, diversas casualidades, a aplicação pode vir a cair novamente. Bom, e aqui está um exemplo. de como vai ficar a configuração do nosso arquivo agora, para ele poder fazer esse rollback automático.

**[08:55]** Primeiro que a gente vai alterar, a gente vai mudar o tipo do nosso arquivo. Antes ele estava só como deployment. E agora a gente vai colocar ele, o nosso manifesto, vai ter o tipo rollout. Lá dentro, quando a gente muda esse tipo de manifesto, a gente tem algumas propriedades diferentes que a gente pode adicionar lá. E essas propriedades que a gente vai adicionar, vai ser a estratégia que a gente quer utilizar para o nosso deploy. E elas entram dentro da nossa estrutura de spec. Bom, aqui a gente colocou alguns parâmetros que a gente vai passar. Por exemplo, set weight. E aqui, dentro da nossa estratégia de deploy, a gente vai passar alguns parâmetros.

**[09:49]** ou seja, esse setWave a gente informa a porcentagem do tráfego que a gente quer ir colocando de forma faseada até chegar ao 100% e o tempo que ele vai esperar entre cada aplicação desse rollout.

---

← [Conceito Revert](../m07-rollback-recuperacao-deploy/f425-m07-a04-conceito-revert.md) · [Demo Revert](../m07-rollback-recuperacao-deploy/f425-m07-a06-demo-revert.md) →
