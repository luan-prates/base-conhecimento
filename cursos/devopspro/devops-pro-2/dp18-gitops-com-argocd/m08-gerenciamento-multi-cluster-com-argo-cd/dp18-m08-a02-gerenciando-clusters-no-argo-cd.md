---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento Multi-Cluster com Argo CD"
aula: 2
titulo: "Gerenciando Clusters no Argo CD"
duracao: "08:08"
status: transcrita
conteudo_id: 1138
video_id: "ccc13ae8-af70-4c5d-a400-6d9f0fd29eba"
temas: []
---

# Gerenciando Clusters no Argo CD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento Multi-Cluster com Argo CD](dp18-m08-gerenciamento-multi-cluster-com-argo-cd.md)

← [Introdução](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a01-introducao.md) · [Applications em Múltiplos Clusters](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a03-applications-em-multiplos-clusters.md) →

## Transcrição

**[00:00]** Bom, então vamos ver aqui o nosso cenário e o que a gente vai fazer. Eu tenho aqui o Cluster Kubernetes rodando o Argo CD e eu tenho aqui uma application que é a WebColor, que a gente já utilizou aqui várias vezes. Só que essa application está rodando aqui em Cluster, está rodando nesse Cluster Kubernetes local. E eu não quero isso. Eu quero agora fazer o seguinte Eu quero ter esse cenário aqui Onde eu tenho o Argo CD rodando nesse Cluster Kubernetes, vamos dizer assim Cluster Kubernetes de tools Vamos dizer assim, né? E eu quero Na verdade, que o WebColor Ele seja Executado aqui Nos dois clusters Kubernetes.

**[00:47]** Vamos imaginar que aqui seja um ambiente com múltiplas regiões, onde eu vou ter aqui o meu cluster Kubernetes aqui no Brasil e outro nos Estados Unidos, certo? E eu quero rodar a mesma aplicação, a mesma versão nesse ambiente aqui. Depois a gente vai montar também o ambiente de desenvolvimento e também o ambiente de homologação. Vamos montar os dois cenários. Mas eu quero aqui ele rodando nos dois clusters Kubernetes. Quero que o Argo CD seja capaz de fazer isso nos dois clusters. O primeiro passo é fazer a configuração desses clusters, é fazer com que o Argo CD enxergue e consiga fazer o gerenciamento das aplicações nesses clusters.

**[01:34]** Então, por padrão, ele vai utilizar aqui só o InCluster. Mas se a gente vir aqui em Settings, eu consigo ver a opção clusters e aqui ele tem justamente ó é o cluster em cluster configurado e aqui ó ele já dá uma cola e fala assim olha vem aqui na documentação como adicionar um cluster se eu clicar aqui ele abre a documentação e ele mostra o todo o passo a passo para adicionar um cluster, que é o que a gente vai fazer aqui agora. Então, você vê que ele utiliza aqui a ferramenta de linha de comando. Eu vou deixar o link dessa documentação aqui para você ver também, mas, basicamente, o que você vai ter que fazer?

**[02:26]** Primeiro, você tem que ter o kubiconfig dos clusters Kubernetes que você quer adicionar. Como eu tenho aqui 3, o Aula AKS, o K8S1 AKS e o K8S2 AKS, eu tenho o kubiconfig de todos os clusters. No caso aqui o Aula é onde está rodando o Argo CD e aqui os outros dois são os que eu quero adicionar para montar esse cenário aqui na onde eu tenho o arco-cd e as aplicações rodando aqui nos dois crostas então como eu já tenho aqui o no cubiconfig vamos até dar uma olhada aqui na vou ver aqui barra. Que o b barra config o certo aqui ó eu tenho todas as configurações dos três clusters e eu tenho os contextos olha eu tenho um contextual a ksk 8s1 e o k8s2 então eu tenho tudo aqui que é necessário é importante também, como a gente vai usar o Argo CD Série I você está autenticado com o Argo CD Login eu no caso aqui já estou você já sabe como fazer, já fiz aqui em outros capítulos, é só você autenticar aí de novo e aqui, só para a gente testar eu vou executar aqui o comando Argo CD Cluster List, para listar E aqui, só para a gente testar, eu vou executar aqui o comando argocd cluster list, para listar os clusters Kubernetes.

