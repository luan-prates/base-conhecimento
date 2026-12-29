---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Introdução ArgoCD"
aula: 6
titulo: "Instalação do ArgoCD - Helm"
duracao: "08:19"
status: transcrita
conteudo_id: 1055
video_id: "3d5bc5fa-2441-46b8-84eb-15455b70dded"
temas: []
---

# Instalação do ArgoCD - Helm

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Introdução ArgoCD](dp18-m02-introducao-argocd.md)

← [Instalação do ArgoCD - Manifestos (Material complementar)](../m02-introducao-argocd/dp18-m02-a05-instalacao-do-argocd-manifestos-material.md) · [Instalação do ArgoCD - Helm (Material complementar)](../m02-introducao-argocd/dp18-m02-a07-instalacao-do-argocd-helm-material-complementar.md) →

## Transcrição

**[00:00]** Vamos entender então como fazer a instalação aqui do Argo CD utilizando o Helm. Mas antes da gente ir para a instalação em si, você pode estar pensando Pô Fabrício, qual que eu utilizo? O YAML puro da documentação ou utilizo o Helm? Eu, Fabrício, gosto de utilizar o Helm, porque o Helm é o principal gerenciador de pacotes para a Kubernetes, é o mais utilizado hoje no mercado e quando a gente fala em instalar componentes no Kubernetes, como Prometheus, Grafana Lock, qualquer ferramenta que você precise dentro do Kubernetes, normalmente é uma boa prática você utilizar o Helm para fazer esse gerenciamento. Se você não conhece o Helm, tem no curso de Kubernetes, então confere lá, ou você pode ver na própria documentação. Então é importante aqui, como requisito, ter o Helm aqui instalado. No caso aqui, eu já tenho. E eu tenho aqui um cluster Kubernetes vazio.

**[01:07]** Eu limpei aquele cluster Kubernetes e criei outro. E a gente vai fazer aqui a instalação agora. Na própria documentação do Argo CD, ele mostra aqui como fazer a instalação utilizando o Helm também. Aqui no próprio item de instalação, tem a parte aqui com o manifesto e aqui tem utilizando o Helm com o repositório que fica disponível para fazer a instalação. Esse repositório também está no Artifact Hub e todos os links aqui do manual, do Artifact Hub e do repositório, eu vou deixar disponível aí embaixo na plataforma. Então, relaxa aqui em relação aos endereços.

**[01:53]** Mas, para fazer aqui a instalação, eu tenho aqui o setup com alta disponibilidade, habilitando o auto-scaling e sem utilizar o auto scaling e aí depende na como você vai trabalhar e aí você pode utilizar esses valores aqui como base então eu no caso aqui eu vou botar com alto skin certo então eu vou pegar aqui vou abrir aqui o meu diretório aula, deixa eu até abrir aqui com o VS Code. E eu vou criar aqui o arquivo values.yaml, né? Para a gente poder aqui fazer essa instalação. Então, values.yaml, certo?

**[02:41]** E vou pegar aqui na própria documentação a estrutura base, vou colocar aqui o Application Set como 1, certo? Porque eu só vou trabalhar com um cluster Kubernetes. E ok, beleza. Então eu já tenho aqui a base. Agora, para poder realmente utilizar aqui o Helm para fazer a instalação, eu preciso adicionar aqui esse repositório para poder fazer a instalação e utilizar o chart. Eu posso vir aqui em Install e ele vai mostrar aqui para mim como adicionar o repositório e depois como fazer a instalação. Então eu copio aqui, beleza? E vou criar o meu comando. Deixa eu botar aqui no Notepad primeiro, certo? Colocar aqui, ó, o comando pra adicionar e aqui o de instalação, porque eu vou fazer aqui uma alteração, certo? Então coloco aqui, beleza?

