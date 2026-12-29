---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Container Service"
aula: 2
titulo: "O que é o ECS ?"
duracao: "08:07"
status: transcrita
conteudo_id: 1004
video_id: "b59cc7ad-7b27-4194-a674-d86a6d7aac75"
temas: []
---

# O que é o ECS ?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Container Service](dp14-m11-elastic-container-service.md)

← [Introdução](../m11-elastic-container-service/dp14-m11-a01-introducao.md) · [Criação da Task Definition - Interface Web](../m11-elastic-container-service/dp14-m11-a03-criacao-da-task-definition-interface-web.md) →

## Transcrição

**[00:00]** O que é o Elastic Container Service, ou chamado também de ECS? Ele é um orquestrador de containers. Pô, Fabrício, mas o Kubernetes não é um orquestrador de containers também? Sim, ele também é um orquestrador de containers, mas o ECS é um orquestrador de containers gerenciado pela AWS. E outra coisa, ele é um serviço exclusivo da AWS, então o Elastic Container Service é um serviço que você só vai ter rodando na AWS, porque ele não é uma solução open source, não faz parte da CNCF, nada disso como é o Kubernetes, ele é uma solução proprietária da AWS, mas ele funciona como um PaaS, ele é um Platform As A Service, ou seja, você não vai ter que se preocupar com gerenciamento de máquina, nada disso, porque a AWS vai te fornecer já tudo pronto para você executar a sua aplicação.

**[00:58]** E ele é um substituto do Kubernetes, porque você tendo o SS, você não precisa ter ali o Kubernetes para executar a sua aplicação, porque ele também é um orquestrador. E com ele você pode executar a sua aplicação no SS utilizando dois elementos de infraestrutura diferentes. Você pode utilizar EC2, que são as máquinas virtuais, ou você pode utilizar serverless utilizando o Fargate. E aí, utilizando serverless é a melhor forma de você trabalhar com a AWS, ou melhor, com o SS, porque tudo vai ser gerenciado pela própria AWS. Agora, quando é que você vai utilizar o SS? Vou utilizar em todos os momentos? Ele é o substituto definitivo do Kubernetes?

**[01:49]** Não, está longe de ser o substituto definitivo do Kubernetes, até porque cada cenário você pode utilizar um serviço diferente que vai ser mais adequado. Se ele fosse um substituto do Kubernetes, não existiria o EKS, o serviço gerenciado de Kubernetes da AWS. Mas, onde é que você vai utilizar o SES? Principalmente em projetos onde a equipe não tem muita expertise em Kubernetes, não conhece como trabalhar com o Kubernetes, porque você já deve ter visto que o Kubernetes tem uma curva de aprendizado alta, então muitas vezes você precisa colocar uma aplicação no ar, mas não tem o conhecimento de Kubernetes necessário ainda para isso. Então você pode utilizar o SS.

**[02:35]** Além disso, soluções mais simples, que você não quer ter o controle sobre os recursos de cloud de uma forma mais controlada ou gerenciada pela equipe, o ECS faz sentido, porque você vai colocar a aplicação lá, vai se preocupar muito mais com a aplicação do que com a estrutura como acontece com o Kubernetes. Mas é importante você também entender quais são os elementos que fazem parte do ECS, por mais que ele crie ali para você. Mas é importante você também entender quais são os elementos que fazem parte do ECS, por mais que ele crie ali para você. Quando você vai trabalhar com o ECS, você tem alguns componentes que fazem parte da sua solução. Você vai ter o controller, que vai ser o serviço do ECS propriamente dito, que vai ser o orquestrador do seu cluster ECS.

**[03:24]** que vai ser o orquestrador do seu cluster SS, e você tem os capacities, que vão ser os recursos computacionais utilizados para executar a sua aplicação. Vai ser a infra utilizada para executar a aplicação. E aí você pode utilizar EC2, como eu já disse antes, ou o Fargate. Então você vai ter sempre o controller e os capacities. Ah, Fabício, mas eu posso trabalhar com os dois ao mesmo tempo, no mesmo cluster RSS? Pode, não tem problema nenhum. Você vai ter o controller e aí vai gerenciar esses dois capacetes e a sua aplicação pode rodar nesses dois ambientes diferentes. Aqui a gente vai trabalhar com o Fargate, mas você pode mudar a sua estrutura e utilizar os dois sem problema nenhum. E como você faz para executar a sua aplicação, para colocar a sua aplicação no ar utilizando o SS?

**[04:16]** Primeira coisa, o SS ele é um serviço de execução de containers, então a sua aplicação, ela precisa estar em uma imagem de containers. Então a sua aplicação, ela precisa estar em uma imagem de containers. Você vai utilizar o Docker ou outra ferramenta para criação de containers que utilize o padrão da OCI para criar ali a imagem da sua aplicação. Depois você precisa utilizar os elementos do SS para fazer o deploy da sua aplicação no SS. Primeira coisa, o SS utiliza aqui o conceito de task. Toda vez que você for executar a sua aplicação no SS, você vai executá-la num container que vai ser executado dentro de uma task. A task pode ter um ou mais containers em execução. Muito parecido com o conceito de pod no Kubernetes.

**[05:10]** Mas para você criar essa task, para você poder rodar esses containers no seu ambiente SES, você precisa antes criar uma task definition. A task definition é o blueprint para você criar uma task. Vai ser toda a definição do que tem que ter na sua task sendo executada. Então, você vai definir ali na task definition quanto de recurso computacional que você vai utilizar, em qual capacite, qual tipo de capacite você vai executar a sua aplicação, se ela vai ser executada num EC2 ou em um Fargate, você define isso também na teste Definition, ou nos dois, não tem problema, você pode declarar isso também.

**[05:58]** Você vai declarar as imagens que você vai querer que ele crie, ou melhor, os containers que você quer que ele crie a partir de qual imagem, incluindo as tags, então toda vez que você criar uma nova versão da sua aplicação você vai ter que alterar também a task definition, você vai ter que alterar o blueprint para poder atualizar a task dentro do CSS, a gente vai ver isso na prática criando novas revisões de uma task definition. Então eu tenho aqui o conceito de task, que é onde eu vou rodar os meus containers, eu tenho o conceito de task definition e a task ela pode ou não ser gerenciada pelo service. O service ele vai gerenciar a quantidade de réplicas que eu quero ter de uma task dentro do meu cluster SS. Fazendo uma comparação aqui também com o Kubernetes, o service é bem parecido com o replica set, que garante a quantidade de réplicas em execução ali da minha aplicação, no caso do Kubernetes, o pod, e no caso aqui, a task no caso do SS.

**[07:07]** Então, esses três conceitos são muito importantes para você trabalhar com o SS. O conceito de task, para você saber que é onde você vai executar os containers, task definition, onde você vai definir como você vai querer que seja a sua task em execução, e o service que vai gerenciar as réplicas da sua task. Você pode executar uma task de forma isolada, pontual, sem um service gerenciando? Pode, sem problema nenhum. Isso é muito comum, principalmente quando você vai trabalhar com aplicações que vão ser executadas em batch. Mas aplicações que você precisa escalar, gerenciar instâncias, réplicas e tudo mais, você vai utilizar o service, certo? Bom, entendido todo esse conceito em cima do ECS, a Test Definition, Capacities, a arquitetura, o que é o Controller, vamos agora para a parte prática e colocar uma aplicação no ar utilizando o ECS.

---

← [Introdução](../m11-elastic-container-service/dp14-m11-a01-introducao.md) · [Criação da Task Definition - Interface Web](../m11-elastic-container-service/dp14-m11-a03-criacao-da-task-definition-interface-web.md) →
