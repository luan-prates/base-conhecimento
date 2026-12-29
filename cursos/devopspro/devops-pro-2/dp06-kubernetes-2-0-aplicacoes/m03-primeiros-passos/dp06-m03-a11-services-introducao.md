---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 11
titulo: "Services - Introdução"
duracao: "03:25"
status: transcrita
conteudo_id: 648
video_id: "6532b530-6e89-40c8-b23e-01ce6f9bd261"
temas: []
---

# Services - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Rollout - Prática](../m03-primeiros-passos/dp06-m03-a10-rollout-pratica.md) · [Services ClusterIP - Introdução](../m03-primeiros-passos/dp06-m03-a12-services-clusterip-introducao.md) →

## Transcrição

**[00:00]** Bom, só de bola. Então, você já conseguiu subir a sua aplicação utilizando o pod, criando seus containers dentro do Kubernetes e da maneira certa, utilizando o deployment, o replica set e também o pod, onde o pod vai executar o container, o replica set vai gerenciar os seus pods e o deployment vai gerenciar e criar os replica sets para garantir a troca de versão. Mas, faltou um ponto muito importante né daqui no nosso serviço na nossa aplicação rodando no kubernetes nós não conseguimos acessar a nossa aplicação a gente até conseguiu fazer ali na utilizando o port forward que é um recurso do Kubernetes para você fazer o redirecionamento da porta local da sua máquina com a porta do pod que você está executando no Kubernetes.

**[00:53]** Mas essa não é a forma que a gente vai utilizar no dia a dia. Para expor as nossas aplicações, para expor os nossos pods, eu tenho que trabalhar com um outro objeto do Kubernetes, que é o service. O service, ele é o ponto de comunicação com os meus pods, com as réplicas dos meus pods. Lembra que eu falei antes, lá na introdução do Kubernetes, sobre o service discovery, que é o ponto de comunicação que vai ter todos os endereços das instâncias do meu serviço e além de ter esses endereços, ele vai ser o ponto de comunicação e de recebimento das chamadas para balancear a carga entre as réplicas. É exatamente isso que ele vai fazer. Eu vou abrir aqui a ilustração e aí aqui você pode ver até um exemplo. eu tenho aqui dois pode né o melhor eu tenho três pode sendo que na verdade dois deles a réplica de uma aplicação e tem um outro pode aqui que é uma outra aplicação digamos que cara esse pode aqui ele quer se comunicar com esse pós aqui internamente no kubernetes.

**[02:06]** Eu poderia fazer isso aqui via IP, por exemplo? Poderia, poderia. Funcionaria numa boa, mas a gente sabe que trabalhar com IP no kubernetes não é uma boa prática. E para isso, para criar esse ponto de comunicação, vai entrar aqui o service. Então o service vai exercer exatamente esse papel. Então a minha aplicação aqui que quiser se comunicar com o pod, ou até eu mesmo que vá comunicar com esse cara, eu vou utilizar o service para isso. E aí com isso, eu consigo não só ter esse ponto único de comunicação, mas ele também vai fazer esse balanceamento de carga aqui. Ele vai fazer essa distribuição de requisições.

**[02:58]** Eu tenho quatro tipos diferentes de service. Eu tenho o service do tipo Cluster IP, eu tenho o service do tipo NodePort, eu tenho o service do tipo Load Balancer e eu tenho o external name. Na verdade a gente tem mais um, só que eu não vou falar sobre ele aqui agora. A gente vai entender primeiro esses quatro e depois a gente aprofunda nos outros e vê esses caras funcionando na prática. Então agora vamos ver cada um desses caras aqui.

---

← [Rollout - Prática](../m03-primeiros-passos/dp06-m03-a10-rollout-pratica.md) · [Services ClusterIP - Introdução](../m03-primeiros-passos/dp06-m03-a12-services-clusterip-introducao.md) →