**[03:44]** No meu caso, eu vou adicionar aqui, de novo só que ele vai falar que já existe porque eu já tenho aqui esse repositório, se eu vir aqui helm, repo, list ele já está aqui como um dos repositórios que eu tenho no meu helm, mas você vai executar aqui o o Helme o Apple é de Argo vai executar um update um update para atualizar a lista e aí vai ficar disponível para você para executar aqui depois a instalação então eu vou pegar aqui e eu só vou fazer uma alteração aqui na instalação para utilizar aqui o argo se de beleza mas aí eu vou mudar aqui para upgrade certo para eu garantir que eu vou sempre utilizar aqui o mesmo comando tanto para instalar quanto para atualizar e aí eu coloco aqui o name space é que eu vou utilizar, lembrando que é uma boa prática eu colocar no namespace separado, eu vou colocar aqui o ArgoCD, vou colocar aqui também o parâmetro create namespace, certo?

**[04:58]** Para ele criar o namespace caso ele não exista, que é o nosso caso, e vou colocar aqui também o install, para caso ele não tenha esse cara já instalado, ele faça a instalação. Então, uma pequena alteração aqui para garantir que eu sempre vou utilizar esse comando, tanto para instalar quanto para atualizar. Ah, e aqui eu tenho que colocar também o values, né? E botar aqui values.yaml. Dessa forma aqui. E aí, bem aqui, beleza? Tem aqui o meu arquivo values que eu coloquei, que eu copiei aqui, ó. Habilitando o auto-scaling nos meus serviços, certo? E aqui, aqui no caso, está certo.

**[05:46]** Vou botar aqui o Application Set, está certo. Vou deixar aqui dois. O Controllers, que está aqui, como um. E aqui agora, o que eu vou fazer? Eu vou vir aqui e vou executar. Realm Upgrade, Argo CD, Argo CD Namespace, Argo CD, Argo CD namespace, Argo CD, né? E tudo mais. Executo. Ele vai fazer aqui, olha lá, a criação da minha release. Vai fazer aqui a instalação. Demora um pouquinho. Ele vai levar aqui um tempinho para atualizar. Beleza. Deixa ele terminar. Show de bola aqui, ó. Ele executou a instalação, então agora eu tenho aqui a release criada, inclusive ele mostra aqui, que não existia, ele criou, aqui ele dá um passo a passo de como acessar, mas calma, a gente vai fazer isso em seguida e aqui ó ele terminou eu dou um clear aqui executo kubectl get all menos n argo argo cd e a gente vai ver ali tudo em execução aqui ó e você vai ver inclusive na, né, utilizando alta disponibilidade aqui com o Redis H-Proxy, com o Argo CD Server, cadê aqui os Redis, né, eu tenho aqui, ó, o Application Set, o Dex, o Notifications, o Report Server e tudo mais, certo?

**[07:22]** Aqui, ó, eu tenho aqui também o Redis, que ele, no caso, tá criando aqui ainda, mas, como ele é um state fullset, ele tá criando ali o volume e tudo mais, então, ele daqui a pouquinho vai tá aqui, ó, já tá criando aqui aos poucos. Eu tenho aqui o horizontal pod outscaler habilitado aqui, ó, pra o repo server e pro meu Ar o horizontal pod autoscaler habilitado aqui para o repo server e para o meu Argo CD server então tudo certo eu já tenho aqui o meu setup com o Argo CD rodando em alta disponibilidade e também com autoscale, agora ponto importante, como é que eu faço para acessar o Argo CD? Eu já tenho ele instalado, mas agora eu quero acessar, quero acessar a interface para começar aqui a gerenciar a minha aplicação.

**[08:16]** Isso eu vou mostrar para você no próximo vídeo.

---

← [Instalação do ArgoCD - Manifestos (Material complementar)](../m02-introducao-argocd/dp18-m02-a05-instalacao-do-argocd-manifestos-material.md) · [Instalação do ArgoCD - Helm (Material complementar)](../m02-introducao-argocd/dp18-m02-a07-instalacao-do-argocd-helm-material-complementar.md) →
