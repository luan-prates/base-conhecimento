---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento Multi-Cluster com Argo CD"
aula: 3
titulo: "Applications em Múltiplos Clusters"
duracao: "18:08"
status: transcrita
conteudo_id: 1139
video_id: "d561f701-856e-476e-afd2-0959dfb70375"
temas: []
---

# Applications em Múltiplos Clusters

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento Multi-Cluster com Argo CD](dp18-m08-gerenciamento-multi-cluster-com-argo-cd.md)

← [Gerenciando Clusters no Argo CD](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a02-gerenciando-clusters-no-argo-cd.md) · [Introdução](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a01-introducao.md) →

## Conteúdo

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: webcolor
  namespace: argocd
spec:
  project: default
  source:
    repoURL: https://github.com/fabricioveronez/web-color-deploy
    targetRevision: HEAD
    path: k8s
  destination:
    server: https://kubernetes.default.svc
    namespace: webcolor
  syncPolicy:
    syncOptions:
    - CreateNamespace=true
    automated:
      selfHeal: true
      prune: true
---
apiVersion: argoproj.io/v1alpha1
kind: AppProject
metadata:
  name: exemplo-project
  namespace: argocd
spec:
  description: Projeto de exemplo para gerenciar aplicações.
  sourceRepos:
    # Lista de repositórios permitidos para este projeto
    - "https://github.com/fabricioveronez/*"
  destinations:
    # Lista de destinos permitidos (clusters e namespaces)
    - namespace: "webcolor"
      server: https://kubernetes.default.svc
