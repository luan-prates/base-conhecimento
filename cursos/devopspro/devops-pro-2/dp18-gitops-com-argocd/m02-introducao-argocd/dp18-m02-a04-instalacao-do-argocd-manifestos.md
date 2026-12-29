---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Introdução ArgoCD"
aula: 4
titulo: "Instalação do ArgoCD - Manifestos"
duracao: "09:39"
status: transcrita
conteudo_id: 1053
video_id: "02676ce5-939f-4493-baa0-113607493772"
temas: []
---

# Instalação do ArgoCD - Manifestos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Introdução ArgoCD](dp18-m02-introducao-argocd.md)

← [Arquitetura do ArgoCD](../m02-introducao-argocd/dp18-m02-a03-arquitetura-do-argocd.md) · [Instalação do ArgoCD - Manifestos (Material complementar)](../m02-introducao-argocd/dp18-m02-a05-instalacao-do-argocd-manifestos-material.md) →

## Transcrição

**[00:00]** Bom, vamos lá. Então agora vamos pegar todos esses componentes aqui da arquitetura do Argo e instalar o Argo no nosso ambiente. Primeiro ponto, você precisa ter um cluster Kubernetes. Pode ser Kind, pode ser K3D local, não importa. Você pode utilizar um ambiente também gerenciado como EKS, AKS, pode rodar num ambiente on-premise, não tem problema. Aqui no caso, eu estou utilizando, ó, kubectl get nodes, estou utilizando o AKS no Azure, mas qualquer cluster Kubernetes vai funcionar e você pode também instalar o Argo CD de duas formas, com alta disponibilidade e sem alta disponibilidade, uma instalação mais simples, a instalação mais simples.

**[00:45]** A instalação simples eu recomendo que você faça no seu ambiente de estudo. Agora, a gente vai estar aqui estudando, fazendo o curso, não tem necessidade de você rodar em alta disponibilidade, porque rodando em alta disponibilidade você vai ter um consumo maior de recursos. Então você pode fazer num cenário simples dessa forma. Ambiente de desenvolvimento. Você quer ter um Argo CD para ambiente de desenvolvimento ou até um ambiente de homologação, dependendo da criticidade. O importante é que você tem que ter em mente que a instalação simples vai ter um consumo menor de recurso e menos complexidade, mas você corre o risco de ter indisponibilidade. Então, se o seu cenário é crítico, um cenário de produção, coloca com alta disponibilidade.

**[01:38]** Não é um cenário mais simples? Pode utilizar a instalação simples sem problema nenhum. E qual é a diferença do cenário simples e o cenário em alta disponibilidade? Quando a gente fala de um cenário simples, o Redis, o Repository Server, o API Server, todos esses caras, eles não vão ter um auto-scaling configurado, eles não vão ter mais de uma réplica porque não é alta disponibilidade, mas se esses caras aqui ficarem indisponíveis, você vai ter indisponibilidade e também você não vai conseguir escalar conforme aumente a sua demanda. Quando a gente fala num cenário de alta disponibilidade, num cenário escalável, você vai ter aqui mais de uma réplica no Redis, você vai trabalhar com o Redis trabalhando também em alta disponibilidade, você vai poder escalar aqui o Repository Server, o API Server também.

**[02:37]** O Application Controller, não. Porque o Application Controller, cada réplica dele vai gerenciar um ou mais de um conjunto de clusters Kubernetes. Você não vai ter mais de uma réplica gerenciando o mesmo cluster Kubernetes. E, putz, Sabri, isso é legal, mas como é que eu faço quando eu tenho vários clusters Kubernetes e eu quero colocar minhas réplicas para executar ali, para cuidar de clusters Kubernetes separadamente. A gente vai falar sobre isso no capítulo de gerenciamento de múltiplos clusters. Eu vou entrar mais no Application Controller em relação a isso. Mas os outros componentes você vai ter ali réplicas. Você vai ter mais de um repository server, por exemplo, gerenciando vários repositórios Git se você tiver muitos deploys simultâneos, e isso vai ajudar você a ter muito mais eficiência. O Redis vai ter muito mais eficiência ali na hora de armazenar o cache e por aí vai.

**[03:37]** Mas vamos lá, como é que a gente faz essa instalação? Como eu disse, estou aqui com o meu cluster Kubernetes. Se eu executar aqui kubectl get all, eu não tenho aqui nada. Meu cluster Kubernetes está aqui vazio. E se eu quiser fazer a instalação, eu tenho duas formas. Eu posso utilizar um arquivo de manifesto puro ou posso fazer aqui com o Helm. Eu vou mostrar aqui primeiro utilizando o arquivo de manifesto puro, eu posso fazer aqui com o Helm. Eu vou mostrar aqui primeiro, utilizando o arquivo de manifesto. Então, eu vou entrar aqui no site, com a documentação do Argo CD. Esse site vai estar, o link vai estar aí embaixo, na plataforma. E ele já mostra aqui como você pode fazer a instalação. Num cenário sem alta disponibilidade, e aqui num cenário sem alta disponibilidade e aqui num cenário com alta disponibilidade.

