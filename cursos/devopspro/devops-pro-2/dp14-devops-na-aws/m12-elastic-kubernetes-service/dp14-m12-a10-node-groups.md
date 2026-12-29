---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 10
titulo: "Node Groups"
duracao: "11:34"
status: transcrita
conteudo_id: 1015
video_id: "3862d0cb-88d5-4ef7-9831-e9a7f6d1b5bb"
temas: []
---

# Node Groups

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [Cluster EKS](../m12-elastic-kubernetes-service/dp14-m12-a09-cluster-eks.md) · [Node Groups - Manifesto para teste](../m12-elastic-kubernetes-service/dp14-m12-a11-node-groups-manifesto-para-teste.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos criar agora aqui o nosso Node Group para a gente poder fazer um deploy aqui no cluster Kubernetes. Então eu vou limpar aqui o meu terminal e agora eu vou lá na documentação do meu provider e eu vou procurar aqui EKS, tem aqui Node Group e aí eu vou declarar aqui o meu Node Group para poder começar a trabalhar aqui com o Kubernetes, pegar aqui e colocar poder computacional no meu cluster Kubernetes então eu vou copiar aqui essa estrutura e eu vou inserir aqui deixa eu botar aqui no EKSesse junto aqui né faz parte do e caesse vou pegar aqui vou colocar é esse meu risco se no caso aqui eu vou botar e caesse andes cor de forno de grupo para botar aqui ng E aí eu posso colocar aqui o nome do cluster, né? Pra qual cluster que esse cara vai fazer parte.

**[01:10]** E aí, eu vou pegar justamente aqui através do recurso, né? Aqui do próprio resource do cluster. Eu vou pegar aqui o nome do cluster Kubernetes. Poderia colocar da variable aqui? Poderia, mas cara, eu vou colocar aqui porque eu poderia ter uma formatação, poderia ter colocado aqui outro elemento, faz sentido fazer dessa forma. Então, vou deixar aqui mesmo. Vou colocar aqui o nome do meu Node Group e aqui eu vou botar default, certo? E aqui o nome do meu Node Group e aqui eu vou botar default, certo? E aqui o Node Role ARM, eu vou pegar a role que eu criei para colocar no Node Group e vou colocar aqui.

**[01:59]** Então deixa eu pegar aqui o Node Group Hole, certo? E colocar ele aqui, certo? E aí vai criar aqui para mim o ARN. E aqui tem um outro ponto muito importante. Se liga. Aqui ele está pedindo, o campo aqui está pedindo, quais são as subnets que eu vou utilizar para criar esse meu node group, para criar os worker nodes, e aí tem um puro gato aqui, um ponto muito importante que você tem que prestar atenção eu posso colocar aqui todas as subnets que fazem parte do cluster, tanto as públicas quanto as privadas.

**[02:45]** Mas é uma boa prática, por segurança, colocar só aqui as subnets privadas, porque aí eu garanto que ninguém vai acessar diretamente o meu worker node, a máquina que faz parte do meu cluster Kubernetes. que faz parte do meu cluster Kubernetes. Então, aqui eu vou tirar esse cara, certo? E eu vou colocar aqui o module.vpc.private-subnets. Eu só quero aqui as subnets privadas. E aí, para acessar a aplicação, eu vou acessar via load balance que vai ser criado aqui no cluster. Então, não tem problema. Agora, um outro ponto aqui é em relação a escalabilidade aqui eu vou definir quantas máquinas eu quero quantas máquinas eu quero para esse grupo de nós, o máximo desejado o máximo que ele vai criar caso tenha que escalar, o mínimo que eu quero que ele tenha e aqui o desejado, então eu posso por exemploalar, o mínimo que eu quero que ele tenha e aqui o desejado. Então, eu posso por exemplo, colocar aqui o mínimo de 2, colocar aqui um desired, vai botar aqui um 3 e colocar um max aqui como 6. E aí, ele vai criar aqui inicialmente, é claro, 3.

**[04:00]** Mas eu tenho a possibilidade de escalar. Certo? E aqui, quantos que eu vou deixar indisponíveis enquanto ele estiver fazendo um update, enquanto ele estiver fazendo atualização? Eu posso colocar aqui a quantidade, certo? Ou eu posso botar aqui também a porcentagem. Posso botar aqui 50%, 10% e por aí botar aqui cinquenta por cento dez por cento e por aí vai no caso aqui vou deixar um só e ali vem um outro ponto importante aqui é eu vou botar a dependência é em relação a esporte se isso lá que vão fazer parte da minha Roli também aqui eu garanti que vai ser criado na ordem correta, porque eu não tenho uma dependência direta.

**[04:46]** Então, eu vou botar aqui a dependência de uma forma indireta, vamos dizer assim. Lá no curso de Terraform, eu explico mais sobre o DependZone. Então, aqui, eu vou pegar o IAM eu vou copiar aqui o nome dessas policies. Deixa eu pegar aqui. Certo? Dessa forma. Vou pegar aqui dessa forma. Vou pegar esse carinha aqui. E vou pegar esse carinha aqui. Certo? Beleza. Opa! Beleza. Show de bola show de bola então agora eu vou executar aqui depois que eu fiz essa alteração tá eu vou executar aqui o terraforme apply e aí ele vai mostrar todo o plano de execução aqui para mim e aí aí vai criar agora os meus Node Groups.

**[05:47]** Ele vai criar aqui três máquinas que vão fazer parte aqui. Ah, tem um ponto muito importante aqui também. Deixa eu ver aqui. Eu preciso também colocar outras configurações. Deixa eu cancelar aqui. Não tem aqui no padrão, mas eu vou colocar. Eu preciso colocar aqui também o AMI Type, qual vai ser a imagem que eu vou utilizar aqui da máquina. No caso, eu vou definir aqui o ARX8664, porque eu vou utilizar o Amazon Linux. A capacidade, aqui o Capacity Type, que no caso eu vou botar on-demand, poderia colocar spot, certo? E aqui no caso eu vou botar o tamanho do disco, vou botar aqui 20 GB.

**[06:33]** E o tipo de instância, quase que passou, né? Qual o perfil computacional que eu vou utilizar, ou os perfis computacionais. No caso aqui eu vou botar o T3 Medium. Não estava aqui na nossa estrutura inicial, mas é importante definir a imagem, o capacity type, se é on-demand ou spot, tamanho do disco e o perfil da máquina. Tudo isso tem aqui na documentação. Se a gente vir aqui embaixo, deixa eu pegar aqui um para a gente procurar. Vou pegar aqui, dar um Ctrl F tá aqui ó instância type o disc size o m type a imitaip e tudo mais agora sim deixa eu ver aqui terraforme a pai ele vai fazer aqui o plano de execução. Vamos lá.

**[07:26]** Deixei terminar. Foi. Beleza. Dão um yes. E ele vai fazer aqui a criação para mim. Esse processo também demora. Ele vai levar aqui um pouco menos do que o Kubernetes. Ele leva aqui uns 6 minutos, 7 minutos. Então, eu vou cortar o vídeo aqui e a gente volta quando ele terminar. Bom, aqui ó, ele terminou de criar aqui o meu Node Group, se eu vir aqui agora, ó, no meu,ados. Se eu vir aqui agora e executar kubectl get nodes, eu tenho aqui, ó, os nós criados também no meu cluster Kubernetes. Então, agora, eu posso até testar. Posso vir aqui, abrir aqui o VS Code.

**[08:20]** Eu vou criar aqui rapidinho um manifesto de Kubernetes, certo? Para rodar aqui um Nginx mesmo. Vou utilizar aqui até o próprio autocomplete aqui do meu VSCode. E aí eu vou botar aqui um Nginx, certo? Vou botar aqui 80. E vou criar aqui também um service. Você pode pegar qualquer exemplo aí que vai funcionar também sem problema nenhum. Aqui no caso, ó, Nginx, vou botar aqui Nginx, Nginx, porta 80, target port também vou botar aqui 80. Eu vou até fazer o seguinte, eu vou deixar esse manifesto aí embaixo para você testar também então aqui ó load bal get all ele vai disponibilizar aqui o end point na com meu serviço aqui o load balancer e eu posso vir aqui e acessar minha aplicação no caso aqui ó ele tá ainda fazendo o registro de DNS. Demora um pouquinho.

**[09:45]** Não é assim que ele cria. Ele funciona. Demora aqui alguns minutinhos. Deixa passar aqui os minutos que eu vou mostrar. Aqui, ó. Funcionou. Consegui rodar aqui o Nginx. Como eu disse, eu vou deixar aí embaixo o manifesto também para você fazer o teste. Mas você pode rodar qualquer manifesto sem problema nenhum. Agora, eu vou fazer o seguinte, eu vou detonar esse cara, vou ver aqui, kubectl delete-f deploy, vou remover esse cara e vou destruir aqui esse cluster Kubernetes, tudo que a gente fez aqui até agora. Por quê? Porque eu mostrei para você como criar aqui passo a passo com todos os componentes, mas a gente tem aqui, vendo na documentação, a gente tem aqui um módulo que é específico para criar clusters Kubernetes, que é específico para criar a crosta de Kubernetes aqui ó que é específico para criar o EKS então a gente vai utilizar e agora no próximo vídeo deixa eu terminar aqui de pegar aqui ó vou detonar aqui tudo beleza e vou executar que o terraform destrói botar aqui ó destrói para pra destruir tudo e aí a gente vai ver no próximo vídeo como simplificar isso utilizando o módulo do EKS, deixa ele mostrar aqui, tudo que ele vai destruir, olha lá, ele vai mostrar aqui pra mim certo olha lá, beleza vou deixar aqui ele destruindo porque vai demorar.

**[11:25]** Ele leva aí também uns 12, 15 minutos para isso. E no próximo vídeo a gente vai simplificar esse projeto utilizando o módulo do EKS.

---

← [Cluster EKS](../m12-elastic-kubernetes-service/dp14-m12-a09-cluster-eks.md) · [Node Groups - Manifesto para teste](../m12-elastic-kubernetes-service/dp14-m12-a11-node-groups-manifesto-para-teste.md) →
