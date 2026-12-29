---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 5
titulo: "Passo a passo para criar o Cluster EKS"
duracao: "02:38"
status: transcrita
conteudo_id: 1010
video_id: "7497012f-e786-4767-81aa-300006013cb5"
temas: []
---

# Passo a passo para criar o Cluster EKS

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [Link Valores do EKS](../m12-elastic-kubernetes-service/dp14-m12-a04-link-valores-do-eks.md) · [Criação da Rede para o EKS](../m12-elastic-kubernetes-service/dp14-m12-a06-criacao-da-rede-para-o-eks.md) →

## Transcrição

**[00:00]** Antes da gente começar a criar aqui o Cluster Kubernetes utilizando o EKS, eu quero trocar uma ideia com você aqui e falar sobre as etapas de criação, porque não é simplesmente lá colocar que era um Cluster Kubernetes e tudo mais. Não, eu tenho algumas etapas aqui que são importantes para você criar um Cluster Kubernetes com perfil produtivo e eu quero listar aqui com você antes da gente começar. Na verdade a gente vai fazer tudo isso com terraform, mas você pode fazer na interface também. Primeiro ponto, eu tenho que ter uma VPC, todo o cluster Kubernetes é inserido, ele é executado numa VPC, e aí eu tenho toda a questão de alta disponibilidade, distribuição regional, onde eu tenho a VPC em cada região, as zonas de disponibilidade, internet gateway, NAT gateway e tudo mais.

**[00:52]** Então, eu preciso ter uma VPC seguindo as boas práticas de construção de VPC da AWS. Aqui, a gente vai utilizar o módulo de VPC que nós temos disponível para simplificar todo o processo mas além disso eu tenho que criar também uma role para o EKS para dar permissão para AWS para manipular os recursos do cluster Kubernetes então tem que ter a VPC, eu tenho que ter a role para trabalhar com o EKS. Além disso, eu preciso ter também uma role para os meus worker nodes, para dar permissão de acesso aos recursos da AWS a nível de worker node, de node group.

**[01:39]** Aí depois nós vamos criar aqui o cluster Kubernetes utilizando o serviço do EKS, onde ele vai criar os meus control planes, certo? Onde ele vai criar o cluster Kubernetes em si. E depois nós vamos criar o node group, o grupo de nós onde eu vou executar os meus containers, onde eu vou executar os meus pods que vão ser os meus worker nodes. os meus containers, onde eu vou executar os meus pods que vão ser os meus worker nodes. Então, eu tenho que criar o VPC, tenho que criar a role para o EKS, a role para o worker node, para os meus worker nodes, o cluster Kubernetes em si, com o EKS, e depois eu vou criar o meu node group. Todas essas etapas a gente vai fazer aqui com o Terraform. Você vai ver que a gente vai declarar tudo com código, aplicar e ele vai fazer tudo de uma vez só. É claro que você pode fazer via interface também. Então, bora lá agora fazer todas essas etapas passo a passo.

---

← [Link Valores do EKS](../m12-elastic-kubernetes-service/dp14-m12-a04-link-valores-do-eks.md) · [Criação da Rede para o EKS](../m12-elastic-kubernetes-service/dp14-m12-a06-criacao-da-rede-para-o-eks.md) →
