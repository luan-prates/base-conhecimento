---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Introdução GitOps"
aula: 3
titulo: "O que é GitOps"
duracao: "08:56"
status: transcrita
conteudo_id: 1046
video_id: "06851065-397d-4ee7-a590-9c641fa5c862"
temas: []
---

# O que é GitOps

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Introdução GitOps](dp18-m01-introducao-gitops.md)

← [Introdução](../m01-introducao-gitops/dp18-m01-a02-introducao.md) · [GitOps vs CI/CD](../m01-introducao-gitops/dp18-m01-a04-gitops-vs-ci-cd.md) →

## Transcrição

**[00:00]** Afinal de contas, o que é GitOps? GitOps é um conjunto de práticas que tem como objetivo utilizar os recursos de armazenamento, gerenciamento de código e fluxo de desenvolvimento de software também para entrega de infraestrutura e também das nossas aplicações. Basicamente, com GitOps eu estou utilizando repositórios Git também no meu fluxo de operação, para a criação dos meus recursos de nuvem, para fazer o deploy das minhas aplicações, porque hoje quando a gente fala em criação de pipelines, automação, DevOps, criação de recursos na nuvem, deploy, tudo utiliza código também. Eu tenho o manifesto do Kubernetes, eu tenho o colpose do Docker, eu tenho o código Terraform, eu tenho o YAML também no Ansible, tenho o crossplane, enfim, cara, hoje tudo a gente utiliza código também para infraestrutura e para cloud.

**[00:57]** E por que não utilizar as boas práticas de armazenamento e gerenciamento de código como os commits no Git, os fluxos de trabalho como GitFlow, GitHubFlow, e por aí vai também para entregar infraestrutura e deploy. Total sentido. E aí dessa forma eu consigo ter a rastreabilidade que o Git me dá, porque eu consigo ter ali todo o histórico de commit, eu consigo ter esse fluxo de desenvolvimento e eu consigo garantir a minha fonte única de verdade. O que é isso, Fabrício? Eu passo a ter ali tudo o que está sendo executado no meu ambiente declarado no repositório Git. Então, eu passo a utilizar uma criação declarativa para utilizar todo o poder do Git.

**[01:50]** Eu vou declarar tudo no meu repositório e a ferramenta só vai ver o que vai ser criado, o que foi alterado e vai aplicar ali no meu ambiente. Então eu consigo ter muito mais eficiência nessa minha entrega. ter muito mais eficiência nessa minha entrega. O GitOps foi criado em 2017 pela Waveworks, que é uma empresa que já nem existe mais hoje, e GitOps tem alguns princípios. Primeiro princípio é a criação declarativa, onde o estado desejado da minha aplicação deve ser feito de forma declarativa. Como eu já falei antes, o que é essa criação declarativa? Quando eu trabalho com o Kubernetes, eu vou utilizar o arquivo de manifesto, onde eu vou declarar todos os objetos que eu quero que sejam criados, como, por exemplo, deployment, service, pod e tudo mais.

**[02:44]** E tudo isso, o cluster Kubernetes vai receber essa declaração e vai fazer ali a criação. Eu não trabalho de forma imperativa, onde eu executo um comando que eu faço ali a solicitação de criação de um recurso. Eu digo o estado que eu quero e a ferramenta cuida para mim. Isso é a forma declarativa. E isso é um princípio básico para se trabalhar com GitOps. Outro ponto importante aqui é o versionamento e a imutabilidade. Ou seja, o armazenamento do meu estado ali da aplicação, Essa forma declarativa que eu estou trabalhando, ela deve ser versionada, ou seja, eu tenho que ter o controle de versão e ela deve ser imutável.

**[03:30]** O que é imutável? Para eu alterar o estado desejado, para eu alterar ali a declaração dos meus recursos, da minha aplicação, eu preciso criar uma nova versão. Eu não consigo alterar uma versão que já existe. Esse é o princípio da imutabilidade. Quando eu quero alterar algo, eu crio uma nova versão. E isso o repositório Git já dá para a gente. Eu não consigo alterar um commit depois que ele já foi criado. Para alterar qualquer código que esteja nesse commit, eu tenho que criar um novo commit com as alterações. Então, eu tenho o versionamento e eu tenho também a imutabilidade. Outro ponto importante, outro princípio, é o pool automático.

