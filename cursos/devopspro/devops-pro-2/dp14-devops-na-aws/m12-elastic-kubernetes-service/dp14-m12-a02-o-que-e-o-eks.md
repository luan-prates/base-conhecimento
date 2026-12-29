---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 2
titulo: "O que é o EKS ?"
duracao: "03:42"
status: transcrita
conteudo_id: 1007
video_id: "b6b24b8d-de01-4842-8d6c-dfcc21c9859e"
temas: []
---

# O que é o EKS ?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [Introdução](../m12-elastic-kubernetes-service/dp14-m12-a01-introducao.md) · [Valores do EKS](../m12-elastic-kubernetes-service/dp14-m12-a03-valores-do-eks.md) →

## Transcrição

**[00:00]** Vamos lá, o que é o EKS? O EKS é o serviço de Kubernetes gerenciado pela AWS. Mas como assim, Fabrício? Lá no curso de Kubernetes, eu explico que o Cluster Kubernetes, a arquitetura do Cluster Kubernetes, ela é formada por um conjunto de máquinas, por isso o Cluster, e cada máquina que faz parte do Cluster Kubernetes vai ter ali um papel, o control plane ou o worker node. O control plane é quem vai gerenciar o cluster Kubernetes e os worker nodes vão executar os meus containers dentro dos pods. O control plane ele precisa ter alta disponibilidade num cenário de produção. Eu preciso ter mais de um control plane formando o meu cluster Kubernetes e aí o OrcaNodes eu vou ter vários porque eu posso ter vários containers, várias aplicações rodando nesse cluster e o que acontece? O modo tradicional, o modo mais, não vou dizer mais simples mas o modo com menos recursos de nuvem, enfim que você pode criar um cluster Kubernetes, é o Kubernetes que você pode criar um cluster Kubernetes, é o Kubernetes que você gerencia, onde você vai pegar todas essas máquinas, virtuais ou não, físicas também, pode utilizar Raspberry Pi, enfim, e vai criar o cluster Kubernetes, vai instalar o Linux, vai instalar o cluster Kubernetes, vai fazer o setup do cluster, juntando todas essas máquinas, fazendo o join e tudo mais lá no curso de Kubernetes.

**[01:28]** Eu explico como fazer isso, mas, só de eu falar aqui, você já vê que não é um processo simples. Existem várias etapas, você precisa ter um conhecimento ali de Kubernetes para fazer isso e cara, demanda tempo e esforço seu, da sua equipe e muitas vezes não é o cenário ideal, por isso que existe o Kubernetes gerenciado pelos Cloud Providers, onde todo esse processo de setup, toda essa configuração criação do Cluster Kubernetes da plataforma Kubernetes é feita pelo Cloud Provider aqui no caso, o EKS pela AWS. E aí você vai simplesmente lá na AWS e vai falar, olha, AWS, eu quero um cluster Kubernetes para mim.

**[02:14]** E aí vai lá e cria para você. Ele vai criar o control plane com alta disponibilidade, vai ter mais de um control plane ali dentro do seu cluster. Você vai definir os node groups, os grupos de nós, o perfil computacional que você quer ali no seu cluster Kubernetes e ele vai criar esse perfil computacional, o node group, a quantidade de instâncias que você solicitou, vai fazer todo o setup ali do cluster e você vai se preocupar só em utilizar o cluster Kubernetes. Por isso que ele é um PaaS, um Platform as a Service. Então você reduz a sua carga operacional, que você não vai ter que se preocupar com a gestão do cluster Kubernetes, você vai se preocupar com a execução das aplicações e a administração desse cluster.

**[03:04]** com a execução das aplicações e a administração desse cluster. E na AWS, eu tenho dois tipos diferentes de perfil computacional que eu posso escolher, perfil de Node Group que eu posso definir. Eu posso trabalhar com EC2, que são as máquinas virtuais, e eu posso trabalhar também com o Fargate, que são os servers que a gente viu no ECS. que são os servers que a gente viu no ECS, ok? Então, agora que você entendeu como é que é o EKS, como é que se trabalha com o EKS, vamos falar um pouquinho também de valores do EKS, para você saber mais ou menos quanto custa utilizar o EKS na AWS.

---

← [Introdução](../m12-elastic-kubernetes-service/dp14-m12-a01-introducao.md) · [Valores do EKS](../m12-elastic-kubernetes-service/dp14-m12-a03-valores-do-eks.md) →
