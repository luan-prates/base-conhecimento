---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Primeiros passos no ArgoCD"
aula: 3
titulo: "Primeira Application pela Interface Web"
duracao: "08:17"
status: transcrita
conteudo_id: 1066
video_id: "91afb35e-a6ee-4e45-9991-bf571270db2b"
temas: []
---

# Primeira Application pela Interface Web

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Primeiros passos no ArgoCD](dp18-m03-primeiros-passos-no-argocd.md)

← [Conceitos Básicos do ArgoCD](../m03-primeiros-passos-no-argocd/dp18-m03-a02-conceitos-basicos-do-argocd.md) · [Gerenciando a minha Application](../m03-primeiros-passos-no-argocd/dp18-m03-a04-gerenciando-a-minha-application.md) →

## Transcrição

**[00:00]** Bom, então agora vamos começar aqui a rodar a nossa aplicação de forma gerenciada no Argo CD, criando a nossa application. E aí, para isso, eu vou compartilhar aqui a minha tela e a gente vai trabalhar aqui com a interface do Argo CD. Assim de cara, quando a gente entra na interface do Argo CD, você vê aqui essa aba de applications, que é justamente todas as applications que eu tenho aqui sendo gerenciadas pelo Argo CD. Aqui eu tenho a parte de settings, onde eu consigo fazer algumas configurações, dados do usuário, documentação, que vai me direcionar aqui para os links de documentação, mas o que importa aqui para a gente é a interface de application.

**[00:50]** E aqui você vê que eu tenho um botão onde eu posso criar um novo app, criar uma nova application, fazer a sincronização dos apps, das applications e fazer um refresh aqui nas aplicações. Primeira coisa que a gente vai fazer aqui vai ser criar a application. Ah, Fabrício, mas a gente vai fazer aqui pela interface web, não dá para fazer com manifesto? Dá, mas calma, vamos passo a passo ver aqui pela interface. E assim que eu boto para criar uma application, ele vai perguntar qual é o nome da aplicação eu no caso aqui vou utilizar o nome web color certo vou botar aqui para rodar uma aplicação simples que é uma página web com fundo é azul e verde você já deve conhecer mas vamos utilizar esse cara como o primeiro exemplo.

**[01:45]** Então o nome vai ser WebColor. E agora, aqui tem um outro ponto muito importante. Toda application é vinculada a um projeto. E no projeto eu consigo colocar limitações, eu consigo criar políticas para criar applications. Mas depois eu vou falar sobre isso no gerenciamento mais avançado mas agora eu vou trabalhar aqui com Project name default vou botar no projeto default aqui a minha application é aplicação é outro ponto importante que eu preciso definir é o sync policy. Qual vai ser a política de atualização, de sincronização da minha application? Nesse momento aqui, nesse momento inicial, eu vou colocar aqui como manual, ou seja, eu vou ter que manualmente definir a sincronização da minha application.

**[02:41]** Então, aqui eu também não vou colocar mais nada, sync options, eu não vou entrar aqui nesses detalhes. A gente vai ver isso depois. A gente vai pular aqui direto para o SERS. Qual é a base de verdade? Qual vai ser a base para que eu crie essa application? A partir de onde eu vou saber o que deve ser criado e gerenciado nessa aplicação esse é o objetivo do SUS e aí faz todo sentido o seu se pedir é um repositório Git certo e eu posso vir aqui ó e trabalhar com outros também ó Git ou realmente eu posso selecionar aqui quando a gente for trabalhar com realmente você vai ver que eu posso botar um repositório do Helm, mas aqui a gente vai trabalhar com o Git e eu no caso, eu tenho aqui já o repositório que a gente vai utilizar, que é aqui do kubedev web page deploy, e como eu pretendo fazer aqui algumas alterações eu vou fazer o alterações eu vou fazer o seguinte, eu vou fazer um fork desse projeto aqui pra minha conta, opa, fiz errado, deixa eu pegar aqui o outro navegador faz certo que dá certo, né então aqui ó, beleza, agora eu tô aqui na minha conta, eu vou fazer aqui um fork, vou botar aqui na minha conta, aqui no caso aí já diz que tem um carinha, não tem problema, então eu vou botar aqui nessa minha outra conta, VeroneseDev, beleza, e eu vou fazer aqui o fork, criar aqui o fork desse projeto, beleza. Ele vai criar aqui pra mim.