**[04:28]** E aí eu tenho aqui o manifesto de instalação de um e eu tenho aqui o manifesto de instalação do outro. Então o que eu vou fazer aqui? Eu vou abrir aqui a instalação,so pegar aqui esse arquivo diretamente e executar aqui. Kubectl apply-f. Coloco aqui o link e ele vai fazer toda a instalação para mim. Ele vai aplicar todos os manifestos. Olha lá. Já foi criando aqui tudo para mim. Certo? Deixa eu só conferir uma coisa aqui. Deixa eu terminar aqui a instalação. os manifestos. Já foi criando aqui tudo para mim, certo? Deixa eu só conferir uma coisa aqui, deixa eu terminar aqui a instalação, mas você vê que ele vai fazer aqui todo o processo de instalação.

**[05:15]** Deixa eu terminar, beleza? Se eu executar aqui kubectl get all, vamos ver aqui, vamos ver o que ele fez. Eu fiz errado, e eu não vou cortar aqui o vídeo porque eu quero que você veja eu coloquei aqui tudo no namespace default, não vamos fazer isso, então eu vou vir aqui cubctl delete, vamos deletar aqui tudo, certo e primeiro passo é colocar aqui o namespace ele aqui não considera a criação do namespace junto. Então, aqui eu vou colocar. Deixa ele terminar aqui, beleza? Ele já começou aqui a deletar. Agora, eu vou fazer aqui primeiro, né? kubectl create namespace argo cd, certo?

**[06:13]** Beleza, criei aqui e agora sim eu dou o Apply passando aqui o namespace Argo CD. Vamos seguir as boas práticas do Kubernetes fazendo a criação num namespace de forma separada então eu vou executar ele vai fazer aqui a instalação novamente beleza vai criar todos os componentes necessários rbac config map é se que eu te tudo que é necessário vai criando Redis vai criar o repo serve aqui ó o server e. Então, agora eu venho aqui, kubectl, get all, se eu olhar aqui, não tenho nada, porque está no default, se eu vir aqui, ó, "-n argcd", agora sim eu tenho todos os componentes. Essa aqui é a instalação sem alta disponibilidade, onde eu tenho ali a criticidade de ter ali o meu sistema indisponível. Agora, eu posso também fazer a instalação com alta disponibilidade. Deixa eu deletar aqui, certo? Você vê que os componentes lá não tinham alta disponibilidade não tinha mais uma réplica e aqui ó botar aqui é limite ele vai dele tá aqui pra mim certo a beleza e agora eu posso ver aqui também ó na instalação com alta disponibilidade a eu abro aqui eu vou ter aqui também o meu arquivo.

**[07:46]** Certo? E aí a gente pode executar ele aqui. Ah, Fabrício, mas é tão simples assim? É, a instalação basicamente é dessa forma. Vai pegar aqui, ó. Beleza. Eu coloco aqui "-n argo cd". E aí vai fazer a instalação só que com alta disponibilidade. Aí ele vai terminar aqui. Vamos lá. Deixa ele criar aqui tudo. E aí botando o namespace. É importante ter o namespace. Por isso que eu tinha tirado antes para colocar aqui novamente. Inclusive ele bota aqui o Redis com HA, ele cria um Redis Proxy, aqui eu tenho mais de um Redis em execução, você vai ver que os componentes que são criados são diferentes.

**[08:36]** Aqui, kubectl, getall, faz certo que dá certo, "-n argocd", e aí você vai ver aqui que o cenário é bem diferente, Opa, get all, né? Faz certo que dá certo Menos N, argo, cd E aí você vai ver aqui Que o cenário é bem diferente Eu tenho mais de um De um redis Que eu estou trabalhando com alta disponibilidade Eu tenho um redis proxy E aí aqui eu tenho os meus outros componentes E aí você vai fazendo o ajuste Em relação a quantidade de réplicas no seu manifesto. Mas inicialmente não precisa fazer a criação de mais de uma réplica. É importante você também fazer um teste de carga, verificar como é que está o Rapport Server pegando as informações e por aí vai. Então aqui é a instalação inicial do Argo CD utilizando os arquivos de manifesto.

**[09:32]** Agora, no próximo vídeo, vamos dar uma olhada em como fazer isso utilizando o Helm.

---

← [Arquitetura do ArgoCD](../m02-introducao-argocd/dp18-m02-a03-arquitetura-do-argocd.md) · [Instalação do ArgoCD - Manifestos (Material complementar)](../m02-introducao-argocd/dp18-m02-a05-instalacao-do-argocd-manifestos-material.md) →
