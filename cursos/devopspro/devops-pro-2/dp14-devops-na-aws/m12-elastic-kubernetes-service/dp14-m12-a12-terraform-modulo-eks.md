---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 12
titulo: "Terraform Módulo EKS"
duracao: "09:29"
status: transcrita
conteudo_id: 1017
video_id: "eb9a161d-cea2-4116-8515-c58c37629eb3"
temas: []
---

# Terraform Módulo EKS

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [Node Groups - Manifesto para teste](../m12-elastic-kubernetes-service/dp14-m12-a11-node-groups-manifesto-para-teste.md) · [EKS e ECR Juntos](../m12-elastic-kubernetes-service/dp14-m12-a13-eks-e-ecr-juntos.md) →

## Transcrição

**[00:00]** Bom, então a gente conseguiu aqui criar o cluster Kubernetes utilizando o EKS e o Terraform. Mas a gente criou aqui o cluster Kubernetes utilizando os XSources do provider da AWS, mas a gente utilizou aqui a forma básica, vamos dizer assim, utilizando realmente o XSource montando o cluster. o XSense montando o cluster. Para a gente trabalhar de uma forma mais simples, reutilizável e simplificar a criação desse projeto, eu posso utilizar módulos. Módulos servem para isso. Inclusive, a gente utilizou aqui o módulo de VPC. E se a gente olhar lá na documentação do Terraform, que eu vou até compartilhar aqui, eu tenho um módulo de eks inclusive está aqui já mas deixa eu botar aqui ó aws se eu vir aqui aqui embaixo eu tenho um módulo de vpc que eu já utilizei e eu tenho aqui também o eKS. Então agora vamos utilizar esse cara para simplificar o projeto.

**[01:07]** Para fazer isso eu vou fazer o seguinte. Eu vou refatorar aqui o projeto. Eu vou alterar aqui o projeto. Então eu vou voltar aqui no VS Code. E alguns componentes aqui eu posso remover. Por exemplo o IAM eu posso retirar daqui sem problema, a parte de EKS aqui em si eu posso remover tudo aqui também, por quê? Porque o módulo já vai montar tudo pra mim, vai montar o Cluster Kubernetes, vai criar o Node Group e vai também criar aqui o IAM, então agora eu vou utilizar aqui esse módulo. E para utilizar esse módulo, eu vou pegar aqui essa parte inicial, essa estrutura aqui inicial, e vou colar aqui.

**[01:56]** Por quê? Porque aqui eu estou declarando qual módulo que eu estou utilizando, que é o EKS, e a versão também. É muito importante você sempre definir a versão, porque aí dessa forma, você garante que sempre que você executar o projeto, ele vai ter o mesmo comportamento. Quando você tira a versão, ele trabalha com a última versão, com o latest. Então aqui eu vou deixar a versão. um latest. Então aqui eu vou deixar a versão. E agora eu vou colocar todos os parâmetros necessários aqui pra montar o cluster Kubernetes. E tudo isso que eu vou colocar aqui tem na documentação, inclusive eu tenho aqui os inputs que eu posso utilizar e também os outputs, certo? Se você ainda tem dúvidas sobre como funciona a módulo, tem no curso de Terraform aqui, certo?

**[02:46]** Então, vamos lá. Eu vou vir aqui e vou montar aqui esse módulo. A primeira coisa que eu vou colocar é o cluster name, certo? Vou botar aqui o nome do cluster. E aí, vou utilizar aqui a variable, que tem o nome do cluster como a gente já utilizou, porque é importante que esse nome esteja aqui no módulo do EKS e também aqui no VPC, nas tags que eu defini aqui, certo? Depois eu vou definir também aqui o cluster version, que aqui no caso eu vou botar o 1.31, mas você poderia utilizar variables aqui sem problemas. Vou colocar aqui o subnet IDs, e aí eu vou pegar aqui as subnets privadas pra gente utilizar, certo?

