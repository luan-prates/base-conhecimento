---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "App of Apps Pattern e ApplicationSet"
aula: 3
titulo: "Exemplo Prático do App of Apps"
duracao: "23:39"
status: transcrita
conteudo_id: 1142
video_id: "f2712b6e-0447-4bfe-b11e-2e73c31440e6"
temas: []
---

# Exemplo Prático do App of Apps

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [App of Apps Pattern e ApplicationSet](dp18-m09-app-of-apps-pattern-e-applicationset.md)

← [O que é o App of Apps ?](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a02-o-que-e-o-app-of-apps.md) · [ApplicationSet - Introdução](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a04-applicationset-introducao.md) →

## Conteúdo

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: web-color-k8s1
  namespace: argocd
spec:
  source:
    repoURL: https://github.com/fabricioveronez/web-color-deploy
    path: k8s
    targetRevision: HEAD
  destination:
    namespace: web-color
    server: https://kubernetes.default.svc
  project: default
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
    syncOptions:
    - CreateNamespace=true

---

apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: webcolor
  namespace: argocd
spec:
  project: default
  source:
    repoURL: https://github.com/fabricioveronez/aula-app-of-apps.git
    targetRevision: HEAD
    path: webcolor
    directory:
      recurse: true
  destination:
    server: https://kubernetes.default.svc
    namespace: webcolor
  syncPolicy:
    syncOptions:
    - CreateNamespace=true
    automated:
      selfHeal: true
      prune: true
