---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Falando sobre Segurança"
aula: 7
titulo: "Criando Roles"
duracao: "21:12"
status: transcrita
conteudo_id: 156
video_id: "53d1f61a-6ed9-4bcf-a265-bd8a67d1880a"
temas: []
---

# Criando Roles

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Falando sobre Segurança](dp15-m20-falando-sobre-seguranca.md)

← [Service Account Exemplo](../m20-falando-sobre-seguranca/dp15-m20-a06-service-account-exemplo.md) · [Introduçao](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a01-introducao.md) →

## Transcrição

**[00:00]** Então agora vamos criar o service account, vou criar aqui mais um arquivo service account.yaml e vou criar o meu service account para começar a vincular ele a esse deploy API version v1. Opa! v1. Kind. Service. Account. Metadata. Name. User.

**[00:47]** Dashboard. Beleza. Criei aqui. Já vou aplicar. Kubectl. Apply. F. Service Account. Beleza. Clear. service account beleza clear vou agora rodar o meu deployment já com o service account pra colocar aqui service account user deixa eu pegar aqui o nome get pode ctr describe pod está lá aqui ó já está com o meu usuário novo está usando o user dashboard e se eu quiser testar lá novamente ctr get service beleza vamos dar uma olhada sobre aqui tá lá de boa abriu agora ainda sem permissão

**[02:40]** vamos voltar aqui é sem problema porque agora eu tenho que criar o meu permissionamento e para criar o permissionamento para fazer com que ele tenha acesso eu vou criar um role vou criar uma role para poder criar as regras de acesso que eu quero liberar o meu o meu certo acalme colocar aqui API version rbac.authorization.k8s.io.v1 .io barra v1 kind role e aqui então minha role colocar metadata dash dashboard reader. Isso aqui é a minha role. Vou colocar o name aqui, beleza, e vou colocar as minhas roles. No caso aqui, eu não tenho o spec, ou seja, eu já vou direto para as minhas roles.

**[04:28]** eu já vou direto para minhas rules. E a estrutura de regras eu sempre coloco o que? O meu API Group, que é o grupo, como eu falei lá atrás, que é o grupo de APIs que eu vou utilizar para acessar algum recurso ou para criar algum objeto. Lembrando, eu posso descobrir qual é o API Group executando aqui o kubectl API resources ele vai estar para mim o meu objeto e o meu API Group aqui do lado no caso quando não tem nada é o v1 eu não coloco nada aqui eu vou dar o permissionamento bem granular aqui eu quero colocar só realmente o que ele precisa então pra isso eu vou criar um a um aqui certinho primeira coisa vou criar aqui então api groups fazer aqui de dois diferentes a gente vê aqui dá o permissionamento acessa lá ver se está ok para ver esse permissionamento evoluindo colocar aqui ó no caso o api group não tem nada porque eu vou primeiro dar o permissionamento o pod o pod eu não coloco nada aqui no API group, então, beleza, vou colocar agora o resource deixa eu acertar aqui, e eu vou colocar aqui, pods beleza colocar aqui pode beleza e agora eu vou colocar os verbos no

**[06:10]** vamo eu coloco qual é o tipo de pernicionamento que eu vou ter nesse pode aqui no caso aqui não pode mais em relação ao objeto de ressurce que eu tô colocando aqui eu posso ter o per permissionamento, posso ter o verbo create, eu posso ter o get, que eu vou pegar individualmente aquele recurso, aquele objeto. Eu tenho um list para poder fazer a listagem desses objetos no Kubernetes. Eu posso colocar um watch para poder observar esse cara individualmente eu posso colocar um update onde eu posso alterar as características desse objeto posso botar create para criar um objeto novo se eu quiser criar um pode posso colocar um delete para poder deletar esse objeto e por aí vai então posso colocar por exemplo que aqui eu tenho o permissionamento para fazer get para o instalo para obter um objeto individualmente posso colocar para listar um objeto eu tenho eu posso estar esses objetos aqui de pode e eu posso também fazer um lote eu quero também ser capaz de cá observando ali esses e o meu pode observar e um objeto pode então aqui são os níveis de perfeccionamento que eu preciso nesse caso aqui se eu colocar o create eu posso colocar aqui create posso mas o dashboard vai criar um objeto não esse aqui não então refinar aqui botar uma granularidade bem fina para que eu tenho aí

**[07:56]** assertividade e não coloque acessos desnecessários que poderiam acabar criando uma falha de segurança. Então, eu vou colocar esse cara aqui dessa forma. Está bom assim, não preciso mais que isso. E eu vou executar esse permissionamento. kubectl apply f role. Beleza. Veja aqui. kubectl get role. Olha lá. Tem minha role aqui criada.

**[08:42]** De boa. Agora que eu tenho a role criada, eu tenho que criar o role bind. O role bind vai criar a ligação entre o meu service account e essa role que eu acabei de criar. Então, vamos fazer isso agora, criar o meu role bind. Para isso, eu vou colocar aqui embaixo mesmo, tá? mesmo não vou criar outro arquivo vou criar ele aqui mesmo eu vou criar outro manifesto rbac.authorization.k8s.io barra v1 vou colocar aqui o kind eu coloco o holy binding e agora eu vou colocar o que eu vou linkar no caso eu tô linkando um service account podem ter caso se você vai linkar um user pode colocar um grupo tem aí algumas opções, mas aqui no caso vou utilizar um que a gente está trabalhando com o colocar aqui o nome dele, no caso deixa eu pegar o aqui o nome beleza, coloco aqui o namespace, namespace é o default, porque isso?

