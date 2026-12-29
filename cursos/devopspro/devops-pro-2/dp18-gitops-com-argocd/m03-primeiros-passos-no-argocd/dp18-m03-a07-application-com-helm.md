---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Primeiros passos no ArgoCD"
aula: 7
titulo: "Application com Helm"
duracao: "10:35"
status: transcrita
conteudo_id: 1070
video_id: "6a037664-67d9-4741-84c5-530e44325fd9"
temas: []
---

# Application com Helm

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Primeiros passos no ArgoCD](dp18-m03-primeiros-passos-no-argocd.md)

← [Recursos Importantes do Application Directory](../m03-primeiros-passos-no-argocd/dp18-m03-a06-recursos-importantes-do-application-directory.md) · [Definição de valores no Application com Helm](../m03-primeiros-passos-no-argocd/dp18-m03-a08-definicao-de-valores-no-application-com-helm.md) →

## Conteúdo

Repositório do Prometheus:

https://artifacthub.io/packages/helm/prometheus-community/prometheus

## Transcrição

**[00:00]** Então agora vamos criar aqui uma application utilizando o tool de Helm, para poder criar ali o deploy de uma aplicação, de uma ferramenta, utilizando o Helm e o Argo CD gerenciando. É importante que você entenda e saiba como funciona o Helm, o principal gerenciador de pacotes para a Kubernetes. Se você não conhece o real me no curso de kubernetes aplicações eu falo mais sobre o real me como ele funciona então confere lá fechado eu não vou entrar aqui em detalhes do real me então vamos aqui direto para prática como exemplo aqui para a nossa para nossa application do argo c CD eu vou utilizar aqui um deploy do Prometheus, então eu vou pegar ali um chart que faz a instalação do Prometheus aqui no meu ambiente e vou utilizar ele, então aqui eu vou fazer o seguinte, eu vou criar um novo manifesto app prometheus.yaml ok e essa parte inicial aqui Eu vou até copiar, tá?

**[01:07]** O API version, o kind, porque vai ser tudo Bem parecido Tirando aqui o nome, claro Vou botar aqui Prometheus Certo? E aqui no caso O namespace vai ser ArgoCG, beleza E aqui eu vou deixar o spec E a gente vai começar a desenvolver daqui. Como eu vou trabalhar com o Helm, é importante eu saber em qual repositório eu tenho armazenado o meu chart, que é a base para poder trabalhar com o Helm. Tudo que eu vou criar a partir do Helm, eu tenho que utilizar um chart que está armazenado em um repositório. De novo, se você quiser mais detalhes sobre Helm, tem lá no Kubernetes Aplicações. Então, aqui no nosso exemplo, eu já tenho um repositório e o link dele vai estar aí embaixo, tá?

**[01:58]** No vídeo. E aí eu vou utilizar esse carinha aqui. Ele está no Artifact Hub, que é hoje o principal centralizador, repositório de repositórios e de charts com o Helm. E aqui eu vou utilizar justamente o Prometheus Community, que é um repositório do próprio Prometheus e utilizando o chart do Prometheus Community, certo? Prometheus e utilizando o chart do Prometheus Community, certo? Para saber o endereço exato que eu vou utilizar aqui na definição da minha application, eu tenho aqui no install, eu tenho aqui o endereço completo do repositório. Então, ao invés de eu executar aqui um realm, add o repositório, o add repo, ou melhor, o repo add, eu vou pegar aqui esse cara e vou definir na minha application.

**[02:53]** Então, para isso, eu já venho aqui e volto no meu manifesto e eu vou fazer aqui toda a criação. Já tem aqui o spec declarado. Vou colocar aqui o project, que eu acabei tirando, certo? E agora eu vou botar aqui o meu source, que é a minha base de verdade. Antes, aqui o meu repo URL, eu utilizei o Git. Eu coloquei um repositório Git. Mas a gente até viu na configuração visual, na interface gráfica, que eu posso utilizar um repositório Helm também. Então aqui no caso o RAPORL entra aqui como sendo exatamente o que eu peguei lá.

**[03:41]** Eu acho que eu copiei até errado, ou melhor, eu acho que eu não copiei. Eu acho que eu copiei até errado. Eu acho que eu não copiei. Eu estava copiando aqui o original aqui. Então, beleza. Vou pegar aqui. Ok. Agora sim. Então, eu vou colocar o repositório que eu vou utilizar. Depois, aqui em seguida, eu preciso definir qual vai ser o chart, qual o chart que eu vou utilizar aqui pro meu projeto e aí no caso eu vou vir aqui, ó e eu vou pegar o Prometheus ah Fabrício, mas não é o Prometheus Community? Não, Prometheus Community é o nome aqui do repositório no comando, eu vou pegar esse último aqui, depois da barra então vem aqui beleza o chart vai ser esse aqui agora eu preciso definir também qual é o target revision né Qual é a versão que eu tô utilizando aqui desse chart no caso tem aqui ó a versão 25.30.1 inclusive aqui no install ele aparece 25.30.1 então aqui o meu target revision vai ser o 25.30.1 dependendo do momento que você está usando aqui o vídeo, que você está assistindo pode ter uma versão mais atual então você pode testar a versão mais atual, não tem problema nenhum.

