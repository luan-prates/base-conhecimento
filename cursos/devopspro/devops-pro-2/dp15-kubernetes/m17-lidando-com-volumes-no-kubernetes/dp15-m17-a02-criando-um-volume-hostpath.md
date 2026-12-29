---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Lidando com volumes no Kubernetes"
aula: 2
titulo: "Criando um Volume HostPath"
duracao: "14:53"
status: transcrita
conteudo_id: 130
video_id: "a6dadab6-ac37-47f6-b7f8-1113bb7f9d7e"
temas: []
---

# Criando um Volume HostPath

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Lidando com volumes no Kubernetes](dp15-m17-lidando-com-volumes-no-kubernetes.md)

← [Introdução](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a01-introducao.md) · [Utilizando volume do seu provedor de nuvem](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a03-utilizando-volume-do-seu-provedor-de-nuvem.md) →

## Transcrição

**[00:00]** Bom, temos aqui a nossa aplicação, conforme ela está evoluindo, tem aqui o Startup Probe, tem aqui os resources, tudo já como estamos fazendo. E chegou a hora de colocar um volume aqui no MongoDB para manter a persistência, para garantir que vai continuar com os dados, mesmo que o pod seja debretado. continuar com os dados mesmo que o pod seja debretado. Então vamos primeiro fazer o deploy como está da aplicação, kubectl, ah deixa eu mostrar aqui para vocês, get nodes eu estou utilizando um scaleA, certo? Vamos aqui fazer o deploy, kubectl, apply, opa,a f botar aqui na raiz é recursivo e vai lá aplicar todos esses caras de boa ctr get service a gente dá uma olhada na aplicação, aqui ó, vou abrir aqui no browser e aqui, ah, tem um barra swag, não sei não, barra swag tá aqui minha aplicação rodando fazer um post aqui pra gente testar aqui Zenfone tá aqui 999 celular

**[01:41]** vou executar aqui beleza celular vou executar aqui beleza e criou vou listar beleza aqui ó tá listando só que agora eu vou voltar aqui e vou deletar o pod do MongoDB Kubectl get pods Aqui, ó Kubectl Elite pod Deletei Kubectl Get pods Ah, ele está criando aqui Um novo pod para mim Para substituir aquele que eu deletei.

**[02:27]** Deixar ele estar rodando, já está rodando. Se eu for rodar a aplicação novamente, mas eu perdi o dado que eu tinha lá cadastrado. Por que? Porque eu não estou mapeando o volume dentro do pod. Então assim que o pod é encerrado, o que está persistido dentro do pod também vai junto. Vamos criar agora uma persistência com o MongoDB. Nesse exemplo aqui, eu vou utilizar o persistent volume do tipo hostpath. Recapitulando, o hostpath utiliza um volume mapeado do sistema de arquivo do nó do cluster Kubernetes que eu estou executando ali aquele pod vamos fazer isso agora primeiro passo criar o meu persistent volume vou criar aqui beleza tá criando aqui eu vou colocar a pvversion v1 kind persistente volume metadata coloquei aqui o name, host pv, labels, colocar uma label aqui, type local, spec, opa, aqui storage class name, manual, eu estou criando aqui aqui manualmente vou dar esse nome para o meu

**[04:10]** storage class name capacity colocar aqui a capacidade do storage de 10 gigas de 10 gigas 10 gigas o access mode vou colocar aqui como read write 11 ou seja ele só vai ser escrito e lido por um nó sem problema deixa eu inventar aqui corretamente Meu persistent volume reclaim policy Eu vou colocar como retain Lembrando que eu poderia colocar aqui, ó Como retain Poderia colocar como delete ou recycle O retain vai reter esse cara pra mim Vai reter esse volume delete ele e excluir e o recycle ele ia fazer um remount caso eu solicitasse esse persistente volume novamente beleza agora vou botar aqui o host host path que eu tô utilizando o host path e eu tenho que passar aqui o path que eu vou utilizar vou criar aqui barra volume volumes barra mongo db sem problemas vou aplicar esse cara ver aqui, pubctl apply f mongodb mongopv