**[10:30]** porque eu estou no namespace default, beleza, coloquei aqui role que eu vou dar permissionamento. O kind aqui vai ser role. Ah, faltou aqui também metadata. Eu fui direto no... Faltando coisa aqui em cima dashboard reader bind, eu tenho que colocar aqui também os os subjetos e aí sim é onde eu listo cada um que eu vou utilizar para declarar e aqui agora eu coloco o name dashboard leader rbac.authorization.k8s.eu então aqui eu tô criando o meu bind com a minha role tinha faltado aqui né o subject e o metadata mas não tem problema já já coloquei aqui aqui o subject é para colocar

**[12:41]** exatamente o que que eu vou vincular no caso aqui eu estou utilizando o service account mas como falei pode ser um usuário pode ser um grupo service account tem aí mais algumas opções e aqui as roles que eu estou referenciando que no caso é o dashboard reader eu coloco aqui o namespace também no cfs account o api group e agora eu vou aplicar esse cara ctrl apply zf hold aplico eu já tinha aplicado o dashboard reader e agora ele criou aqui o reader bind vamos testar agora aplicação pods e olha lá listou o meu pod que ele está listando ele mesmo né no caso tem aqui listando certinho numa boa se eu for agora em services putz, não está funcionando em deployment também não está funcionando, por quê?

**[13:50]** porque eu só dei permissionamento para ele acessar aqui só dei permissão para ele acessar o pod vamos voltar aqui agora e mudar esse cara vou colocar aqui podses junto com os podes eu vou colocar também para ele ter acesso aos services então vem aqui services beleza também vou adicionar logo o permissionamento para o deployment, mas o deployment está em outro API Group. Vou colocar aqui, o Ctl API Resources e procurar pelo deployment.

**[14:41]** Cadê o deployment? Está aqui, ó Ele tá em apps Então tem que colocar um API group aqui diferente Colocar aqui Deixa eu copiar Aqui de cima No caso Eu vou tirar esse cara aqui E vou colocar No caso, deployment E aqui vai ser o apps então aqui vai funcionar agora porque eu já tenho todo o permissionamento necessário vou limpar aqui substr apply f call olha lá, mudou aqui agora eu vou lá conferir eu consigo listar todos numa boa um ponto aqui é que eu tenho um permissionamento para acessar a nível do meu namespace.

**[15:45]** Eu só consigo listar o que está no meu default. Quer ver? Se eu colocar aqui, ns kubesystem, ele vai dar erro. Porque eu não tenho acesso ao namespace kubesystem. Eu não tenho as permissões também no Cubicista. E se eu colocar aqui default, que é o que eu tenho acesso, funciona de novo. Então, nesse caso aqui no meu dashboard, eu quero ter permissionamento a nível de cluster. Eu quero acessar tudo que está no cluster todos os objetos que estão no cluster e isso o role não faz o role não vai me dar esse permissionamento para trabalhar com esse permissionamento a nível de cluster eu preciso utilizar o cluster role e o cluster role bind então aqui eu tenho que mudar mas é muito simples a mudança é simplesmente colocar um cluster aqui na frente tá mas primeiro eu vou deletar esses caras kubectl delete role para não ficar aqui um permissionamento em relação a role ah não salvei aqui, espera ai this server does not have resource type ah o que eu fiz aqui ah Ah, faz certo, dá certo. Beleza. Tá, agora o que eu vou fazer, vou vir aqui, cluster, e vou executar esse cara publicctl apply

**[17:52]** f what happened here o que que houve aqui? ah, vou colocar aqui também ah beleza, se eu quiser listar, CTL get cluster role e aí mostra todas as cluster roles que eu tenho meu sistema então aqui ó eu tenho system controller cada um deles é um agrupamento de permissões aqui no caso system controller endpoint controller que é para os controladores de endpoint, para o controlador de replica set, para o replication, todos eles aqui agrupados por cluster role. E eu tenho aqui também o Kubernetes dashboard, que é o do dashboard e tem aqui o dashboard header que é o que eu criei agora.

**[19:08]** Agora vamos dar uma olhada lá na aplicação. Beleza, aqui está funcionando de boa E no agora eu tenho acesso também aos objetos do namespace cubisystem. No caso aqui eu tenho acesso agora a todos os namespaces deixa eu fazer aqui um teste aqui, kubectl get namespace aqui ó tem no kubesystem, kubedashboard por exemplo, vamos ver aqui vou dar aqui a mesma coisa eu tenho acesso aos objetos do meu cluster como um todo vou colocar aqui kubernetes dashboard, olha lá tenho acesso a todos eles.

**[20:46]** Então é assim que funciona o permissionamento utilizando o RBAC no Kubernetes. Lembrando, coloca o mínimo possível de permissionamento. Porque se alguém invade uma aplicação sua, acessa o seu pod e consegue essas chaves, dá para fazer aí um estrago violento no seu cluster Kubernetes.

---

← [Service Account Exemplo](../m20-falando-sobre-seguranca/dp15-m20-a06-service-account-exemplo.md) · [Introduçao](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a01-introducao.md) →
