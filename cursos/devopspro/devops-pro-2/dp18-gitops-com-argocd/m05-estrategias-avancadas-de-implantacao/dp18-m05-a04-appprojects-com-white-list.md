---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Estratégias Avançadas de Implantação"
aula: 4
titulo: "AppProjects com White List"
duracao: "13:10"
status: transcrita
conteudo_id: 1122
video_id: "1ae926c1-a6d5-490a-84f9-d2ee9441a30a"
temas: []
---

# AppProjects com White List

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Estratégias Avançadas de Implantação](dp18-m05-estrategias-avancadas-de-implantacao.md)

← [AppProjects Básico](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a03-appprojects-basico.md) · [Sync Windows Introdução](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a05-sync-windows-introducao.md) →

## Transcrição

**[00:00]** Agora, vamos aprofundar mais ainda o conhecimento no App Project, trabalhando com o whitelist e o blacklist. O que são esses dois caras? O whitelist é utilizado para você liberar a criação de objetos do Kubernetes ou de outras ferramentas no seu ambiente. Quando você coloca a sua whitelist, você coloca os itens dentro dela, você está liberando as suas applications de criar objetos. Então, se você quiser que as suas applications só criem services, deployments, replicas, sets e pods, você cria essa whitelist e só vai criar isso, não vai criar mais nada. Agora, se você quiser bloquear alguns objetos, como por exemplo, volume, stateful set, por aí vai, você coloca na blacklist.

**[00:50]** Então vamos fazer aqui na prática. Eu tenho aqui o meu app project e a minha application que eu estou utilizando nesse momento. E aqui, nesse momento aqui, eu estou trabalhando com ela e ela pode criar aqui qualquer objeto. Mas vamos começar a restringir aqui o que a gente pode criar. Primeiro, eu vou fazer o seguinte. Eu vou vir aqui e eu vou deletar esse cara. Ctl, delete, menos f. Vou colocar aqui para deletar tudo. E eu vou deletar o namespace também mas por que isso Fabrício calma vou mostrar aqui o que que eu vou fazer botar aqui ns web color certo E aí o que que eu vou fazer aqui quando a gente vai liberar ou bloquear a criação de objetos eu tenho dois tipos de escopo eu tenho um escopo a nível de cluster e eu tenho o escopo a nível de namespace, objetos que eu crio e deleto, enfim, que eu manipulo a nível de cluster e a nível de namespace o namespace, propriamente dito, ele é um objeto a escopo de cluster, porque ele está no escopo do meu cluster Kubernetes.

**[02:09]** Então, se eu quiser, por exemplo, eu posso colocar aqui para que ele não crie namespaces. Quer ver? Então, eu vou botar aqui, cluster resources white list. Eu vou criar aqui a minha lista de liberações. E todo item que eu vou colocar aqui na minha lista, eu vou definir o kind. E aí eu vou botar aqui vazio, de propósito. E também vou definir aqui o grupo. O grupo de API que vai ser o que pertence aqui esse objeto. Então aqui eu estou basicamente liberando para ele criar nenhum objeto. Eu coloquei aqui o kind como vazio.

**[02:57]** E aí o que eu vou fazer? Eu vou atualizar agora esse cara. Kubectl. Apply. Menos F. E aí eu vou botar aqui o meu projeto e também menos f, o app webcaller, executo aqui, ele vai criar os dois e aí vamos ver o que vai acontecer aqui no caso ele começou aqui, só que, o que está acontecendo? olha só que legal, ele está aqui sincronizando não tá conseguindo criar porque se eu vir aqui em sincronização ele fala olha nem me Space não é permitido nesse projeto exemplo Project ou seja aqui na minha application eu falei que ele pode criar aqui o namespace caso não exista mas o app project ele não me dá essa permissão porque eu não coloquei aqui no meu resource white list se eu colocar aqui agora namespace e aplicar vamos ver o que que vai acontecer aplico aqui de novo Configurou, vamos ver aqui agora Certo? Vamos dar um refresh Aqui, ver o que vai rolar Aqui já foi O que aconteceu aqui Vamos sincronizar Vamos lá Vamos fazer o seguinte, vamos deletar aqui Vamos deletar aqui E aí a gente cria de novo Certo?

**[04:24]** Vai ficar mais rápido, vamos lá Be vamos lá beleza a lá aí ele começa a criar porque eu liberei aqui a criação do name space e aí ele faz a criação aqui do resto normalmente mas porque ele criou tudo normalmente porque eu só coloquei aqui o whitelist no meu escopo de cluster. Se eu quiser limitar os objetos a nível de namespace, eu posso também fazer isso. Eu posso, por exemplo, botar aqui namespace resource whitelist. Então você vê que eu tenho aqui A nível de cluster e a nível Também de namespace E aqui a mesma coisa, eu vou colocar os objetos Que no caso aqui Eu vou botar o Deployment Certo? Vou colocar aqui O group Como apps Certo?