**[03:42]** E vou botar aqui também o VPC ID, que eu também vou pegar do módulo de VPC, né? Tô pegando aqui tudo que foi criado ali no módulo de VPC. E agora, eu vou fazer o seguinte, eu vou também definir o cluster endpoint, aqui, endpoint private access e também o public access certo? Aqui o private e o public que tem o mesmo objetivo do resource de EKS que a gente utilizou, colocar o endpoint acessível publicamente e também de forma privada e aqui no caso eu vou botar o enable cluster creator admin permissions vou botar o enable cluster creator admin permissions, vou botar aqui como verdadeiro, para que eu consiga fazer a configuração aqui do meu kubiconfig via linha de comando, e aí definido tudo isso aqui, o que eu vou ter que fazer? Eu vou criar o meu node group, e aí eu já tenho aqui, o copilot ele já criou, mas eu vou fazer aqui o seguinte, eu vou criar o meu nome de grupo e aí eu já tenho aqui não o pai o time já criou mas eu vou fazer aqui o seguinte eu vou botar aqui ó e caes manager é no de grupos certo e vou criar aqui os meus no de grupos aqui no caso só vou criar um é vou botar aqui ó e caes no outro certo e aqui eu vou definir na tudo que é necessário no meu no meu nó vou botar aqui é o min size não o tamanho mínimo quanto que eu quero aqui mínimo para poder criar que esse no de grupo e no caso aqui o mínimo eu vou deixar dois certo vou colocar aqui o Max size igual a gente fez antes

**[05:27]** né mas só que agora aqui utilizando modo vou botar o Max como seis vou botar aqui o design design size certo que aqui no caso vai eu vou deixar aqui como três? Então eu vou ter aqui um mínimo de 2, um máximo de 6 e o desired como 3. E também vou definir aqui o instance type, certo? Deixa eu botar aqui, ó, instance type. E aí eu vou definir aqui só o T3 medium, perfil computacional. Então você vê que eu estou fazendo a mesma configuração que eu fiz no resource do EKS basicamente mas por debaixo dos panos aqui ele vai criar as roles, vai fazer toda essa criação para mim. A gente vai ver aqui no final. Agora que eu tenho criado, o que eu vou fazer?

**[06:20]** Vou executar aqui o terraform init para atualizar aqui tudo e baixar os meus módulos, principalmente agora o de EKS, que eu acabei de adicionar. Ele vai inicializar aqui para mim. Beleza, está pegando aqui tudo. Beleza. E agora eu vou executar o terraform apply. Como eu já deletei tudo, ele vai criar todos os recursos do absoluto zero VPC cluster kubernetes roles e tudo mais deixou eu botei aqui agora foi botar aqui o apply ele vai criar ali tudo para mim ou melhor ele vai ver o plano de criação a lá no caso eu tenho 64 recursos para serem criados, certo? Eu quero isso? Quero.

**[07:10]** Executo aqui e aí vai fazer todo o processo de criação. Esse processo, ele demora, porque você viu já que demora, só que agora vai demorar até mais, porque eu estou criando a VPC também. Então, eu vou esperar ele terminar aqui, vou cortar o vídeo e a gente volta quando ele terminar. Bom, aqui, ó, ele terminou de criar, só que agora utilizando o modo. E se eu vir aqui no meu painel da AWS, dar um refresh, ele vai aparecer aqui, ó, o cluster Kubernetes com o resource group, certo? Ou melhor, o node group. E se eu vir aqui no IAM, com o Resource Group, certo? Ou melhor, o Node Group. E se eu vir aqui no IAM, ele vai ter criado aqui também as roles necessárias para poder trabalhar com o EKS, porque ele criou aqui os dois.

**[07:59]** Então, quando eu trabalho com o módulo, eu simplifico o meu projeto, eu encapsulo ali a criação dos recursos, facilitando o desenvolvimento dos meus componentes e também tornando muito mais reaproveitável. Então, você pode utilizar os dois modos, não tem problema. E só para a gente testar esse cara aqui também, eu vou vir aqui e vou executar, ó, AWS EKS update kubconfig certo? E aí eu vou botar aqui name aula EKS, e aí beleza, se eu executar aqui, kubectl get nodes, tá lá o meu cluster kubernetes tendo acesso, certo?

**[08:48]** Bom, agora, antes da gente finalizar aqui esse capítulo, tem um ponto muito importante se eu quisesse trabalhar agora com esse cluster kubernetes eu poderia criar a minha imagem doc, colocar no docker hub e tudo mais, para poder baixar a imagem e criar os meus pods, mas a e tudo mais, pra poder baixar ali a imagem e criar os meus pods, mas a gente tá trabalhando com a AWS, né, e a gente já viu como criar o SR, que é o Elastic Container Registry então no próximo vídeo pra finalizar aqui o capítulo de EKS a gente vai subir um repositório, trabalhar com a imagem e fazer deploy aqui no Cluster Kubernetes

---

← [Node Groups - Manifesto para teste](../m12-elastic-kubernetes-service/dp14-m12-a11-node-groups-manifesto-para-teste.md) · [EKS e ECR Juntos](../m12-elastic-kubernetes-service/dp14-m12-a13-eks-e-ecr-juntos.md) →
