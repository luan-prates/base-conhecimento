---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Introdução"
aula: 3
titulo: "Kubernetes Simples vs Alta disponibilidade"
duracao: "04:19"
status: transcrita
conteudo_id: 1079
video_id: "800af38f-e73f-49af-92c0-08f35c486653"
temas: []
---

# Kubernetes Simples vs Alta disponibilidade

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Introdução](dp16-m01-introducao.md)

← [Componentes do Kubernetes](../m01-introducao/dp16-m01-a02-componentes-do-kubernetes.md) · [Algoritmo RAFT](../m01-introducao/dp16-m01-a04-algoritmo-raft.md) →

## Transcrição

**[00:00]** Então agora vamos falar sobre alta disponibilidade no Kubernetes. No vídeo anterior, eu falei sobre as arquiteturas, ou melhor, a arquitetura do Kubernetes e a importância de ter alta disponibilidade, principalmente no ambiente de produção, porque eu vou ter ali mais de um maestro para poder gerenciar a orquestra. Mas esses maestros não vão fazer ali ao mesmo tempo esse gerenciamento. Na verdade, um vai estar ali orquestrando e depois, caso tenha algum problema em relação a ele, outro entra no lugar. E eu tenho dois tipos diferentes de arquitetura de alta disponibilidade. Eu tenho o Stacked ETCD, quando eu tenho o etcd dentro do meu control plane e eu tenho também o externa o etcd quando o etcd e tá fora é o primeiro que é o stack de etcd ele funciona da seguinte forma eu tenho aqui ó os meus worker nodes certo e isso não vai mudar. Eu vou ter, é claro, um load balancer aqui pra fazer a distribuição de carga entre as minhas máquinas e os meus control planes. E nesse cenário, o stack de ETCD, onde eu tenho o ETCD dentro do control plane, eu vou ter todos os componentes do meu cluster Kubernetes, no meu control plane, e o ETCD aqui também, certo?

**[01:34]** Esse cenário aqui é o cenário mais simples de você gerenciar a sua plataforma Kubernetes, porque o ETCD e o control plane, eles vão estar sendo executados na mesma máquina mas por conta disso eu tenho um acoplamento maior entre o ETCD que faz ali o armazenamento das informações do Kubernetes e o control plane porque esses caras vão estar aqui na mesma máquina, então eu vou ter a mesma quantidade de ETCDs e control planes, caso um deles caia, também vai influenciar aqui o ETCD porque está na mesma máquina se um cair, o outro vai cair também, mas em compensação eu tenho uma facilidade maior de gerenciamento o nosso curso aqui, o Kubernetes Administração ele vai ser focado nessa arquitetura, onde eu vou ter o ETCD e o Control Plane na mesma máquina, certo? É o cenário mais comum que você vai ver aí quando a gente monta um cluster Kubernetes de forma on-premise.

**[02:38]** Mas eu tenho também o External ETCD, onde eu tenho aqui a mesma parte de Worker Nodes, eu vou ter também aqui o de balança mas ele vai estar aqui o de balança e vai estar aqui apontando para os control planes porque na verdade o etcd a comunicação do etcd com o que você coberna é feita via API Server, como eu disse antes. Então, quem vai ter acesso ao ETCD é só aqui o control plane. Esse cenário aqui, eu vou ter o ETCD e o control plane em máquinas separadas. Esse gerenciamento é muito mais complexo, então ele não é um cenário comum de se criar.

**[03:29]** E eu não vou ter aqui o acoplamento entre o ETCD e o meu cluster Kubernetes, eles vão ser independentes. Então a quantidade de control planes e de ETCDs, por exemplo, eu vou ter o controle total. Eu posso ter aqui quantos control planes eu quiser e quantas máquinas de réplicas no ETCD também. Mas, como eu disse, o gerenciamento é muito mais complexo. Agora, beleza. Você sabe aqui como você pode criar, você sabe ali como funciona a alta disponibilidade, mas como é que é esse gerenciamento ali das máquinas? Como é que eu faço para armazenar os dados? Como é que funciona essa alta disponibilidade. E tudo isso funciona graças a um algoritmo chamado Raft.

**[04:15]** E eu vou falar sobre ele com você no próximo vídeo.

---

← [Componentes do Kubernetes](../m01-introducao/dp16-m01-a02-componentes-do-kubernetes.md) · [Algoritmo RAFT](../m01-introducao/dp16-m01-a04-algoritmo-raft.md) →