**[04:26]** Certo? Beleza, criou. E eu não vou nem fazer clone aqui pra minha máquina, nada disso. Eu posso editar aqui, direto pelo editor. Mas agora eu vou pegar essa URL, deixa eu abrir aqui pra acessar o repositório, eu vou pegar a URL desse projeto aqui em code, vou utilizar o HTT eu vou botar o red mesmo e aqui o pef é o caminho qual é o diretório que eu vou ter ali todos os meus arquivos de manifesto que o água se de vai aplicar então aqui voltando lá no nosso repositório eu vou definir que é o K8S, é o diretório K8S, que é onde tem aqui o meu arquivo de deployment, tá aqui dentro, que é exatamente o que a gente vai aplicar, o que a gente vai rodar aqui no cluster Kubernetes.

**[05:36]** Então, agora eu vou colocar aqui o K8S, e aí beleza, depois que eu definir aqui o source, qual vai ser a base que eu vou utilizar aqui para criar as minhas aplicações, para criar o deploy aqui da minha aplicação, definir aqui o path e tudo mais, eu preciso definir o destino, aonde que eu vou aplicar esse deploy, que eu vou gerenciar essa application. Qual cluster Kubernetes esse cara vai ser criado e eu vou gerenciar? Como a gente está trabalhando aqui com um cluster Kubernetes, com o Argo CD aqui rodando, eu vou definir aqui o que vai aparecer, que é o Kubernetes default.svc, que nada mais é que o endpoint desse próprio cluster kubernetes.

**[06:29]** Agora, eu posso colocar outros clusters kubernetes? Eu posso criar um outro cluster kubernetes e apontar para esse cluster? Posso, sem problema nenhum. A gente vai ver como fazer isso quando quando tiver falando sobre multi clusters mas aqui vamos trabalhar com esse cluster kubernetes mesmo é outro ponto também importante é o name Space na a criação de um name Space onde é que eu vou botar essa aplicação qual o name Space que eu vou trabalhar no caso aqui eu vou eu vou colocar aqui já um namespace, vou botar aqui o webcolor, mas eu poderia criar aqui o default. Fabrício, eu tenho que já ter esse namespace criado? Ele cria para mim? Então, depende da configuração que você faz.

**[07:17]** Aqui, vamos deixar desse jeito mesmo e ver o que vai acontecer. Então, aqui em seguida, eu tenho outras configurações de diretório, que eu estou configurando aqui baseado em diretório. E aí pergunta, você quer trabalhar com recursividade de diretório? Você quer incluir ou excluir arquivos? Eu não vou entrar nesse nível de detalhe aqui. Eu quero mostrar aqui para você agora o básico. Então, vamos deixar aqui dessa forma, beleza vem aqui, vou criar esse cara, e olha lá ok, ele criou aqui pra mim a minha application, a minha primeira application, tudo isso de forma visual, utilizando aqui a interface agora que a gente tem criado aqui de forma visual utilizando aqui a interface.

**[08:10]** Agora que a gente tem criado aqui a minha application, vamos navegar por essa application e entender mais como é que eu faço esse gerenciamento inicial.

---

← [Conceitos Básicos do ArgoCD](../m03-primeiros-passos-no-argocd/dp18-m03-a02-conceitos-basicos-do-argocd.md) · [Gerenciando a minha Application](../m03-primeiros-passos-no-argocd/dp18-m03-a04-gerenciando-a-minha-application.md) →
