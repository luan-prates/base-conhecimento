---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 16
titulo: "Service loadbalance external name"
duracao: "03:20"
status: transcrita
conteudo_id: 653
video_id: "46ba1a1a-fc77-407e-9453-8f03920e5cfe"
temas: []
---

# Service loadbalance external name

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Services Nodeport - Prática](../m03-primeiros-passos/dp06-m03-a15-services-nodeport-pratica.md) · [Endpoint - Endpoint Slice](../m03-primeiros-passos/dp06-m03-a17-endpoint-endpoint-slice.md) →

## Transcrição

**[00:00]** Legal, então você agora já aprendeu aqui o service do tipo Cluster IP e também o Node Port. Faltaram dois, que é o Load Balancer e o External Name. O tipo Load Balancer, ele se comporta da seguinte forma. Ao invés de eu utilizar o IP das minhas máquinas, das máquinas que compõem o Cluster Kubernetes para acessar o meu serviço, das máquinas que compõem aqui o Cluster Kubernetes para acessar o meu serviço, o que acontece? O Load Balancer, ele cria um Load Balancer aqui na frente com um IP público e esse cara vai acessar aqui o meu service internamente. Por debaixo dos panos, ele vai fazer um balanceamento de carga ali no NodePort, nos nós do meu cluster Kubernetes.

**[00:45]** Mas a diferença é que eu tenho esse balanceador de carga e um IP público do meu Cloud Provider. Então, o que isso significa? Que esse cara, ele só vai ser utilizado quando você estiver utilizando um Kubernetes de Cloud Provider, que tem ali um Cloud Provider conectado. Dá para implementar esse cara de outra maneira em um cenário on-premise? Dá. Você precisa de uma ferramenta chamada MetalLB, mas eu não vou abordar ela aqui nesse curso. E aqui, basicamente, a gente vai ter que utilizar o Cloud Provider. Por isso que eu não vou falar aqui com você agora sobre o service do tipo load balance, eu não vou criar aqui com você, porque a gente ainda vai criar aqui um cluster Kubernetes utilizando um serviço gerenciado e aí eu vou mostrar para você, certo?

**[01:43]** Quando a gente tiver essa estrutura pronta e o external name o que que ele faz você cria um serviço para acessar é outro serviço que pode estar dentro do seu curso do kubernetes ou não basicamente o serviço do tipo external name, ele faz uma troca de nome. Por exemplo, você pode ter aqui um service. Melhor, deixa eu botar aqui. Você pode ter aqui o seu service, beleza? Do tipo external name. E você pode apontar esse service para um domínio ou para outro nome. Como, por exemplo, sei lá, você pode apontar esse serve para o endereço endereço de um banco de dados para você acessar um banco de dados que esteja fora do seu cluster Kubernetes então quando pode for acessessar o banco de dados, ao invés de você colocar o endereço do banco direto na aplicação, você pode botar ele apontando aqui para um service e esse service vai lá e redireciona para o endereço do banco de dados.

**[02:59]** Aqui é a mesma coisa. Eu não vou abordar ainda o service do tipo external name, não vou mostrar para você na prática porque a gente ainda não colocou outros recursos como banco de dados e múltiplos pods aqui mas calma a gente vai fazer isso mais na frente e aí vai ficar muito mais claro a gente vai voltar tanto para o load balance quanto para o external name

---

← [Services Nodeport - Prática](../m03-primeiros-passos/dp06-m03-a15-services-nodeport-pratica.md) · [Endpoint - Endpoint Slice](../m03-primeiros-passos/dp06-m03-a17-endpoint-endpoint-slice.md) →
