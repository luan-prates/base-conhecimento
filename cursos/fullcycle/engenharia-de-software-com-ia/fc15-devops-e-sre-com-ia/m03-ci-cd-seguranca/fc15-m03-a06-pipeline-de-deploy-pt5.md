---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 6
titulo: "Pipeline de Deploy pt5"
duracao: "07:48"
status: transcrita
conteudo_id: 18524
video_id: "68debcbd-3137-4356-9499-a70899964ec8"
temas: []
---

# Pipeline de Deploy pt5

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Pipeline de Deploy pt4](../m03-ci-cd-seguranca/fc15-m03-a05-pipeline-de-deploy-pt4.md) · [Pipeline de Segurança pt1](../m03-ci-cd-seguranca/fc15-m03-a07-pipeline-de-seguranca-pt1.md) →

## Transcrição

**[00:00]** Se precisar refazer o deploy, como que a gente precisa fazer? Nós vamos aqui no cantinho, a gente tem uma parte aqui de summary, na verdade na tela anterior. Nessa tela aqui a gente tem, clica no seu workflow, aqui vai ter uma lista de workflows, você vai clicar nele e aqui você vai dar um run workflow e vai colocar aqui qual que é o workflow que você quer rodar de maneira manual. No caso aqui o deploy, se eu clicar aqui em deploy ele vai rodar. Toda a minha parte de deploy de novo em cada um daqueles steps que a gente rodou anteriormente. Só que esse deploy é um job só para rodar todas as etapas. Lá a gente separou em três jobs, que foi o test, o build e por último o deploy.

**[00:45]** Se a gente rodar aqui é um job só que vai fazer todas as etapas no mesmo job. Poderia separar também, se fosse o caso. A gente tem aqui dentro do nosso Merge a parte de Destroy também. Se a gente vier aqui, podemos fazer também o Destroy do nosso ambiente. Mas antes de fazer o Destroy do ambiente, aqui você pode selecionar em qual branch você vai rodar. Se você quiser, por exemplo, rodar um Action lá na branch XPTO aqui, você pode também rodar em outras branches, não necessariamente só na main. Porque ele vai usar os arquivos daquela branch como base para fazer o deploy para você. Então, feito o deploy, a gente pode vir aqui dentro do nosso Kubernetes.

**[01:33]** Vou mostrar para vocês aqui uma outra ferramenta também, que eu não listei lá no começo, que é uma ferramenta para a gente conseguir administrar o nosso Kubernetes. Então, vocês podem usar essa ferramenta, é bem simples de instalar, pode pesquisar na web. Mostrar pra vocês aqui o que que é. Ó, dá um Google aqui, K9S, que basicamente é um Manager Kubernetes aqui, que é uma interfacezinha mais amigável pra gente usar o Kubernetes, tá? Então, é uma interface bem amigável, posso soltar o vídeo aqui, eu vou falar um pouco dela aqui já já, que vocês conseguem administrar o seu Kubernetes de maneira mais simples. Então, só vocês instalar que você consegue usar essa CLI aqui do K9S, ok? Então vamos aqui dentro do nosso cluster do Kubernetes, dá um K9S, ele automaticamente vai abrir o seu cluster, e aqui a gente já tem, vamos colocar aqui os namespaces, a gente tem aqui os namespaces que a gente tem, nosso namespace é o demo-apple-mba, se você clicar dois pontos, você pode selecionar qual que é o objeto Kubernetes que você quer usar, que você quer ver, na verdade. Então, por exemplo, dois pontos, pod, a gente vai conseguir ver todos os pods, a gente consegue ver aqui que o...

**[02:47]** App API está ligado e está aqui com o Health Check fazendo bonitinho. Então, a gente consegue ver que ele está de pé. O segundo pod dele também está de pé aqui. O Postgres também, se a gente entrar, ele está aqui listando e funcionando bonitinho. Legal. O Heads também está aqui, legal. Funcionando bacana. A gente pode vir aqui em Services, por exemplo. Service. Dois pontos. Service. Você consegue ver todos os serviços que foram criados, ok? ConfigMap, mesma coisa, a gente consegue ver os serviços que são criados, por exemplo, AppConfig, aqui a gente tem todas as variáveis de ambiente que a gente está usando dentro do nosso projeto, ok? E a gente tem também aqui os Deploys, que aqui é o Deploy do nosso FAPI. E o StatefulSet, que é o deploy das nossas duas aplicações.

