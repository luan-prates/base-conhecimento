---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "ECR"
aula: 2
titulo: "Introdução ECR"
duracao: "04:57"
status: transcrita
conteudo_id: 996
video_id: "50a070d2-1b62-4153-803e-401b9448c3c1"
temas: []
---

# Introdução ECR

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [ECR](dp14-m10-ecr.md)

← [Introdução](../m10-ecr/dp14-m10-a01-introducao.md) · [Valores ECR](../m10-ecr/dp14-m10-a03-valores-ecr.md) →

## Transcrição

**[00:00]** Bom, vamos lá, vamos revisar um pouquinho o que é, na verdade, um container registry. Container registry é o repositório que você vai utilizar para armazenar as suas imagens de container para poder criar os seus containers. Até agora, a gente utilizou bastante aqui no DevOps Pro o Docker Hub, que é o principal serviço de container registry da própria Docker. E a partir dele a gente conseguiu utilizar, beleza, foi ótimo, mas a gente só trabalhou com imagens públicas, imagens que qualquer pessoa pode acessar lá e baixar essa imagem. E a gente sabe que quando trabalhamos no meio corporativo, em projetos de grande porte, nos projetos das nossas empresas, deixar ali simplesmente público não faz sentido, porque são os projetos das empresas, são as aplicações que fazem parte da estratégia de negócio.

**[01:00]** Então, colocar de forma pública não é uma opção. E eu poderia utilizar, sem sem problema nenhum o Docker Hub, mas quando a gente trabalha com Cloud Provider, quando a gente trabalha com AWS, com Azure ou qualquer outro serviço, faz muito sentido utilizar o serviço de container registry do próprio Cloud Provider. E a AWS tem esse serviço que eu quero mostrar para você, que é o Elastic Container Registry, o serviço de Container Registry da AWS. Então, nele você vai armazenar as suas imagens de container. Mas, Fabrício, eu só vou utilizar o ESR para armazenar imagens Docker, criadas ali com o docker aí é que está a coisa aí que está a parte legal do Elastic Container Registry, o Elastic Container Registry ou ESR ele utiliza o padrão de imagens da OCI, da Open Container Initiative, então isso significa que você pode armazenar sim imagens de containers doc você pode criar também ou melhor, armazenar também imagens de containers utilizando outras ferramentas como por exemplo o Podman Container de e por aí vai, porque eles também seguem o padrão da OCI e você pode utilizar também o Elastic Container Registry para armazenar Helm Charts.

**[02:32]** Você pode criar o seu chart para facilitar o processo de deploy da sua aplicação ou de toda a sua solução utilizando o Helm e armazenar no SR também. Mas, Fabrício, é só essa vantagem que eu tenho quando eu utilizo o SR? Não. Primeiro que você está no ambiente da AWS. Você tem toda a alta disponibilidade, a distribuição regional que a AWS dá e você tem uma integração muito melhor com os outros serviços da AWS. Então, se você vai trabalhar com o EKS ou com o ECS, você vai ter uma integração muito melhor. Mas, além disso, como eu já falei, você tem ali toda a infraestrutura da AWS, você tem as regiões em todo o mundo.

**[03:22]** E quando você cria um Elastic Container Hash, um SCR, você pode armazenar essa imagem em diversas regiões diferentes. Você tem uma alta disponibilidade e resiliência desse repositório de containers, e você pode replicar as suas imagens em diversas regiões. Então, se você tem uma aplicação trabalhando em diversas regiões e você precisa ter alta disponibilidade de velocidade na entrega dessas imagens, você pode trabalhar com replicação. Além disso, você tem toda a segurança do ambiente da AWS, onde você consegue fazer o controle de acesso via IAM, o Identity and Access Manager da AWS, você tem todo o monitoramento desse repositório e você tem também a parte de segurança, porque você vai ter a criptografia e também o scan, a verificação de segurança dessas imagens, verificação de vulnerabilidade dessa imagem feitas pela própria AWS.

**[04:26]** Então, é um serviço muito utilizado no Cloud Provider da AWS e vale muito a pena você utilizar nas suas soluções. Fabrício, posso utilizar o Docker Hub? Pode, mas você vai ter uma solução desacoplada. Pode ser uma vantagem se você estiver trabalhando em vários Cloud Providers, Pode ser uma vantagem se você estiver trabalhando em vários cloud providers, mas se você está trabalhando com ambiente só AWS, faz muito sentido você utilizar o ESR. Então agora vamos ver quais são os custos para você utilizar esse serviço.

---

← [Introdução](../m10-ecr/dp14-m10-a01-introducao.md) · [Valores ECR](../m10-ecr/dp14-m10-a03-valores-ecr.md) →