**[06:03]** ctrl get pv opa pv ah lá está criado aqui o meu persistent volume agora eu tenho que criar o persistent volume claim que é o que vai solicitar o uso do meu persistent volume vou pegar aqui vou criar mongo db pvc spec vou colocar aqui o selector para poder selecionar a label que eu coloquei match label pegar lá meu pv Type local, vou colocar aqui logo.

**[07:29]** Ok, tem que bater certinho. O access mode vai ser read write 11. o storage vou colocarar aqui 5 GB por que eu coloquei 5 GB? é o que eu vou utilizar aqui no caso eu poderia colocar até 10 GB que é exatamente o que o persistent volume aqui está declarando como capacidade se eu coloco aqui 15 GB eu já não utilizaria ali o precedente volume que eu criei porque eu declarei que ele só usa 10 então ele ia ficar pendente de ter algum volume com essa característica para poder consumir poderia colocar então aqui até 10 vou colocar 5 só de boa e vou aplicar pubctl apply o pa apply f mongodb pvc, aplicar aqui, no field, ah, faltou o s aqui, novamente, faltou o s aqui também no request, sempre corto o s, agora criou, kubectl get pvc

**[09:36]** aqui ó, tá com status bound, porque ele tá ligado lá ao persistent volume se eu vier aqui em getPv ele está com status aqui com bound então já tá aqui o meu persistent volume criado e meu persistent volume claim aqui também criado bora agora no deployment que eu tenho que declarar esse volume aqui na especificação do pod e fazer um mount dele aqui no meu container então o primeiro passo vir aqui e declarar ele volumes vou colocar aqui mongodata vou colocar o tipo que eu vou utilizar aqui é um persistente volume claim que eu tô pegando ele de um persistente volume claim e vou usar aqui o host pvc.

**[10:35]** Agora eu vou montar esse volume aqui dentro do meu container. Volume mounts. do meu container volume mounts vou colocar aqui ele já me dá aqui o mount path e o name deixa eu dar uma acertada na inventação o name eu vou utilizar aqui o host pv o mongodata o MongoData e o path eu vou utilizar aqui o path onde o MongoDB armazena os dados de persistência o DataDB então com isso eu tenho aqui o volume mapeado no meu MongoDB vou aplicar esse cara ctrl apply f mongodeployment vou aplicar já alterou kubectl get pods tá lá criando meu pod novo, você já criou aqui, já tá rodando, vamos dar uma olhada aqui no detalhe, kubectl get pods, vou ver aqui em formato wide, porque eu quero ver todo o detalhamento desse pod aqui ele está mapeado no nó final 7FB7 ok aqui está rodando certinho o ip dele

**[12:18]** vamos fazer o teste lá vou vir aqui eu vou dar um get aqui está ok beleza sem problema agora vou fazer aqui o cadastro novamente, pegar aqui, colocar aqui Zenfone 7, que saiu agora, 199, celular, cadastrei ok vou listar novamente tá criado ali dá uma olhada vou executar e veio vazio porque que ele veio vazio. Por que ele veio vazio? Vamos dar uma olhada novamente lá na listagem.

**[13:27]** Se você perceber, o nó que ele foi endereçado é diferente aqui. Está diferente. Então, dessa forma que eu estou fazendo com o host path, não é eficiente no caso da persistência que eu quero fazer aqui por quê Porque eu tô persistindo dado eu tô utilizando um tipo de volume que utiliza o sistema de arquivo do meu nó e isso para mim não é legal eu não tenho um volume ali distribuído né entre todos os meus nós do cluster kubernetes então quando eu vou trabalhar dessa forma, utilizando um banco de dados que pode ser mapeado em qualquer lugar, ou qualquer outro pod que utiliza um volume que pode ser mapeado em qualquer nó do cluster, eu preciso utilizar alguma tecnologia, alguma opção de volume que me dê essa capacidade de ser acessado de forma distribuída.

**[14:28]** No caso aqui, nós vamos criar utilizando o volume que o próprio Scaleway me fornece através do Storage Class dele. Vamos dar uma olhada aqui. kubectl get storage class e me dá algumas opções. É isso que eu vou utilizar no próximo vídeo.

---

← [Introdução](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a01-introducao.md) · [Utilizando volume do seu provedor de nuvem](../m17-lidando-com-volumes-no-kubernetes/dp15-m17-a03-utilizando-volume-do-seu-provedor-de-nuvem.md) →