**[03:43]** Posting dos SQL e o Heads aqui. Voltando para o pod, a gente consegue ver que está tudo de pé. Podem usar o K9S, é bem bacana, é bem mais simples. Se vocês preferirem também, podemos usar também o kubectl. kubectl get pods -n, que é o namespace, que agora eu esqueci. Vamos lá, deixa eu get ns, opa, esqueci qual que é o código get namespace que é o ns que é a abreviação de namespace, nosso namespace é esse demo app mba, então aí a gente pode pegar o nosso namespace aqui agora e vamos dar um kubectl get pod -n de namespace, colar, o nosso namespace, esqueci do L aqui.

**[04:42]** Foi. Temos aqui nossos apps. Se vocês quiserem também usar o kubectl, fiquem à vontade para usar qualquer um dos dois aí, tá bom? Dando zoom aqui para vocês conseguirem ver melhor. Então aqui a gente tem a idade do pod e assim por diante. Vamos voltar lá para o K9S para a gente ver quando a gente rodar o Destroy, esses caras aqui morrendo, tá? Então vamos aqui dentro do nosso... Do nosso deploy app API. Vamos rodar um workflow. Run workflow. Vamos rodar aqui um destroy. Beleza? Dá um run workflow. Ele vai subir todo o workflow. Porém, ele vai rodar só o destroy aqui. Está esperando aqui. Ele fez aqui erro server. Deu alguns problemas aqui de erro.

**[05:32]** Porém, ele já matou todos os jobs aqui. Se a gente voltar aqui no Kubernetes, a gente não tem mais nenhum cara aqui. Não temos services também. Então sumiu, não temos config map, tá vendo? O config map continuou, na verdade, ele não destruiu. Temos o config map, né? Mas a gente tem aqui, por exemplo, StatefulSet, não temos mais nenhum, não temos mais nenhum deploy, nem nada. Então aquele comando, ele matou totalmente nosso ambiente aqui, tá? Novamente, aqui nosso ambiente, nós temos somente essa aplicação. Então você pode rodar um destroy em tudo. Mas, no caso, se você estiver em um ambiente com mais aplicações, sempre tenha algum job de purge para você tirar aquilo.

**[06:20]** Ou até um job de rollback, que você guarda a imagem anterior. A gente tem aqui a imagem 11, né? Se vocês guardarem a imagem anterior, a imagem 10, vocês conseguem fazer o rollback para a imagem anterior. E é possível a gente programar isso tudo dentro aqui do Kubernetes Jobs. Do Kubernetes Jobs não, gente. Desculpa. Dentro do... Fui longe agora. Dentro do workflow lá do GitHub, ok? Da parte de Actions. Fechou? Então a gente conseguiu fazer todo o deploy aí da nossa aplicação de maneira automatizada. Fizemos um push para dentro de um repositório do Git, onde a gente consegue versionar, ter todas as etapas ali do que foi feito no programa, de melhorias, etc.

**[07:07]** Conseguimos fazer backup, conseguimos fazer build, conseguimos fazer tudo dentro do workflow de deploy. Então, basicamente, essa é a função da pipeline para ajudar a gente no nosso dia a dia com o CI e CD. Próxima etapa da agora, a gente vai falar um pouco da pipeline de segurança. Vou encerrar esse vídeo com essa parte de pipeline, e volto em seguida para a gente falar um pouco da etapa de pipeline de segurança, que a gente vai adicionar alguns jobs de segurança antes de fazer o deploy de fato. Fechou? Valeu, galera. Um abraço.

---

← [Pipeline de Deploy pt4](../m03-ci-cd-seguranca/fc15-m03-a05-pipeline-de-deploy-pt4.md) · [Pipeline de Segurança pt1](../m03-ci-cd-seguranca/fc15-m03-a07-pipeline-de-seguranca-pt1.md) →