**[04:16]** O que é isso? O agente que vai trabalhar ali, que vai fazer a execução das práticas de GitOps, que vai fazer a sincronização desse estado que eu quero que esteja no meu ambiente, ele deve fazer isso automaticamente. É o agente de GitOps, o agente de execução, que vai sempre obter esse código e aplicar no meu ambiente, alterando o estado caso seja necessário. E um outro ponto importante é a reconciliação contínua. O que é a reconciliação contínua? É que a minha ferramenta de GitOps, o meu agente de GitOps, ele deve continuamente verificar se teve alteração no estado do meu ambiente comparando com o estado desejado do meu repositório Git.

**[05:08]** Por que isso? Vai que alguém faz uma alteração que não foi feita ali no meu repositório Git. Simplesmente foi lá, Kubectl, a praia alterou e, cara, mudou o meu ambiente. A ferramenta deve sempre fazer ali a reconciliação contínua, verificar o estado e fazer o apply alterando caso seja necessário. Então, esses são os princípios básicos e por conta disso, eu tenho uma série de benefícios. Primeiro, eu tenho, como eu já disse, a fonte única de verdade. Tudo que está rodando no meu ambiente está no repositório Git. Então, se eu tiver que replicar esse estado, é muito mais simples. Se o meu cluster Kubernetes cair, eu precisar criar outro no lugar com tudo que eu tenho no ambiente, é muito mais simples de fazer. Por quê? Aplica o que está lá no repositório Git. Ele vai lá e faz isso para você de uma forma muito mais rápida, eficiente e versionada.

**[06:05]** Além disso, eu tenho segurança no meu ambiente final, porque quando eu estou trabalhando com uma pipeline, ou quando eu tenho que aplicar isso de forma remota, eu tenho que aplicar isso no meu cluster Kubernetes, utilizando aqui o meu próprio terminal e por aí vai, as credenciais de acesso do cluster Kubernetes estão ou na minha pipeline ou aqui no meu ambiente onde eu preciso executar o comando. E quando a gente fala em GitOps, principalmente aqui no Argo CD, que eu vou mostrar aqui no curso, você, na verdade, vai ter todas as credenciais direto no cluster Kubernetes, porque o agente, o Argo CD, ele é que vai aplicar essas alterações, ele já vai estar sendo executado no cluster Kubernetes.

**[06:57]** Então, não preciso me preocupar com as credenciais sendo cadastradas, registradas ali em lugares diferentes. E correr o risco de alguém pegar essas credenciais e fazer ali alguma besteira. Eu tenho a consolidação constante, ou seja, constantemente o meu agente vai verificar o estado e caso alguém faça uma alteração manual que não estava prevista no fluxo de trabalho, no repositório Git, utilizando o Git Flow, GitHub Flow e por aí vai, ele vai ver que teve essa alteração, vai comparar com o repositório original, tem alteração, ele vai voltar ali para o estado desejado, que é o que vai estar no repositório Git. Além disso, eu tenho a utilização de fluxos já validados nas boas práticas de desenvolvimento e entrega de software, como o uso de pull request, uso de branch, os flows, o GitHub flow, GitHub flow, e isso faz com que eu tenha muito mais maturidade no meu processo de entrega.

**[07:59]** Além disso, eu tenho a auditoria e rastreabilidade, ou seja, já que eu estou utilizando o repositório Git, versionando ali, utilizando o commit, eu sei exatamente quais alterações foram feitas, eu sei quem fez ali cada alteração, eu tenho fluxo de aprovação, então eu tenho um controle muito melhor. Fora que eu consigo ter uma recuperação muito mais rápida em relação a desastres. Como eu já disse, repositório está ali, ou se o cluster Kubernetes cair e eu tiver que restaurar tudo que estava sendo executado nele, eu consigo apontar ali para o repositório Git e está tudo certo. Eu consigo fazer isso rapidamente. Então agora você sabe o que é o GitOps, quais são os princípios, sabe também os benefícios.

**[08:48]** Vamos entender agora onde você consegue encontrar mais informações sobre o GitOps.

---

← [Introdução](../m01-introducao-gitops/dp18-m01-a02-introducao.md) · [GitOps vs CI/CD](../m01-introducao-gitops/dp18-m01-a04-gitops-vs-ci-cd.md) →