**[05:06]** Se você quiser utilizar uma versão anterior para manter a compatibilidade com o seu ambiente, não tem problema nenhum. O importante é você colocar aqui uma versão, senão ele vai utilizar a última versão e tal, e tem todos os problemas quando você não define uma versão específica para a imagem, para o chat e tudo mais. Então, especifica aqui o target revision, não importa qual que você vai utilizar. E aí, um outro ponto também importante, e aí eu preciso definir que eu estou utilizando aqui, um ferramental do Helm, eu posso, ou melhor, eu devo colocar o meu release name, que é o nome da minha release, que no caso aqui vou colocar Prometheus. Mas você pode colocar o nome que fizer mais sentido aí para você, não tem problema.

**[05:55]** E beleza, é só isso, Fabrício. É só isso aqui? É só isso. A configuração básica é exatamente dessa forma. E aí agora eu vou colocar o destino. Opa, botei aqui errado. Eu vou voltar aqui, ó. Eu vou botar aqui o destination, que é o destino. Onde que esse cara vai rodar. E aí, eu vou botar aqui, ó, namespace, que eu quero definir um namespace. Vou botar aqui monitoramento, certo? Para não ficar aqui no webcolor. Lembrando, é uma boa prática você sempre separar os seus ambientes. Então, vou colocar aqui, ó, namespace monitoramento. E, é claro, vou definir aqui o server, que é o endereço lá do cluster Kubernetes que eu vou aplicar. No caso, estou colocando aqui o mesmo cluster Kubernetes que está rodando o Argo CD.

**[06:46]** Esse setup aqui, ele vai funcionar utilizando toda a configuração padrão, a configuração default desse meu chart. Eu não vou setar o valor aqui, nada disso. Depois a gente vai fazer aqui num outro momento. Mas agora, se eu vir aqui e executar, kubectl apply-f app prometheus.embl Vamos ver o que vai acontecer. Olha lá, ele criou, certo? E aí, se eu vir aqui em applications, olha lá, agora eu tenho o Prometheus também. E ele mostra aqui para mim, eu tenho o Prometheus utilizando aqui um repositório Helm, e eu tenho aqui esse projeto WebColor que usa um repositório Git.

**[07:35]** Então agora eu vou fazer aqui o sync, e será que vai funcionar? Será que não vai? Vamos ver. Olha lá, deu ruim, deu sync fail. Por quê? Se eu vir aqui, eu não criei o namespace monitoramento. Fiz de propósito, para você ver que também não cria aqui por padrão. A gente vai ver como alterar isso depois. Eu vou vir aqui, kubectl, create namespace, coloco aqui monitoramento. Beleza, ele criou aqui o meu namespace, coloco aqui monitoramento, beleza, ele criou aqui o meu namespace, se eu vir aqui agora, sincronizar de novo, beleza, olha lá, ele fez lá toda a criação, sincronização, se eu olhar aqui, né, no meu serviço, na minha árvore de serviço de acesso, eu tenho aqui ele criando todos os componentes aqui do Prometheus, inclusive expondo aqui o meu serviço.

**[08:33]** E você vê que como eu não defini um service ainda do tipo load balance, ele não gerou aqui IP nenhum, nenhum, eu estou utilizando a configuração padrão aqui do meu chart com o Prometheus. É claro que daqui a pouco a gente vai alterar e vai ver funcionando direitinho. Ponto importante aqui, eu estou utilizando aqui um cluster Kubernetes na nuvem, estou utilizando aqui o AKS, mas você pode rodar no seu ambiente sem problema nenhum, então aqui ó, a gente já tem tudo sendo criado, se eu vir aqui no meu terminal, beleza kubectl get service opa, tem que botar faz certo que dá certo né monitoramento, botar aqui o namespace, olha lá, eu já tenho tudo criado, eu posso inclusive vir aqui, prometeu e server, kubectl, port forward, certo?

**[09:36]** Botando aqui o meu service, barra o nome do meu service, 8080, certo? Aqui 80, menos n, monitoramento, certo? Aqui, 80 menos n monitoramento, certo? Olha lá, ele vai executar aqui, se eu vir aqui, localhost aqui, ó, 8080 tá lá, funcionando. Então, já consegui fazer aqui o deploy do Prometheus, utilizando aqui o Argo CD e criando a minha application. Mas, de novo, eu estou utilizando aqui a configuração default, utilizando a configuração padrão aqui desse meu chart. Como é que eu faço para definir os meus values aqui no meu chart para poder fazer o deploy refinado ali com todo o setup que eu preciso para o meu ambiente eu vou mostrar para você isso no próximo vídeo

---

← [Recursos Importantes do Application Directory](../m03-primeiros-passos-no-argocd/dp18-m03-a06-recursos-importantes-do-application-directory.md) · [Definição de valores no Application com Helm](../m03-primeiros-passos-no-argocd/dp18-m03-a08-definicao-de-valores-no-application-com-helm.md) →