**[03:50]** Aí você vê que eu só tenho um. Agora, como é que eu faço para adicionar aqui mais um cluster aqui no argocd? Eu vou utilizar o comando argocd, claro, cluster add, para adicionar um cluster. E aí é importante eu saber o nome do contexto aqui no meu arquivo de configuração. E aí é só eu pegar, no caso aqui, ó, k8s1.aks, né? Colocar aqui o nome do contexto e botar aqui o name, o nome que eu quero botar para esse cluster lá no meu ambiente do Argo. No caso aqui, K8S1, certo?

**[04:36]** Se você não estiver utilizando aqui o kubiconfig padrão, no diretório padrão, no seu diretório home.kubi.config, você pode colocar aqui também o arquivo kubi.config. E aí botar o caminho do arquivo. Aqui no caso não precisa, porque eu já tenho aqui o caminho padrão. Estou utilizando o caminho padrão. E aí só isso. Executo. Ele fala aqui, olha, ele vai criar um service account no cluster. Ele vai fazer aqui toda a configuração necessária, por isso que também é importante que esse kubiconfig tenha as credenciais de administração do cluster kubernetes, e aí eu venho aqui, yes, ele vai fazer aqui tudo para mim. Então, o que o ArgoCG está fazendo aqui no cluster kubernetes?

**[05:22]** o que o ArgoCG está fazendo aqui no Cluster Kubernetes? Ele está criando um Service Account no Namespace Kubisystem. Ele está criando a role necessária, o Cluster Role, na verdade, o Cluster Role Bind e está criando aqui o token para ser utilizado do Service Account. Então, agora, se a gente vir aqui no cluster kubernetes que a gente configurou o k8s1 aks a gente vai ver isso vir aqui ó set current context certo ou você pode utilizar o kubectl config também não tem problema e aí eu executo aqui, ó. Cube CTL. Get service. Opa. Service account.

**[06:10]** Menos N. Cube system. E aí a gente vai ver aqui. Cadê? Qual foi o nome lá? Foi Argo, né? Aqui, ó. Argo CD Manager. E aí ele já fez todo o processo para mim. Então, por que é legal você utilizar o Argo CD Série I? Porque ele vai fazer todo o processo para você e você não precisa se preocupar. E aí, agora, se a gente olhar aqui em Série I, atualizar, eu tenho aqui... Vamos lá. Aqui, eu tenho o K8S1 configurado configurado e aí eu já posso começar a utilizar aqui no caso ele tá com o connection state como unknown desconhecido por quê porque eu não tenho nada rodando nele ainda então o arco ele ainda não se comunicou com ele não tá se comunicando aqui então esse status ele vai mudar né vai ficar igual aqui o WinCluster quando a gente começar a rodar aqui as applications nesse ambiente.

**[07:14]** Então, vamos lá. Eu vou vir aqui e vou adicionar agora o 2, certo? Botar aqui o 2 também. E aí, a mesma coisa. Aí vai fazer todo o processo de criação. E aí, agora, se eu executar aqui o Argo. Aqui, Argo CD Cluster List. Ele vai mostrar aqui que agora eu tenho três clusters como você vê é bem simples adicionar aqui os clusters no Argo CD depois a gente vai voltar aqui para ver outros comandos para eu estar ver mais detalhes e também para excluir mas agora vamos para o próximo vídeo onde a gente vai começar a trabalhar com as applications apontando agora para esses dois

---

← [Introdução](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a01-introducao.md) · [Applications em Múltiplos Clusters](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a03-applications-em-multiplos-clusters.md) →