**[05:23]** E aí vamos ver o que vai acontecer eu vou de novo vir aqui vou deletar esse cara vou deletar aqui os dois vou deletar aqui o namespace também opa mctl delete namespace web color e aí a gente vai criar aqui novamente e ver o que vai acontecer, deletei aqui deixei terminar, aqui no caso a gente já viu que não tem mais nada, certo ele está deletando aqui o namespace vamos lá eu vou agora fazer o seguinte vamos ver aqui como CTR get NS namespace beleza já subiu sumiu aqui o meu namespace vamos aplicar aqui de novo e aí eu criei aqui que que vai acontecer vamos lá a lá ele criou aqui a minha application, está em sync, mas olha lá, ele diz que o recurso service não é permitido, e aí ele não cria, e ao mesmo tempo ele não consegue criar aqui os meus outros recursos, por quê?

**[06:38]** Porque o deployment ele consegue ser criado, ele está liberado para ser criado mas eu não tenho só o depoimento quando eu tenho eu queria que o depoimento eu tenho depoimento eu tenho réplica 7 eu tenho pode então preciso liberar esses objetos aqui também então eu vou ver aqui botar aqui o réplica 7 e vou colocar aqui também o pode certo dessa forma aqui no caso o réplica 7 ele não tá aqui no apps e aqui é o pode é que não tá aqui no no grupo de apps e também vou colocar aqui agora o serve-se certo E aí atualizo aqui vamos ver o que que vai acontecer beleza vamos lá vou fazer aqui um refresh e agora ele vai criar aqui para mim vamos ver o que que tá acontecendo ele tá dizendo que não tá não é permitido mas vamos fazer aqui o seguinte vamos deletar esse carinha aqui certo vou deletar aqui a minha application vamos lá deixa eu deletar aqui de novo kubectl delete-app beleza ok, ele está deletando aqui, agora eu vou criar de novo esse cara, vamos ver aqui se ele deletou, vamos ver aqui, ainda está criando vamos ver aqui o delete

**[08:25]** deixa eu deletar esse vou deletar aqui tudo ele deletou a application eu vou deletar aqui tudo na verdade, executar aqui kubectl delete menos f tudo, para ele deletar também aqui o project, já deletou e aí eu vou executar aqui agora como CTL apply menos f o project e também aqui a aplicação minha application executo aqui ela e criou E aí vamos ver agora o que que vai acontecer agora eu liberei todos os objetos aqui, o deployment, o replica set, o pod e o service. E aí agora, o que acontece?

**[09:12]** Ele vai sincronizar aqui, vai funcionar tudo direitinho. Vamos testar agora um outro objeto. Eu vou vir aqui e vou adicionar um outro objeto eu vou adicionar aqui no meu repositório aqui no meu repositório do projeto junto com o depoimento com o meu manifesto eu vou adicionar aqui um ingress certo o ingress ele não tá ali na minha lista mas eu vou colocar aqui ó de qualquer forma vou adicionar aqui vamos ver qual vai ser o comportamento eu vou ver aqui vou adicionar eu vou deixar o ingress aí embaixo mas não precisa reparar nada aqui é só para realmente ver a criação ou não do objeto então vou colocar aqui Ingress, adiciono aqui, beleza, commit and push.

**[10:06]** E aí coloco aqui, vou fazer o refresh e vamos ver o que vai acontecer. Olha só, aqui o Ingress não é criado. Por quê? Porque eu coloquei aqui, ele não está na minha whitelist, ele não tá na minha lista de liberação o que eu posso fazer aqui também né o que eu posso inverter aqui também é fazer o seguinte é vir aqui ó colocar para permitir tudo permitir tudo Opa permite tudo aqui? Ou não colocar nada. Posso tirar também esse namespace resource white list. Certo? Poderia fazer isso. Na verdade eu vou até fazer isso. Eu vou colocar aqui.

**[10:54]** Certo? E aí eu vou aplicar de novo. Vamos ver o que vai acontecer. Se eu der um apply. Olha lá. Ele configurou. um apply, olha lá, ele configurou, se eu der um refresh Se eu der um refresh aqui. aqui, ele vai começar agora a criar aqui o meu recurso no caso aqui mudei, ah, deixa eu deletar aqui novamente deletar aqui o meu app, certo? beleza, ele vai começar aqui a deletar, já deletou se eu der um Apply aqui novamente, aí ele agora vai criar tudo. Por quê? Porque está liberado aqui qualquer objeto. Porque eu tirei lá o whitelist. Mas eu posso, ao invés de utilizar também aqui o whitelist, colocar um blacklist.

**[11:43]** Dessa forma aqui. Onde eu venho aqui e coloco nem me Space nem Opa nem me Space é resource black Opa blacklist E aí eu venho aqui, deixa eu só copiar essa estrutura aqui inicial. E aí eu coloco o kind, insiro aqui o ingress. E aqui o grupo eu boto networking.k8s.io, certo? E aí aplico aqui. Dou um Apply. Certo? Ele já configurou aqui. Se eu der um Refresh.

**[12:30]** Vamos ver aqui. Olha lá. Ele já bloqueou aqui o Ingress. Ele já não gerencia mais o Ingress. Então eu posso gerenciar os recursos que podem ser criados. Os objetos que podem ser criados nas minhas applications, utilizando o whitelist e o blacklist a nível de escopo de cluster ou a escopo de namespace então agora, pega as suas aplicações e faz esse teste cria um app project, coloca lá um whitelist, um blacklist e faz o teste vê ele se comportando, colocando volume, stateful set e por aí vai. Faz esse teste aí.

---

← [AppProjects Básico](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a03-appprojects-basico.md) · [Sync Windows Introdução](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a05-sync-windows-introducao.md) →
