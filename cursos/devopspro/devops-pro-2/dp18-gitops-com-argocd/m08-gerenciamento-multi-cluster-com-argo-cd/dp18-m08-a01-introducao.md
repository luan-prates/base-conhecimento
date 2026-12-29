---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento Multi-Cluster com Argo CD"
aula: 1
titulo: "Introdução"
duracao: "08:23"
status: transcrita
conteudo_id: 1137
video_id: "545bb1a0-fee0-4ab5-ace8-d3251a6e2162"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento Multi-Cluster com Argo CD](dp18-m08-gerenciamento-multi-cluster-com-argo-cd.md)

← [Configuração de Repositórios Privados](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a06-configuracao-de-repositorios-privados.md) · [Gerenciando Clusters no Argo CD](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a02-gerenciando-clusters-no-argo-cd.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui no nosso curso de GitOps com Argo CD. Aqui, o objetivo é mostrar pra você como trabalhar num ambiente multiclusters. Fabrício, como assim trabalhar em ambiente multicluster? Vamos lá, deixa eu mostrar aqui a minha tela que vai ficar melhor. Até agora, nós trabalhamos aqui com um cenário onde eu tenho aqui o cluster Kubernetes, aqui o meu K8S e o Argo CD está rodando aqui no meu ambiente. Está aqui bonitão, tudo certo, funcionando, parará. E fazendo o deploy das minhas aplicações direto aqui do repositório lá no Git.

**[00:49]** No caso aqui, a gente está utilizando o GitHub. E aí, ele está aqui pegando as informações, pegando aqui o código no repositório e fazendo o deploy aqui no próprio cluster Kubernetes. Agora, eu quero mostrar para você como fazer o seguinte, como fazer com que o Argo CD faça o deploy em múltiplos ambientes Kubernetes, ou seja, eu vou ter um Argo CD para gerenciar aqui o deploy em vários ambientes e aí você pode estar pensando assim por favor mas por que que eu vou querer fazer isso né porque que porque não colocar aqui o largo-cd em cada um desses custos kubernetes para poder fazer aqui o deploy o benefício de um primeiro benefício aqui é a centralização de gerenciamento. Você vai ter toda a configuração do seu processo de GitOps num único Argo CD.

**[01:54]** Aí você pode também estar pensando Pô Fabrício, mas lá atrás você falou comigo sobre o armazenamento de credenciais no GitHub e por aí vai. Sim, é verdade, eu vou ter que colocar todas as credenciais agora no Argo CD, mas a gente está falando também do ambiente Kubernetes, onde eu posso também colocar tudo criptografado e de qualquer forma, fica muito mais fácil você gerenciar as credenciais no Argo CD, num único Argo CD, do que em vários repositórios no GitHub. É diferente você pegar os credenciais e colocar nos repositórios e você colocar aqui no Argo CD. Você vai ver que é muito mais prático e aí você consegue referenciar. E além disso, eu consigo criar os app projects para criar as limitações aqui de applications que eu vou utilizar.

**[02:45]** Em cada cluster. Se você lembrar aí. Eu mostrei para você. Que o App Project. Consegue limitar o cluster Kubernetes. E também o namespace. Então isso me dá muita flexibilidade. No gerenciamento. Então cara. Isso é muito bom quando a gente fala. Em ambientes de larga escala. Em ambientes de alta complexidade. Você ter ali um Argo CD gerenciando tudo, ao invés de ter vários, onde você vai ter essa pulverização de credenciais e de gerenciamento. E além disso, é muito mais simples você fazer o seu processo de disaster recovery. Ou seja, caso um cluster desse seja eliminado, é muito mais simples você ter o Cluster Kubernetes recriado e aqui o Argo CD fazendo toda a criação de novo do ambiente, porque você vai ter tudo declarado aqui nas applications no repositório Git.

**[03:41]** E aí, com isso, você tem aqui uma separação melhor de ambientes. Então, eu posso ter aqui um cluster Kubernetes de desenvolvimento, eu posso ter aqui um de homologação e por aí vai. Mas não só pensando em separação de ambientes de desenvolvimento e homologação, mas também pensando em múltiplas regiões. Vamos imaginar o seguinte, eu tenho aqui um cluster Kubernetes que está rodando, sei lá, na minha região Brasil, tá? Está rodando aqui no Brasil. E eu tenho aqui um outro que vai rodar nos Estados Unidos. A mesma aplicação, porque eu tenho clientes nos Estados Unidos e eu tenho clientes no Brasil. Cara, quando você tem aqui o Argo CD centralizado fazendo deploy nos dois ambientes, você consegue garantir que qualquer alteração aqui no repositório Git vai ser replicado nos dois ambientes de uma vez só.

**[04:38]** Então, cara, olha que facilidade que essa centralização e trabalhar com múltiplos clusters traz para a gente. E depois também, além de pensar em região, a gente pode pensar em diferentes cloud providers. Eu posso ter aqui um cluster Kubernetes criado com o EKS, outro com o AKS e eu consigo fazer aqui esse deploy. e eu consigo fazer aqui esse deploy, certo? Então, esse é o benefício de você trabalhar com multicluster. E, cara, eu quero mostrar isso para você. Como você vai fazer para trabalhar com multicluster utilizando aqui o Argo CD. Você vai ver que é bem simples. Como pré-requisito aqui para montar o nosso ambiente, eu vou mostrar aqui para você o que que eu fiz eu tenho aqui o nosso cluster kubernetes padrão utilizando aqui o argo-cd então aqui ó o bicteri get all menos n argo-cd na e tá rodando aqui no ambiente a caisse por que que eu escolhi AKS? Porque eu quis, pode botar no EKS Pode botar local, não tem problema nenhum E aí, o que eu vou fazer aqui?

**[05:49]** Eu vou ter aqui o setup simples Como eu já fiz outras vezes E eu vou utilizar aqui o repositório Deixa eu pegar ele aqui O repositório está aqui O nosso repositório aqui que é o deploy do webcolor, tá aqui ó webcolor deploy que eu fiz o fork aqui lá da nossa conta do kubedev, eu vou inclusive depois disponibilizar aí pra vocês beleza? Então vai tá o link aí embaixo na plataforma, então é só fazer o fork aqui do repositório, ter aqui o cluster Kubernetes com Argo CD e como eu quero trabalhar aqui com múltiplos clusters, eu vou ter outros clusters também. No caso aqui, se você olhar, vou botar aqui no VS Code, eu tenho aqui, na verdade, dois clusters Kubernetes a mais.

**[06:43]** O K8s1 e o K8S2. Os dois também estão rodando no AKS. Esse cenário aqui, eu sugiro que você faça no ambiente de cloud. Ah, Fabrício, mas putz, AKS é caro, AKS é caro. Pode utilizar a DigitalOcean, sem problema nenhum. Inclusive, eu vou botar aí embaixo o link para você fazer o seu cadastro na DigitalOcean, onde você vai ter aí 200 dólares ou 100 dólares, depende do período que você está vendo aqui essa gravação, para você utilizar num cadastro novo. É importante isso, um cadastro novo. E aí você pode criar lá também sem problemas. Por que eu estou sugerindo que você crie aqui no ambiente de cloud? Para você ter essa conectividade entre os clusters Kubernetes.

**[07:31]** No cenário local, isso é mais complexo de fazer. Se você conseguir fazer de boa, beleza, pode testar local. Mas é importante que o Argo CD tenha conectividade com os clusters Kubernetes. Então é por isso que eu estou sugerindo aqui um ambiente de cloud faz na DigitalOcean, vai dar bom não vai sair caro, porque você vai ter aí os créditos e mesmo assim ele é bem mais barato do que os outros cloud providers e você vai ter um Kubernetes disponível para você, beleza? Bom, então definido aqui no nosso ambiente o objetivo desse capítulo, vamos lá na prática, porque apesar de ser um assunto rápido e relativamente simples, ele é muito importante para esse gerenciamento centralizado e você realmente dominar o Argo CD.

---

← [Configuração de Repositórios Privados](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a06-configuracao-de-repositorios-privados.md) · [Gerenciando Clusters no Argo CD](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a02-gerenciando-clusters-no-argo-cd.md) →
