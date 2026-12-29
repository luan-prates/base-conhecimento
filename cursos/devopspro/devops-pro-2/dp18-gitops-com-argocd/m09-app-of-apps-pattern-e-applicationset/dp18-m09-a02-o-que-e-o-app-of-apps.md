---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "App of Apps Pattern e ApplicationSet"
aula: 2
titulo: "O que é o App of Apps ?"
duracao: "05:50"
status: transcrita
conteudo_id: 1141
video_id: "7109b9df-af49-48b5-af85-6c24bf2a26c3"
temas: []
---

# O que é o App of Apps ?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [App of Apps Pattern e ApplicationSet](dp18-m09-app-of-apps-pattern-e-applicationset.md)

← [Introdução](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a01-introducao.md) · [Exemplo Prático do App of Apps](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a03-exemplo-pratico-do-app-of-apps.md) →

## Transcrição

**[00:00]** Bom, o primeiro conceito que eu quero falar com você aqui é o padrão App of Apps. E o que é esse padrão utilizado no Argo CD? O App of Apps tem como objetivo você criar um padrão hierárquico de applications, onde você tem uma application que vai gerenciar várias applications. Basicamente, é dessa forma aqui. Deixa eu ilustrar aqui que vai ficar maneiro eu vou ter aqui ó uma application pai certo e essa application ela na verdade vai apontar para várias outras applications certo que ela vai gerenciar dessa forma aqui. E aí você tem justamente esse padrão hierárquico.

**[00:48]** E aí se você quiser alterar qualquer coisa aqui em relação a essas applications, essa application aqui ela vai ficar observando e vai fazer a alteração. E o legal também é que como você já viu aqui em capítulos anteriores, eu posso também proteger essas applications filhas caso alguém faça alteração externa. Então, se alguém for lá e tiver as credenciais, executar lá um kubectl, e alterar aqui essas applications, o self-help do Argo CD vai ser implementado, vai ser aplicado e vai voltar ao estado original do repositório.

**[01:37]** Por quê? Porque eu tenho uma application que faz esse gerenciamento. Então, basicamente, é montar uma estrutura hierárquica. E por que que esse padrão é legal? Por que que é bom você implementar dessa forma? Porque te dá uma organização clara da sua solução, do seu projeto. Por exemplo, digamos que você tenha uma arquitetura baseada em microserviços para criar um e-commerce. O seu projeto é um e-commerce e tem vários microserviços, como, por exemplo, o microserviço de produto, o de cesta de compras, o carrinho de compras e o de pedidos. E aí tudo isso vai formar o seu e-commerce. Você pode utilizar o App of Apps para montar essa estrutura de entrega baseada nessa hierarquia.

**[02:29]** Você pode, por exemplo, criar aqui essa application aqui, vai ser a sua application e-commerce. E aí essas outras applications vão ser os seus microserviços, como por exemplo aqui, produto, seus micro serviços como por exemplo aqui o produto, aqui o carrinho de compras, o carrinho e aqui seria o de pedido, vamos dizer assim. Então dessa forma você consegue gerenciar tudo basicamente utilizando essa application principal que vai orquestrar essas outras applications. E aí, digamos que depois foi criado um novo microserviço que precisa ser feito o deploy também. Você vai pegar uma nova application, declarar aqui, só que vai ser gerenciada por essa application pai e ele vai automaticamente fazer a criação e o gerenciamento a gente já viu mais ou menos aí essa implementação do app of apps lá atrás quando a gente falou sobre setup de ambiente do arco-íris de onde eu criei com você uma application para gerenciar o Argo CD e outras applications.

**[03:47]** Deixa eu voltar lá no repositório que vai ficar mais claro aqui a visualização. Deixa eu pegar ele aqui. Beleza, vamos lá. Está aqui. Opa, está aqui. Aqui, o nosso projeto Argo CD Setup, que a gente fez alguns capítulos lá no início, na verdade, o que acontece? Eu tenho aqui as minhas applications, certo? Aqui, a application do Argo CD, que vai gerenciar o meu deploy do Argo CD, inclusive está aqui, Argo CD HA, ele vai apontar para lá, para a minha aplicação, para o meu deploy. E eu tenho aqui também a minha application do WebColor.

**[04:36]** Então utilizar o padrão App of Apps me dá uma série de vantagens, como a organização clara e estruturada das minhas aplicações, o gerenciamento de dependência das minhas aplicações, porque eu consigo, com esse padrão hierárquico, gerenciar essas dependências, caso eu precise remover, precise adicionar, fica muito mais simples, e ele é ideal para ambientes onde eu tenho aplicações que dependem de outras, principalmente arquitetura baseada em microserviços. Mas você pode expandir isso também. Por exemplo, você quer colocar a sua stack de observabilidade para ser instalada no Argo CD. Você pode criar essa estrutura hierárquica com app of apps e você consegue criar uma application do Prometheus, uma application do Lock ou qualquer outra ferramenta que você esteja utilizando, um IEG e criar essa application para gerenciar todas elas, criando essa estrutura hierárquica, essa dependência, porque você está montando o seu stack de observabilidade.

**[05:44]** Cara, é sensacional o padrão app of apps e a gente vai ver na prática no próximo vídeo.

---

← [Introdução](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a01-introducao.md) · [Exemplo Prático do App of Apps](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a03-exemplo-pratico-do-app-of-apps.md) →