```

## Transcrição

**[00:00]** Bom, então agora o que a gente vai fazer aqui? Nós vamos pegar aqui esse cenário simples, que a gente já trabalhou aqui até agora em vários capítulos, pegando aqui a application rodando no próprio cluster Kubernetes, e a gente vai apontar agora para os clusters Kubernetes que a gente adicionou. Transformar nesse cenário aqui, onde o ArgoCD, esse cluster Kubernetes com o ArgoCD, ele vai ser só um cluster de gerenciamento, um cluster de infraestrutura, vamos dizer assim, para auxiliar ali na criação e gerenciamento de outros clusters, certo? Esse primeiro cenário que eu vou fazer aqui, eu vou fazer o seguinte, eu vou simular um ambiente onde eu tenho a mesma aplicação rodando em regiões diferentes.

**[00:49]** Região 1 e aqui a região 2. Certo? Então, quando eu alterar aqui o meu manifesto no Git, o que vai acontecer o argo-cd ele vai ver essa alteração vai pegar e o código vai replicar isso aqui nos dois ambientes ao mesmo tempo então eu vou alterar em um lugar e aí eu vou ter alteração replicada nesses dois ambientes Beleza então vamos lá eu aqui no caso já tenho o arquivo de manifesto que a gente está utilizando nesse momento aqui no meu Argo CD, nesse cluster Kubernetes aqui, eu vou deixar o arquivo inicial, esse arquivo que eu estou utilizando aí disponível para você e eu vou fazer até melhor eu vou criar aqui na dois arquivos eu vou criar aqui o arquivo é epicolor com o a região um certo eu vou botar aqui região 1 certo? E aqui eu vou botar região 2 opa, faz certo que dá certo região 2 simples assim, e esse aqui eu vou deixar só pra gente ter como referência, e aí aqui no caso, eu vou agora pro terminal e eu vou deletar aqui esse projeto atual ctrl delete, menos f epcolor.eaml certo deixa eu ver aqui o

**[02:33]** que que eu fiz a que que acontece provavelmente deixa eu ver aqui eu tô no contexto aqui ó faz certo dá certo eu tô no cluster no cluster Kubernetes que a gente vai fazer o deploy, então vem aqui de novo delete, ok vou deletar também aqui o project que eu estou utilizando, que vai estar disponível aí para vocês também e aí, ok, agora eu vou fazer aqui o deploy, eu vou mexer aqui no manifesto para fazer o deploy aqui dos dois eu vou aqui nesse cenário trabalhar com duas applications uma para gerenciar aqui a região e aqui outra para a região um e outra para região dois então eu vou vir aqui ó webcolor região um e aí aqui no caso eu vou botar o região 2 certo o resto aqui vai ser praticamente igual por favor isso mas eu vou simplesmente só mudar o nome aqui não tem uma forma melhor de fazer esse gerenciamento tem a gente vai ver nos próximos capítulos, mas aqui a gente vai realmente trabalhar com dois arquivos.

**[03:46]** Então, região 1, região 2, e aí aqui no caso, o que vai mudar de um para o outro é simplesmente o destino, que vai ser o cluster Kubernetes que a gente vai trabalhar. E aí, o que eu vou fazer? Eu vou pegar aqui em settings, vou vir aqui em cluster, fazer eu vou pegar aqui em séries vou vir aqui em cluster e aí eu vou copiar aqui é o server que eu vou utilizar aqui no caso um aí eu venho aqui ó um vou colocar ele aqui certo E aí eu preciso fazer alguma configuração a mais não preciso porque porque já tá configurado a gente adicionou utilizando o arco se disse aí e aí aqui beleza botei aqui agora eu vou pegar aqui cubctl apply menos f epcolor e aí eu vou aplicar aqui os dois a região um ponto e amo e o outro vai ser o região dois. E amo Opa a vai certo que dá certo né bom te amo E aí ele configurou aqui aqui que eu fiz aqui de errado a eu alterei aqui vou botar aqui o dois né que eu não coloquei o nome correto aqui ó a pai beleza vai certo que dá certo ok ela e aí E aí, agora, se eu vir aqui Applications, olha lá

**[05:28]** Eu tenho os dois rodando Só que, ele mostra aqui O destino de um é o K8S1 E o outro aqui é o K8S2 Eu posso vir aqui E vejo tudo criado Inclusive eu tenho aqui O endereço Deixa eu pegar aqui Eu tenho o IP que eu posso acessar aqui que é o IP criado lá no crosta Kubernetes aqui ó página teste E aí aqui eu posso ver aqui no outro no application dois aqui cadê a copiar aqui o endereço, e a gente vai ter aqui a aplicação também lá, o mesmo deploy nos dois clusters Kubernetes, e como eu disse, se eu quiser replicar aqui em outro cluster, eu posso adicionar aqui o cluster também, criar uma nova application e adicionar aqui o cluster também. Criar uma nova application.

**[06:25]** E adicionar ali no gerenciamento aqui do Argo CD. E aí, caso eu altere no meu repositório. Vamos fazer aqui a alteração. Eu vou vir aqui no deployment. A alteração vai ser executada nos dois ao mesmo tempo. Então, se eu quiser fazer o deploy da mesma aplicação em dois ambientes diferentes, eu posso fazer dessa forma. De novo, eu vou mostrar depois recursos mais avançados que melhoram ainda mais esse gerenciamento simultâneo quando a gente vai fazer o gerenciamento em múltiplos ambientes. Mas aqui você já consegue resolver. Se eu vou atualizar aqui os dois, e aí ele vai vir aqui e vai aplicá-la.

**[07:18]** Ele vai fazer aqui a alteração. Ele já vai fazer ali o green. Já está aqui fazendo. já tem aqui o anterior seu atualizar aqui ó a lá eu já repliquei aqui nos dois vamos lá tá atualizando aqui ainda a lá já foi E aí eu posso inclusive ver aqui no próprio cluster kubernetes. Se eu vir aqui, set context, eu consigo ver namespace. Cadê? Eu tenho aqui o webcolor criado e com tudo rodando aqui no cluster. Se eu vir aqui, kubectl get pod, ah, get pod get pod menos n web color certo?

**[08:10]** eu tenho aqui rodando o o meu web color aqui nele e no 2 também agora imagina o seguinte eu tenho um ambiente de desenvolvimento certo? e um ambiente de homologação. Então, as duas versões vão ser diferentes. Eu não vou fazer esse deploy simultâneo aqui. Então, para isso, o que eu vou ter que fazer? Eu vou criar aqui diferente. Eu vou vir aqui no repositório. Aqui, no caso, eu vou vir aqui no repositório. Aqui no caso eu vou utilizar o mesmo repositório, mas poderiam ser repositórios diferentes. Eu vou executar aqui a criação de uma outra pasta, certo?

**[09:01]** Aqui. E aí eu vou copiar e colar. E eu vou criar aqui o K8S dev e o K8S prod. Vou botar aqui homolog. Homolog. E aqui eu vou criar o K8S prod. Dessa forma aqui. E aí agora eu vou ter o K8S Proid, dessa forma aqui. E aí, agora eu vou ter dois manifestos, porque eu vou ter duas versões diferentes, vou ter duas configurações diferentes, e aqui eu vou fazer o seguinte, no meu Argo CD, eu vou alterar aqui, para ao invés de região, eu vou botar homolog e produção mas deixa eu primeiro deletar aqui esses dois cubctl delete menos F passando aqui o app color região 1 certo e aqui o 2 beleza e aí eu vou fazer o seguinte eu vou chamar esse aqui de homolog certo e aí agora o path vai ser diferente eu vou manter o repositório se você quiser colocar repositório diferente beleza e aí eu vou pegar aqui o diretório homolog para esse aqui homolog certo e esse aqui eu vou chamar de prod e aqui eu chamo também de prod, salvo aqui executo clubectl apply, menos f appcolor

**[10:42]** traço região 1, beleza e aí, vou passar aqui também o outro é picolo traço região dois e aí executo ele vai criar aqui os dois para mim só que agora são applications que vão trabalhar apontando para pastas diferentes, vão ser versões da minha aplicação diferente, se eu vir aqui vamos ver aqui está atualizando, deixa eu ver aqui o que aconteceu esse falando que ah, faz certo, dá certo provavelmente aconteceu, não fiz aqui o commit, beleza bom que a gente já vê que está dando certo.

**[11:27]** Vou botar aqui, homolog e dev. Homolog prod, sysmake com dev. Beleza. Ok, vamos lá. Vamos voltar aqui. Eu vou fazer aqui o refresh e aqui o refresh também Opa vamos lá ela já fez aqui a sincronização Então se eu pegar aqui o IP ela vamos ver se é o mesmo IP a não provavelmente são outros que eu deletei não são os mesmos Ah então beleza e manteve aqui os ips, certo? Vamos ver aqui, ó, eu tenho homolog, cadê? Tá aqui, ó, IP cento e três e aqui eu tenho o outro que é o de produção. Então, se eu quiser agora alterar a versão de um ambiente apenas, por exemplo, homolog, eu posso ver aqui, né? Em homolog e botar. E aí vamos botar aqui, versão blue homolog, dessa forma aqui.

**[12:35]** Commit push, e aí aqui eu posso fazer agora o refresh dos dois, e o que vai acontecer? Só o homolog vai ser afetado, o outro não. Ele alterou a versão. Voltou aqui para a versão anterior. Se eu vir aqui, eu estou com o blue aqui agora. Vamos ver se é esse mesmo. É isso mesmo. Está aqui com o blue e aqui eu ainda tô com o green certo? ainda tô com o green e aí, se eu vir aqui agora alterar aqui o prod também botar aqui pra blue ele vai alterar e aí eu boto aqui versão blue prod Blue, ele vai alterar e aí eu boto aqui, ó. Versão Blue Prod.

**[13:30]** Tão simples quanto isso. Vem aqui. Aí eu faço a sincronização. De novo, aqui só pra reforçar. Eu tô fazendo aqui o refresh manual, mas tem todo aquele período de 3 minutos que é padrão que você pode alterar ou você pode forçar aqui a sincronização com o Argus CD CLI ou via Webhook, você pode fazer isso aqui também olha lá, executei aqui ele vai alterar só aqui, ele já está até aqui executando se eu vir aqui agora opa, ele vai está até aqui executando se eu vir aqui agora opa, ele vai alterar aqui para o blue certo? então dessa forma eu consigo trabalhar em múltiplos clusters utilizando o Argo CD um ponto muito importante eu coloquei aqui só as applications mas eu também posso botar o gerenciamento do app project.

**[14:29]** Eu posso definir aqui os destinos que podem ser utilizados. Se eu colocar aqui, por exemplo, agora, vir aqui e botar que o project aqui é o exemplo project, o que eu tenho aqui, que eu vou disponibilizar aí para vocês também se eu pegar aqui agora e executar ao invés do a play aqui eu executar um delete vamos ver o que que vai acontecer na vou deletar aqui na para a gente ter tirar aqui na a gestão das aplicações beleza e aí eu vou executar aqui o apply de novo vamos ver o que que vai rolar se eu vir aqui agora olha só que interessante deixa eu dar um refresh aqui é o outro não teve problema deixa eu ver aqui o que houve. Aqui, exemplo project. Exemplo project.

**[15:25]** Ah, eu não salvei aqui. Faz certo que dá certo. Deixa eu aplicar aqui de novo. Vamos ver. Beleza. E aí, agora, se eu atualizar aqui. Fazer um refresh. Aqui dos dois. Vamos ver. Olha. Ele vai dar ruim. Por quê? Vamos ver aqui. Vamos ver. Ele vai dar ruim. Por quê? Vamos ver aqui. Tem algum erro aqui. Vamos lá. Deixa eu ver aqui. Aqui ele ainda não pegou a atualização. Vou fazer o seguinte. Vou deletar aqui de novo os dois. Vou aplicar. Olha lá. Bele lá beleza alterei aqui e aí vamos ver ó a lá já mudou aqui o status porque porque agora ele diz aqui ó ele não permite que eu faça o deploy aqui dessa application aqui no ambiente ela aí fala, olha e fala o app, ele não é permitido pra rodar aqui o projeto, certo? Eu não posso rodar aqui o projeto nesses dois destinos, então ele não vai funcionar, pra isso eu tenho que vir aqui em destinos opa, aqui no projeto no destino eu tenho que vir aqui em destinos. Opa, aqui no projeto.

**[16:46]** No destino, eu tenho que liberar. E aí eu posso vir aqui, colocar. Então, aqui eu posso vir aqui e adicionar os dois servidores. Não os dois clusters Kubernetes. Pego aqui. Beleza. Copio aqui. Pego aqui. Beleza. Copio aqui. Coloco aqui. Ok. Bem aqui. Certo. E aí, aqui. Beleza. Olha lá. K8S1, K8S2. Posso aplicar aqui. Deixa eu deletar aqui de novo na vou aplicar aqui ó cubctl apply menos f project ele vai aplicar eu vou dar aqui um apply a lá e vai criar novamente se eu vir aqui agora a lá ele sincroniza por quê Porque eu adicionei o App Project e eu liberei aqui o meu cluster, certo?

**[17:50]** Então é assim que você vai fazer o gerenciamento no seu ambiente multicluster. Então pega agora aqui o application, pega também o App Project e testa criando aí vários clusters no seu ambiente com o Argo CD.

---

← [Gerenciando Clusters no Argo CD](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a02-gerenciando-clusters-no-argo-cd.md) · [Introdução](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a01-introducao.md) →
