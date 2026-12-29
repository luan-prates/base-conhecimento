---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 2
titulo: "Namespaces - Introdução"
duracao: "08:07"
status: transcrita
conteudo_id: 727
video_id: "812653ee-c224-4cf0-8dc9-64ba3bf9fd7f"
temas: []
---

# Namespaces - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a01-introducao.md) · [Namespace - Criação](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a03-namespace-criacao.md) →

## Transcrição

**[00:00]** vamos lá para começar aqui vamos falar sobre namespace o que que é namespace no cluster kubernetes você que já tá estudando aí com tênis que assistir os nossos cursos de doc que já entende o módulo do kernel do Linux lá namespace onde você consegue executar um processo dentro do outro deve ter pensado nesse cara logo que eu falei aqui sobre namespace. O conceito é parecido, mas no Kubernetes namespace tem ali uma abrangência maior, certo? O namespace no Kubernetes é utilizado para criar clusters Kubernetes lógicos dentro do nosso cluster Kubernetes físico. Hum, Fabrício, ficou meio esquisito. Vamos lá, vamos entender isso aqui. Vamos ilustrar aqui melhor.

**[00:48]** Eu vou ter aqui um clúster kubernetes. Eu tenho aqui o meu clúster que eu criei aqui pra executar as minhas aplicações. E é o que acontece. Putz, eu vou rodar aqui dentro do meu clúster os meus pods. Deixa eu desenhar aqui fora pra ficar melhor aqui de colocar aqui dentro depois vou colocar aqui verde mas eu vou começar a rodar vários pods dentro do meu cluster kubernetes e aqui dentro do cluster eu vou ter diversos pods diferentes é lógico tem um deployment replica 7 mas vamos ilustrar aqui só com os pods mas eu vou ter vários pods diferentes rodando dentro do meu cluster. Eu vou ter aqui a aplicação de carrinho de compra, por exemplo, vamos simular aqui que seja um e-commerce.

**[01:34]** Eu vou ter aqui o meu carrinho de compras. Eu posso ter o meu carrinho de compras homologação e produção rodando ao mesmo tempo, com versões diferentes, sendo utilizado por equipes diferentes, um está em produção, o outro não está. Eu posso ter aqui também o meu serviço de listagem de produtos, e por aí vai. Ou seja, eu tenho, cara, diversos processos rodando dentro do meu crosta Kubernetes, com ambientes e versões diferentes e cara concorda comigo que conforme a gente vai tendo essa complexidade fica difícil de gerenciar é aí que entra o namespace tudo isso aqui tá rodando no meu cluster kubernetes físico né meu como serviço lá do AKS e AKS, no meu cluster Kubernetes on-premise, rodando aqui nos meus nós e tudo.

**[02:29]** E aí, com o namespace, eu consigo criar aqui separações lógicas dentro do meu cluster Kubernetes físico, por isso que eu falei aqui que é uma separação lógica em um ambiente físico, porque não deixa de ter aqui as minhas máquinas. E dentro de cada namespace, eu consigo agrupar, logicamente, cada um dos meus pods ou dos meus objetos do Kubernetes. Eu não vou ter só o pod aqui separado dessa forma. E aí eu consigo ter vários, entre aspas, estou deixando aqui bem claro que não são clusters Kubernetes separados, mas é como se eu tivesse vários clusters Kubernetes dentro do meu cluster Kubernetes principal.

**[03:17]** Então, o namespace é a forma que eu tenho para agrupar os meus objetos e recursos do Kubernetes de forma que eu consiga isolar eles e dar permissões corretas para os usuários e também separar os recursos computacionais de forma adequada. Então, aqui eu posso ter um namespace para produção, para o meu ambiente de produção, para o meu ambiente de homologação. Posso ter aqui para homologue. Eu posso ter aqui também para desenvolvimento ou um outro serviço. Como por exemplo aqui a listagem de produtos. E aí como você vai utilizar o namespace para separar?

**[04:03]** Aí depende das regras e o processo da sua empresa. Você pode utilizar para separar ambiente de homologação e produção, você pode separar por projeto, você pode separar por squad, tudo isso depende, mas o namespace vai te dar a opção de fazer essa separação lógica dentro do Cluster Kubernetes. E aí você vai dar o acesso correto, você vai dar a limitação de acesso correto e vai ser muito mais simples de você gerenciar o seu ambiente utilizando o namespace, certo? Bom, por padrão, você vai ver que no Kubernetes eu já tenho alguns namespaces. Eu criei aqui o Cl cluster Kubernetes utilizando o K3D. E eu posso utilizar aqui o kubectl get namespace para listar aqui os namespaces no meu cluster.

**[04:55]** E você vai ver que eu já tenho alguns. O default é o namespace padrão. Toda vez que eu crio um objeto no Kubernetes, um pod, um service, um deployment, um repcasset, e eu não especifico um namespace, ele vai ser criado dentro do default. Não é uma boa prática você utilizar o default, porque ele é o default. O correto, né, você fazer no seu ambiente, é você sempre criar namespaces para você separar cada objeto que você vai criar. Então, putz, eu vou criar, por exemplo, o kubnews, que a gente está utilizando aqui como exemplo no curso. Eu vou criar lá um namespace kubnews para executar ali tudo que é referente ao kubnews.

**[05:43]** Se eu tiver kubnewsus produção uma oração eu vou fazer a mesma coisa separar assim os meus ambientes não coloque os seus objetos no nem espécie de fogo não é uma boa prática você fazer isso certo eu tenho aqui o cubista em o cubista em ele é o namespace onde executado todos os objetos criados pelo kubernetes que executam aí é processos de gerenciamento do kubernetes então qualquer processo que está sendo executado nos seus pods na infraestrutura aqui do kubernetes vai estar sendo executado aqui no kubisystem vou mostrar aqui para você fica até melhor de te dar um exemplo. Eu vou pegar aqui, executar um kubectl get all e vou especificar que eu quero utilizar o namespace kubisystem. É assim que eu faço para especificar o namespace que eu vou utilizar. Eu passo aqui o "-n". Se eu executar, olha só que legal. Eu vejo vários elementos que fazem parte do sistema do Kubernetes.

**[06:48]** Eu tenho aqui o CoreDNS, eu tenho aqui o Metric Server, eu tenho o Traffic. Todos esses caras, eles fazem parte do sistema do Kubernetes. Então, todos eles vão estar rodando aqui nesse namespace. Então, tá vendo? O próprio Kubernetes, ele tem a sua forma de organização com os namespaces. Então, cara, faça isso também, beleza? O kubepublic serve para você colocar objetos que são de acesso público. Ele não é muito utilizado, certo? E o kubenoadnese, ele roda aqui objetos para gerenciar a saúde dos seus pods, seus containers. Ele é utilizado pelo kubelet para armazenar as informações de vida dos containers e enviar para o control plane, certo?

**[07:40]** Então, você não vai utilizar esse cara aqui. Você normalmente vai criar os seus namespaces e vai verificar aqui informações no kubisystem quando você tiver que fazer manutenção no seu cluster kubernetes. Então é importante você ver que já existem esses quatro namespaces aqui. E agora eu vou mostrar para você como criar e trabalhar com os namespaces.

---

← [Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a01-introducao.md) · [Namespace - Criação](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a03-namespace-criacao.md) →
