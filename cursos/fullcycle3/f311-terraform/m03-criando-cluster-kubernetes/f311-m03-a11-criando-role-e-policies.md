---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Criando cluster Kubernetes"
aula: 11
titulo: "Criando role e policies"
duracao: "13:43"
status: transcrita
conteudo_id: 7310
video_id: "de197525-e691-46b3-8c02-5d9dce9ce90e"
temas: []
---

# Criando role e policies

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Criando cluster Kubernetes](f311-m03-criando-cluster-kubernetes.md)

← [Criando security group](../m03-criando-cluster-kubernetes/f311-m03-a10-criando-security-group.md) · [Cluster EKS no ar](../m03-criando-cluster-kubernetes/f311-m03-a12-cluster-eks-no-ar.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior, a gente criou o nosso Security Group. Agora, chegou a hora de a gente fazer algo um pouco diferente, que é basicamente o seguinte, não adianta você só criar o cluster, você tem que criar as regras para que os nossos usuários possam administrar o nosso cluster, legal? Além disso, o nosso cluster, ele precisa de algumas regras para também, para que ele consiga, por exemplo, ter acesso ao Image Registry, para ele conseguir baixar as imagens, então tem diversos detalhes que a gente precisa trabalhar, tá? E um desses detalhes é que a gente consiga criar essas regras para que a gente queira utilizar, legal? Então, eu quero mostrar isso agora, por favor, preste muito atenção porque não é algo tão trivial assim, tá?

**[00:47]** Então, vamos lá, vamos entender como é que essa parada funciona. Se você for aqui em IAM, você vai dar de cara que a gente já passou por essa tela, inclusive, a gente tem os usuários e tudo mais, e o que acontece? Eu tenho algo que a gente chama de policies. O que são policies, basicamente? Uma policy é, basicamente, é um conjunto de regras, são regras específicas que um usuário vai ter acesso a determinado recurso. Então, eu posso falar que, por exemplo, a policy aqui, por exemplo, de... Glacier Read-Only, que é o acesso do Amazon S3, esse cara tem Read-Only, mas ele tem Read-Only em qual?

**[01:42]** Em todos ou somente em um recurso específico, tá? Isso que eu quero que você entenda. Então, se eu clicar aqui, ele vai mostrar para a gente as informações que essa policy tem, legal? E essa policy, a Amazon já traz policies pré-criadas aqui para a gente, ela fala o seguinte, essa policy, ela permite que no Glacier eu possa describe a job, a describe vault, a job output, tudo isso aqui, legal? E eu posso fazer isso, tá vendo? Effect allow, legal? E qual o resource que eu tenho aqui? Eu tenho um asterisco. O que isso significa? Significa que eu posso acessar todos os caras.

**[02:27]** Agora, e se eu quisesse que fosse apenas em um cara? Aí, a Amazon, ela tem algo chamado de ARN, tá? Significa Amazon Resource Name, que aí é quando eu crio uma policy, e nessa policy eu falo qual é o cara que eu posso acessar. Imagina que eu tenho um cluster, legal? E o cluster, ele tem um ARN. Legal? O Amazon Resource Name. E eu quero falar quem pode fazer o que com esse cara. Então, eu tenho que passar o ARN do nosso cluster para essas informações, essas policies nossas aqui, para que elas não fiquem genéricas, porque se elas ficarem genéricas, aí a coisa enrolou, né? Inclusive, se eu quiser criar uma nova policy, eu posso criar, né? Eu posso customizar completamente essa nossa policy.

**[03:14]** Mas, normalmente, o que é boa prática a gente fazer? A gente cria a policy, e aí, baseado nessa nossa policy, a gente cria o que a gente chama de role. Role é como se fosse uma função do cara, legal? Então, vamos imaginar que eu vou criar uma role XPTO aqui. Legal? E nessa role aqui, eu posso falar, essa aqui vai ser uma role do AWS Service, legal? E ele fala aqui, uma role para EC2, né? Eu posso trabalhar ou uma role para... Vou colocar EC2 aqui para a gente, eu vou dar um permissions. E aqui, dentro dessa role para EC2, eu escolho todas as policies referente, tá? Para que essa role tenha acesso.

**[03:59]** Então, eu falo o seguinte, olha, meu amigo, você que faz parte, você tem a função que mexe com EC2 nossa, você vai poder fazer isso, isso, aquilo. Então, eu atacho as minhas policies nas minhas roles, ok? E aí, eu posso pegar os meus grupos de usuários e colocar várias roles dentro dos meus grupos, tá? Então, é como se fosse uma ACL. Então, eu tenho a policy, que eu posso ter várias roles dentro da... Eu posso ter uma role com várias policies, eu posso ter um grupo com várias roles ali para eu conseguir trabalhar, legal? O que a gente vai precisar? A gente vai precisar fazer exatamente isso utilizando o Terraform, tá? Por isso que eu estou te falando bastante sobre isso nesse momento. Por quê? Porque eu vou ter que ter as minhas policies, eu vou ter que ter as minhas roles, e daí eu vou ter que atachar isso aí para a gente conseguir trabalhar.

**[04:52]** Bacana? Então, vamos fazer um aqui para a gente conseguir entender como que é a ideia principal aqui para a gente, tá? Então, o que acontece? Primeiramente, eu quero criar uma role aqui para mim. E essa role, se você perceber, ela vai ter a ver com o quê? Com o serviço do EKS, que é o Kubernetes, o Elastic Kubernetes Service, legal? Então, o que eu vou fazer? Eu vou chegar aqui, o resource, e eu vou colocar AWS IAM role, legal? E eu vou chamar essa role aqui de minha role para o cluster, tá? Para a gente saber. E agora, eu vou dar um nome para a minha role. Então, eu vou colocar aqui o name da minha role, e o nome da minha role vai ser o meu prefixo, prefix, tracinho.

**[05:43]** E agora, eu vou ter que dar um nome para o meu cluster, somente para ficar um pouco mais claro. Então, eu vou fazer o seguinte, eu vou criar uma variável aqui, variable cluster name. Legal? E aqui, eu vou colocar um cluster name, e eu vou chamar, sei lá, curso full cycle. Curso FC. Curso FC, fica melhor aqui para a gente. Legal? E agora, o que eu vou? Eu vou concatenar essa parada aqui. Então, eu vou colocar var... Opa, e aqui faltou um var, né? var.clustername, que é o nome da minha variável, e eu vou falar que isso aqui é a minha role.

**[06:38]** Legal? E agora, galera, que é a parte mais chata, tá? Eu vou criar uma role específica, tá? Para que ele tenha uma policy ali por padrão quando a gente for trabalhar. Legal? Então, olha só o que a gente vai fazer. A gente vai usar um camarada chamado assume role policy, igual, e aqui, a gente vai fazer algo assim, policy, e aqui, a gente pode escrever à vontade. Basicamente, é isso que a gente vai fazer. E aqui, termina a policy. E tudo o que a gente tem aqui dentro, a gente vai colocar aquela policy. Eu tenho ela pronta aqui, tá, galera? Então, não tentem decorar esse camarada aqui, tá? Então, eu vou colocar aqui.

**[07:25]** Tá? Então, essa aqui é a pegada do que a gente vai fazer. Basicamente, o que eu estou falando é que eu vou poder, tá, ter acesso ao service do EKS AWS aqui para a gente. Legal? Basicamente, é isso que a gente vai poder fazer. Legal? Então, a gente criou aqui, baseado, essa role que a gente vai utilizar. Vamos rodar essa parada aqui para ver o que acontece aqui para a gente. Vamos rodar. Maravilha, criou esse camarada aqui para a gente. Agora, o que a gente vai fazer? Vamos aqui na AWS, deixa eu atualizar. E você viu aqui que eu tenho essa minha role que foi criada.

**[08:12]** Full cycle, curso, full cycle, role. Se eu entro aqui nessa minha role, por padrão, ele vai ter o quê? Praticamente, nenhuma policy colocada, tá? Ele tem algo que a gente chama, quer ver, ó. Espera aí. Trust relationship. Aqui, cadê a nossa policy? A gente não adicionou as policies ainda, né? Então, o que eu vou fazer? Eu tenho a role que eu acabei de criar. E agora, o que a gente vai fazer nessa role? Se você olhar, a gente tem até o role ARN, tá vendo? Amazon Resource Name, que é exatamente a role que a gente está.

**[08:57]** Então, o que eu quero fazer? Eu quero pegar uma policy nossa e atachar nessa role. Então, quem tiver acesso e quem fizer parte dessa role vai ter as permissões que aquela policy deixa ali para a gente. Então, como eu vou fazer isso, galera? Eu sei que essa parte é mais chata mesmo, que não dá para descobrir, etc. Tem que ler documentação. Eu estou querendo poupar um pouco o tempo aqui, seu. Então, eu vou colocar assim. Resource AWS IAM Role Policy Attachment. É um role policy attachment, é isso aqui. Legal? E aqui, eu vou chamar o seguinte. Eu vou chamar de cluster e eu vou chamar o seguinte.

**[09:44]** Amazon EKS VPC Resource Controller. Eu podia chamar do nome que eu quisesse. Eu estou seguindo esse padrão, porque é isso aqui que está na documentação. Daí fica mais fácil para você ligar os pontos. E o que eu vou fazer aqui nesse meu caso? Eu vou falar qual é a role que eu acabei de criar. Então, eu vou falar role é igual a amsroleclustername.name. Então, essa é a role que eu criei. E qual que é a policy que eu quero atachar aqui para mim? Opa, ele já colocou aqui para me facilitar. Vamos lá, ARN, AWS IAM, AWS Policy Amazon EKS VPC Resource Controller.

**[10:35]** Está certo. Então, o que eu estou fazendo aqui nesse momento? Eu estou pegando essa policy para que nós possamos utilizar no nosso cluster. Ele vai precisar dessa policy, que é o Resource Controller para o Kubernetes. Então, o nosso cluster vai ter essa role e essa role vai ter essas policies para que o nosso cluster possa executar essas operações. Legal? Então, vamos rodar esse cara aqui também. Vamos lá, meu amigo. Criou aqui para a gente. Vamos ver se eu chegar agora aqui. Role. Vou clicar aqui na minha role.

**[11:22]** E olha só, policy name, AWS VPC Resource Controller. Então, isso aqui é importante. Então, a gente acabou de atachar essa policy aqui para que a gente possa trabalhar com o nosso cluster. Mas a gente tem outra policy que a gente vai trabalhar também, que a gente vai precisar colocar aqui para a gente, que vai ser o seguinte, resource. Galera, eu vou fazer o seguinte, para ficar mais fácil, eu vou copiar esse cara aqui e eu vou trocar esse cara aqui, que vai ser Amazon EKS VPC. EKS. EKS, esse aqui que eu vou mudar.

**[12:09]** EKS Cluster Policy. Legal? E aqui é que eu vou colocar. Então, são essas duas policies que ele precisa, o Resource Controller do Amazon EKS e o Cluster Policy que ele precisa aqui para trabalhar. Legal? Então, vamos lá. Eu vou dar um approve e vamos ver se esse nosso camarada vai rolar aqui. Foi. Se eu chegar agora aqui. Cadê o meu? Não tem. Vamos lá.

**[12:55]** Está aqui. EKS Cluster Policy e EKS Resource Controller. Se eu clico aqui, ele vai trazer as informações aqui que tem. E aqui ele fala, eu permito EC2 criar, eu permito EC2 auto-scaling, eu permito ELB, eu permito ELB v2. Está vendo? Todas essas paradas aqui é o que eu estou deixando o meu cluster fazer, porque se ele não tiver, por exemplo, permissão de criar máquina EC2, como que ele vai criar um cluster K8S? Então, por isso que ele precisa dessas permissões aqui para a gente. Show de bola? Então, no nosso próximo vídeo, agora que a gente já tem essa parada, a gente vai criar o nosso cluster. Show de bola? Então, um grande abraço e até o nosso próximo vídeo.

---

← [Criando security group](../m03-criando-cluster-kubernetes/f311-m03-a10-criando-security-group.md) · [Cluster EKS no ar](../m03-criando-cluster-kubernetes/f311-m03-a12-cluster-eks-no-ar.md) →