```

## Transcrição

**[00:00]** Bom, então vamos botar aqui na prática o conceito do App of Apps em ação para você ver como funciona. Aqui no caso, o que a gente vai fazer aqui nesse exemplo? E já para te adiantar, eu vou utilizar o mesmo exemplo do App of Apps também no Application Set para você ver de uma forma bem clara como é implementado cada um e também a diferença entre os dois, vantagens e desvantagens. Utilizando o mesmo exemplo, fica muito mais claro. Inclusive, você vai ver aonde é melhor de fazer no cenário que a gente está utilizando nesse momento. Mas o que a gente vai fazer aqui? Eu vou utilizar o mesmo padrão hierárquico que eu desenhei aqui só que aqui no cenário mais simples é um exemplo eu vou fazer o seguinte eu vou utilizar inclusive o mesmo conceito do nosso capítulo anterior de multi cluster eu vou pegar a nossa aplicação, WebColor, e eu vou colocar ela para rodar em dois ambientes Kubernetes diferentes.

**[01:08]** Então eu vou criar aqui WebColor para rodar no cluster 0.1.1, certo? E também vou fazer a mesma coisa aqui para rodar no ambiente 0.2. Então eu vou utilizar duas applications da mesma forma que a gente fez antes. Mas agora, o que eu vou fazer? Eu vou utilizar aqui uma outra application que vai ser a application WebColor. E aí vai ficar muito mais fácil de gerenciar a orquestração dessas minhas duas applications no Argo CD. Então, vamos lá. O que eu vou ter que ter aqui para poder rodar esse ambiente, para rodar esse cenário?

**[01:55]** Primeira coisa, eu preciso ter três clusters Kubernetes, como eu tinha no cenário anterior. Você pode criar no AKS, no EKS, DigitalOcean, tanto faz. Eu vou colocar o link aí também de novo da DigitalOcean. E local, mesma coisa. Você tem que ter como requisito aí comunicação de rede entre os clusters Kubernetes. Eles precisam ser acessíveis. Aqui no caso, eu já tenho o Ard aqui ó com os dois clusters aqui configurados então faz aí a configuração também qualquer dúvida é só você voltar lá no capítulo e aqui deixa eu ver não tenho nenhuma application e só para você ver aqui eu tenho aqui o contexto com os três clusters Kubernetes, certo? Deixa eu ver aqui, beleza, vamos lá, aqui ó, fork do projeto original, que eu vou colocar aí embaixo também, aqui, K8S Deployment do WebColor.

**[03:10]** Então, a gente vai utilizar aqui essa estrutura que a gente já utilizou aqui em vários outros capítulos do curso. Outro ponto importante também é o seguinte, eu vou precisar aqui de um outro repositório e aí eu criei aqui o aula app of apps você pode colocar o nome que você quiser porque isso vamos pensar que o seguinte vamos voltar aqui para o nosso desenho cara eu tô querendo fazer o depoio do web color é depoido da nossa aplicação web color que tá aqui no repositório WebColor aqui né aqui no WebColor deploy mas é uma boa prática você pegar aqui a definição das suas applications e colocar em um outro repositório então esse carinha aqui né essa definição aqui, deixa eu colocar ele aqui para trás.

**[04:07]** Esses carinhas aqui, eles vão ficar em um repositório Git app of apps. E aí essa application aqui e essa aqui, elas vão apontar lá para o outro repositório, que é o repositório WebColor. Sacou? Aqui, ele vai trabalhar dessa forma aqui. Então, eu tenho aqui tudo organizado. Eu vou ter o repositório para as minhas applications e o repositório para a minha aplicação em si ou para as minhas aplicações não coloca tudo no mesmo repositório não que senão fica uma bagunça então vamos começar aqui eu vou fazer o seguinte aqui como eu vou testar local na estrutura da application e tudo mais eu vou pegar aqui esse meu repositório e eu vou executar aqui um git clone.

**[05:07]** Então, git clone, vou colocar aqui. Você vai utilizar aí o repositório que achar melhor, que for melhor aí para você. E eu vou fazer o seguinte, eu no meu repositório e vou abrir aqui o vs code para começar a editar então o primeiro ponto eu vou criar aqui primeiro para testar o repositório com as applications do meu projeto onde eu vou rodar a minha aplicação então eu vou colocar aqui o web color ou então o web colors vamos dizer assim e vou fazer o seguinte vou colocar aqui o arquivo é ep botar aqui só ep é botar aqui app web color, botar app wc e eu vou botar cluster01.yml, certo? Ok. Aí fiz isso, vou fazer aqui, primeiro vou botar aqui o application e aí eu vou criar aqui a minha estrutura de application. Eu vou fazer o seguinte, eu vou copiar e colar aqui um YAML pronto Porque isso aqui a gente já fez, cara Eu estou careca de fazer aqui essa application aqui com vocês Então eu vou copiar e colar Vou deixar essa estrutura aí para vocês utilizarem como exemplo também então eu vou colocar aqui ó webcolor k8s1 que vai ser a nossa o nosso primeiro cluster ou vou botar aqui seguindo o padrão que eu

**[06:56]** botei aqui no arquivo vou botar o cluster um dessa forma aqui eu vou só confirmar aqui o repositório ver se ele tá com repositório correto Ok no caso aqui ó ele tá HTTPS beleza E aí eu vou colocar path não vai ser aqui o k8s vai ser o não vai ser o k8s sim que eu vou estar apontando para cá beleza aí começa a com trabalha com vários repositórios é assim já às vezes uma confusão normal e aqui eu vou botar para o web color beleza na unem space vou apontar aqui pro meu serve que no caso não vai ser esse eu vou pegar o server correto vamos lá deixa eu pegar aqui em séries cluster vou botar aqui no k8s muito vou pegar esse carinha aqui vamos lá ok vamos lá aqui o project vai ser o default não vou mexer aqui em project não faz sentido colocar nesse escopo aqui mas você pode trabalhar com project da mesma forma e aqui beleza sync options sync policy tudo certo e aí vamos lá vamos testar esse carinha Eu vou fazer o seguinte Eu vou executar ele aqui RS WebColors E aí eu vou aplicar aqui Kubectl Apply Menos F Aqui vamos ver o que vai acontecer

**[08:39]** Beleza? Deixa eu até ver se eu estou no contexto certo Estou aqui Você tem que estar no cluster aula para ele funcionar. E aí vamos lá. Funcionou. Então ele começou aqui a fazer a sincronização. Certo? Beleza. Está aqui criando. E agora eu vou fazer a mesma coisa aqui para o cluster 2. Então eu vou basicamente copiar e colar. Então vamos lá vem aqui beleza vamos só mudar aqui para o dois Ok aqui eu vou mudar para o dois também e agora eu também vou mudar aqui o nome do cluster beleza clusters aqui dois Ok E aí vou jogar para cá, opa, faz certo que dá certo, ok, certinho, então agora aplicando aqui de novo, ele vai criar uma outra aqui, application. Ok?

**[09:45]** Certo? Olha lá. Beleza. Está aqui dessa forma. Só que, o que acontece aqui? Essas duas applications foram criadas. Estão aqui funcionando. Mas ninguém gerencia elas. E concorda comigo que, mesmo que sejam applications diferentes, elas estão no mesmo contexto porque é a mesma aplicação, só que eu estou rodando num ambiente diferente. Porque eu estou trabalhando com ambiente multicluster, multiregião e por aí vai. Mesmo conceito lá do capítulo de multicluster. E aí, o que acontece? Agora a gente vai botar o app of apps aqui em ação. Para quê? Para eu ter aqui uma application para poder gerenciar essas duas aqui.

**[10:35]** Porque a qualquer momento eu posso chegar aqui. Kubectl. Delete. Application. Vira aqui. cl delete na application vir aqui na vir aqui assim menos n argo cd e cara deletar ali a application e cara ela não vai voltar lá foi foi embora não vai voltar então aqui eu não tenho um gerenciamento dessas applications aqui e elas fazem parte da mesma solução que eu posso fazer aqui mesma coisa e aí já era então vamos criar aqui o app of apps para criar essa estrutura estrutura que hierárquica. E aí, para isso, vamos fazer o seguinte. Eu vou colocar aqui no repositório, vou botar aqui junto no meu repositório, uma nova application. Então, vamos lá.

**[11:35]** Deixa eu criar aqui dessa forma. Deixa eu pegar aqui. Eu vou criar aqui do lado de fora. Eu vou botar aqui app web colors dessa forma aqui ok app colors.yaml e aí eu vou fazer o seguinte eu vou pegar aqui uma mesma estrutura de application vou até pegar essa aqui mesmo tá vou pegar essa uma mesma estrutura de application. Vou até pegar essa aqui mesmo. Vou pegar essa aqui que a gente está utilizando. E aí eu vou fazer o seguinte. Eu vou alterar aqui o repositório. Por quê? Porque esse repositório aqui é o repositório da aplicação WebColor.

**[12:23]** Eu quero botar para esse repositório aqui é o repositório da aplicação WebColor. Eu quero botar para esse repositório aqui. O mesmo repositório, na verdade, que vai estar o arquivo dessa application. Então, eu vou vir aqui e vou pegar a URL desse repositório aqui. Então, no caso, vai ser o HTTPS, diretório aqui então no caso vai ser o https aula ep of apps certo dessa forma aqui ok E aí o pep aqui na verdade, o que eu vou fazer? Eu vou colocar aqui no próprio cluster Kubernetes que tem o Argo CD.

**[13:12]** Porque esse cara aqui eu quero aplicar no cluster Kubernetes do Argo CD. Eu não quero aplicar nos outros clusters Kubernetes. Por quê? Porque vão estar as aplicações. Esse cara aqui, ele não vai gerenciar a aplicação, ele vai gerenciar as minhas applications aqui. E então, agora, o que eu vou fazer? Eu vou pegar aqui o endereço, aqui do cluster local, aqui, dessa forma. Vamos lá, aqui, faz certo, dá certo. Se não não dá ruim aqui né E aí beleza outro ponto importante aqui também é claro na botar aqui ao invés de nem Space webcorp vou botar o argo CD porque as applications precisam estar no nem Space argo CD E aí ok ó eu botei o prune botei o self-help botei aqui tudo que é necessário E aí agora quel, e aí ele vai aplicar aqui.

**[14:33]** Ok, aplicou, vamos ver o que vai acontecer aqui. Ele vai dar erro, ele está aqui com erro. Por quê? Porque eu criei todas as applications, apontei lá para o repositório mas se eu olhar aqui a application aqui na verdade o repositório aqui que a application tá apontando não tem nada porque eu fiz tudo aqui local tá tudo aqui no meu vs code então agora eu vou fazer Então vem aqui, ó Commit App Off Opa App Off Apps Certo? E aí, beleza Adicionei aqui Do um commit Vou subir esse cara Vamos lá, ele vai pedir aqui minha senha Certo?

**[15:23]** Aí pediu de novo aqui A minha senha certo e aí pediu de novo aqui a minha senha ok e aí agora eu tenho vamos configurar o repositório vamos lá aqui ó tá tudo aqui e aí agora vamos fazer o seguinte vamos ver aqui como é que ficou vou fazer aqui o refresh vamos lá, refresh aqui do meu apps, e aí vamos lá, dou um close aqui, e olha lá olha só que interessante, ele criou aqui já o meu webcolor de novo, tá aqui e agora deixa eu ver aqui novamente ah, o que eu fiz ali fiz beste Ah, o que eu fiz ali? Hum, fiz besteira O que eu fiz aqui? Eu, deixa eu ver aqui a nomenclatura Eu não alterei o nome, vamos lá Tá aqui, ó, ele tá com o cluster 1 Então, na verdade, aqui, ó, o cluster 1, né, tá com a aplicação Deu erro aqui, deu uma recursividade louca aqui Então, aqui, aqui ó web colors aqui eu vou na verdade botar web colors né faz certo que dá certo eu vou até botar aqui ó web colors eu vou deixar isso no vídeo para vocês verem o perigo que é o copy paste que, tem que tomar cuidado com isso, então eu vou renomear aqui o web colors, certo?

**[16:48]** e agora eu já vou aplicar aqui, tá? kubectl, apply de novo aí ele vai criar ali, beleza, não tem problema e aí eu já posso subir aqui pro repositório beleza e aí eu vou subir aqui esse cara, git push, para subir lá, aqui, beleza? E aí vamos lá, vamos voltar aqui para as minhas applications, e aí eu tenho aqui o cluster 1, vamos voltar aqui para o principal, e agora tá tudo certo. Eu tenho aqui o cluster 1, vamos voltar aqui para o principal e agora está tudo certo. Eu tenho aqui o WebColors, que é a minha application que gerencia aqui as outras duas. Se eu entrar aqui no WebColors, eu tenho o WebColors, que é a application gerenciando as outras duas applications.

**[17:38]** Eu posso, inclusive, acessar aqui, certo? E ele já me direciona direto para a application que ele está orquestrando lá que eu cliquei. Ou eu posso acessar por aqui também. Eu posso navegar por aqui. E aí, agora tem um pulo do gato. Se eu vir aqui agora e executar kubectl delete application colocar aqui o nome da application, qualquer uma das duas né eu pegar aqui ó o web color cluster um e executar aqui excluir vamos lá e menos n argo cd vamos lá deixa eu até colocar aqui ó a application aqui do lado aqui a janela aqui no fundo Para a gente ver o que vai acontecer Vou botar aqui embaixo e vou executar Eu executo o Alderite O que vai acontecer?

**[18:33]** Ele vai deletar Só que essa minha Application aqui, o WebColors Ela está gerenciando Aqui a aplicação O WebColor Cluster 1. Então ele não deixa excluir. Se eu der um refresh. Ele já criou novamente. Inclusive ele botou aqui. Alguns segundos atrás. E vou fazer aqui a mesma coisa com o 2. Você vê que não deu nem tempo de atualizar a tela. Foi muito rápido. Deixa eu agora limpar aqui. E agora eu vou botar aqui o 2. E aí vamos ver o que vai acontecer aqui. Está com 19 minutos. Vamos executar aqui. Vamos lá. Olha lá. Ele deletou e criou de novo. Então agora eu tenho essa proteção extra aqui em relação às duas applications.

**[19:24]** Aí você pode estar falando, pô Fabrício, mas se eu deletar essa application aqui principal? Aí realmente já era. Mas você consegue criar práticas aqui com pipelines para poder executar, atualizar, que tenha ali o controle dessa application. E aí você vai gerenciar uma application só. Você vai cuidar de uma application só em relação a isso. Não precisa cuidar de todas porque uma vai cuidar das outras. E aí caso eu faça uma alteração no repositório. Vamos ver aqui o que vai acontecer. Vamos lá. Vai acontecer a mesma coisa que aconteceu lá no capítulo de multiclusters. Se eu vir aqui agora. Faço aqui um commit, beleza né, vem aqui dou um refresh certo, e ela vai aplicar aqui nos dois ela já está fazendo aqui a sincronização então aqui não vai afetar essas duas applications na verdade eu vou ter um gerenciamento a mais porque, inclusive eu posso. Na verdade, eu vou ter um gerenciamento a mais. Por quê?

**[20:26]** Inclusive, eu posso fazer o seguinte. Eu posso pegar aqui. Vamos fazer um teste. Eu vou simular aqui eu criando mais uma application. Na verdade, eu vou criar mais uma application. Mas como eu não tenho outro cluster, eu vou fazer o seguinte. Eu vou criar aqui uma 3. Certo? Vou criar aqui um 3. Vou mudar aqui aqui uma 3, certo? Vou criar aqui um 3. Vou mudar aqui para o 3, porque vamos fazer certo, para dar certo. E aqui eu vou fazer o seguinte, eu vou criar aqui um outro webcolor, aqui o namespace, eu vou criar aqui um webcolor cluster 3, para poder fazer aqui no mesmo cluster, mas só mudando aqui o namespace Para ser realmente um outro deploy E aí agora Eu vou fazer o seguinte Vou botar aqui app3 E eu vou subir esse cara Vamos lá Poderia até ter feito direto lá na aplicação Mas não tem problema Git push Beleza Vou subir aqui E aí vamos ver o que vai acontecer, eu adicionei aqui no repositório mais um cluster, se eu vir aqui agora, óbvio, aqui ainda não está, porque tem aquele período, 3 minutos, poderia fazer o webhook e tudo mais, mas se eu fizer aqui um refresh vamos ver o que que vai rolar fiz aqui o refresh e ela ele foi lá e criou porque eu adicionei mais uma aplicação no repositório e cara deu tudo certo a lá porque eu tenho aqui o app of apps eu tenho uma application que gerencia aqui as outras applications de forma hierárquica. Então, imagina esse cenário com os seus microserviços.

**[22:07]** Aqui pode ser um microserviço de produto, aqui pode ser um carrinho de compras, aqui um de pedido, e aqui a sua solução de e-commerce. E aí, dessa forma, você tem uma forma de orquestração muito mais eficiente. Mas, o que acontece aqui com o App of Apps? Quando a gente trabalha com vários microserviços diferentes, é legal, porque eu tenho que ter aqui realmente várias applications diferentes. Mas esse cenário aqui que a gente está trabalhando, onde eu estou fazendo aqui o deploy da mesma aplicação em vários ambientes diferentes, em clusters diferentes, em names em namespace diferentes já não é tão eficiente assim porque porque acaba que eu tenho na verdade aqui é uma repetição de arquivos os arquivos são praticamente iguais E aí eu só tenho que alterar aqui alguns valores só tenho que alterar aqui praticamente o cluster e o namespace e aí acontece que pra gerenciar também fica ruim porque eu acabo tendo que fazer copy and paste e acaba acontecendo aqui os problemas que aconteceram aqui comigo por conta de ficar copiando e colando e aí pra cenários assim onde eu vou colocar basicamente a mesma aplicação utilizando parâmetros diferentes eu tenho um outro cara que pode me ajudar que é o Application Set que a gente vai ver agora

---

← [O que é o App of Apps ?](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a02-o-que-e-o-app-of-apps.md) · [ApplicationSet - Introdução](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a04-applicationset-introducao.md) →
