---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 9
titulo: "Cluster EKS"
duracao: "11:13"
status: transcrita
conteudo_id: 1014
video_id: "a1c2b776-3bc5-4882-94cf-6598905835cc"
temas: []
---

# Cluster EKS

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [Arquivos Roles EKS](../m12-elastic-kubernetes-service/dp14-m12-a08-arquivos-roles-eks.md) · [Node Groups](../m12-elastic-kubernetes-service/dp14-m12-a10-node-groups.md) →

## Transcrição

**[00:00]** Então agora que eu tenho as minhas roles criadas, vamos criar aqui o cluster Kubernetes, o meu cluster EKS. Para saber qual resource que eu devo utilizar aqui para criar o meu EKS, eu vou voltar lá na documentação do meu provider e vou procurar aqui, documentation e vou colocar aqui EKS. Opa, vou ter errado aqui, faz certo que dá certo. EKS vai aparecer aqui para mim o recurso para eu poder criar. Deixa eu procurar aqui, eu acho que Kubernetes tem aqui, EKS Cluster. Lembrando, isso aqui cria o meu cluster Kubernetes, o meu serviço do EKS.

**[00:46]** Eu não estou criando aqui os worker nodes ainda, não estou criando nada disso. Aqui é só o cluster Kubernetes. E aqui eu tenho uma estrutura inicial que eu posso utilizar. Eu vou pegar esse cara aqui como base e vou colocar aqui no meu VS Code. Então, deixa eu abrir aqui o VS Code. Eu vou criar aqui mais um arquivo que eu vou chamar de eks.tf Poderia ser Kubernetes, enfim, não tem problema nenhum. Eu vou colar esse cara, mas aqui eu vou ter algumas alterações. Primeira coisa, eu vou definir aqui na o nome desse cara na minha estrutura vou colocar aqui e caes cluster né o nome dele como variável aqui no meu projeto o nome do meu recurso aqui no projeto vou colocar aqui o nome do curso a kubernetes que tá aqui no velho e bols né Lembrando eu tenho que utilizar aqui o mesmo nome que eu defini aqui nas tags de network, eu tenho que colocar aqui o mesmo nome, então é uma boa prática você utilizar variables, colocar locals, enfim, para você garantir que caso você altere em um lugar, vai ser replicado ali em tudo.

**[02:05]** Então aqui no caso, vou botar aqui var eks name, certo? E aí aqui eu preciso definir qual vai ser a role que eu vou utilizar aqui nesse cluster. Então no caso, eu vou pegar aqui o nome da role que eu criei, e a M, que no caso aqui é o master role, é aqui a role referente ao meu control plane, ao meu master no Kubernetes. No caso aqui, vou botar EKS master role ARN, certo? Aqui no caso eu estou pegando o ARN, certo? Aqui no caso eu estou pegando o ARN, o nome do resource dessa minha role para definir aqui.

**[02:51]** Beleza, então agora eu defini o nome, defini a role, eu preciso agora fazer as configurações de VPC, então aqui eu preciso adicionar as minhas redes públicas e privadas, eu preciso colocar aqui todas as subnets eu botei rede, mas na verdade é subrede eu preciso colocar aqui todas as subnets que vão fazer parte desse cluster que o Kubernetes vai poder gerenciar, tanto pública quanto privada então aqui como eu vou unir duas coleções não vou unir dois conjuntos de subnet que são as privadas e as públicas que eu tenho aqui no meu módulo de Network eu preciso pegar todas essas redes eu vou fazer o seguinte eu vou utilizar aqui uma função do terraform chamada com o cat para ele concatenar as minhas listas e ele me dá aqui ó é as subnets públicas e privadas do meu módulo VPC então aqui eu tô acessando todas as subnets do módulo que eu tô utilizando para criar minha VPC aí eu vou pegar a pública e a privada e vou colocar aqui os subnets aí diz certo beleza coloquei aqui e agora eu vou fazer o seguinte deixa eu ver aqui ela tá certo então agora o que que eu vou aqui? Eu vou adicionar aqui também o endpoint, o tipo de acesso que eu vou fazer aqui no meu endpoint do Kubernetes.

**[04:35]** Como é que eu vou acessar o API Server, o endpoint onde eu consigo executar o kubectl. Eu posso colocar aqui o acesso público, privado ou os dois. Se eu coloco aqui o acesso privado, o que vai acontecer? Eu não vou conseguir acessar publicamente esse cara. Eu não vou conseguir acessar diretamente da minha máquina. Eu vou ter que utilizar um bastion host aqui, vou ter que fazer um jump server, vou ter que entrar aqui na minha rede da AWS para poder executar os comandos e fazer as operações. Se eu colocar publicamente apenas, o que vai acontecer? Eu só vou conseguir acessar esse cara pela internet.

**[05:22]** E fazendo dessa forma não é uma boa prática. Por quê? Porque o acesso interno vai estar fechado. E aí os meus worker nodes vão se comunicar com o cluster Kubernetes só pelo endpoint externo. Eu vou ter que sair da minha rede da AWS e acessar o meu cluster pela internet. Cara, de cara não parece algo interessante. pela internet. Cara, de cara não parece algo interessante. Então o que eu vou fazer aqui? Eu vou definir o acesso como privado, porque eu quero que os meus worker nodes acessem o cluster internamente na rede, e eu vou botar aqui o público também como verdadeiro, porque eu quero acessar esse cara publicamente através da minha máquina e aqui eu posso colocar também o public access cider block ou seja qual é o bloco de rede qual é o range de rede que eu aceito que acesse aqui é publicamente a minha o meu endpoint eu poderia por exemplo colocar aqui o meu IP poderia colocar aqui o meu IP, poderia colocar aqui o CiderBlock da minha rede, ou o meu próprio IP para poder liberar o acesso só para a minha rede.

**[06:30]** Mas aqui no caso eu não vou fazer isso, eu vou colocar aqui qualquer um pode acessar. Mas é uma boa prática você colocar aqui o acesso o mais limitado possível, botar o mínimo de acesso aqui pra o seu endpoint, mas aqui é um exemplo, é aula, não tem problema agora, o que que eu vou fazer aqui, como o meu cluster kubernetes, ele depende aqui da criação da minha role e da minha policy aqui, o que que eu vou fazer, eu vou criar aqui uma dependência em cima dessa policy que eu criei aqui para a minha role, que vai trabalhar com o Kubernetes.

**[07:15]** Assim, eu garanto a ordem de execução. Eu garanto que esse cluster Kubernetes só vai ser criado depois que a policy for criada e vinculada ali à minha role. Então, no caso, eu vou pegar aqui o IAM e vou colocar aqui esse carinha, certo? Aqui. Deixa eu pegar aqui, policy attachment, beleza? Colocar esse carinha aqui, beleza? Dessa forma eu garanto essa dependência, ok? Beleza, então é só isso aqui, é simplesmente isso, eu tenho a criação aqui do cluster Kubernetes. Agora eu vou vir aqui, deixa eu pegar aqui o meu arquivo, meu projeto e eu vou executar aqui o terraform, apply e aí ele vai mostrar o meu plano de execução deixa ele terminar aqui. Ah, que beleza ele terminou, mostrou aqui o meu plano de execução e aí ele no caso só só vai criar o cluster Kubernetes, que eu já criei ali as minhas roles e tudo mais.

**[08:30]** Então, eu venho aqui, dou um yes, e ele vai criar aqui o cluster Kubernetes. Esse processo, ele demora bastante. Leva em torno aí uns 12 minutos para ele criar esse cluster. Então, cara, dá tempo para você tomar um café e lá dar uma respirada para poder esperar aqui a criação. E é por isso que é importante você utilizar o Terraform, porque com simplesmente um comando você cria aí tudo o que é necessário. VPC, IAM, ou melhor, as roles, o cluster Kubernetes, os worker nodes que a gente vai fazer depois. Então, vamos esperar esse cara aqui terminar. Como eu disse, ele leva mais ou menos uns 12 minutos. E aí, a gente continua.

**[09:16]** Aqui, ele terminou de fazer a criação. Você vê que levou por volta de 10 minutos, 11 minutos para criar. Então, é um processo que demora. Mas vamos lá conferir agora se eu tenho o cluster Kubernetes criado. Para isso, eu vou entrar aqui no meu painel da AWS. E eu vou procurar aqui o EKS. Deixa eu botar aqui EKS. E aí, eu tenho aqui o cluster, o serviço do cluster. E aqui eu vou ter o meu cluster Kubernetes. Então se eu entrar aqui, ele vai mostrar aqui as informações do meu cluster Kubernetes, qual é a versão, no caso eu estou na norte da Virgínia. Se eu vir aqui em Compute, eu consigo ver os Node Groups, certo? E aí eu tenho aqui Fargate ou EC2, e você vê que eu não tenho nada, eu não tenho aqui nenhum Node Group ainda, certo? E aí eu tenho aqui, ó, Fargate ou EC2 e você vê que eu não tenho nada, eu não tenho aqui nenhum Node Group ainda criado, então eu não tenho nenhum worker node criado, mas eu já tenho o cluster Kubernetes.

**[10:14]** Se eu pegar aqui agora e entrar aqui no meu terminal e executar o comando pra fazer a configuração do meu kubectl, que é o aws-eks-update-kub-config, passando aqui o nome do meu cluster, deixa eu ver qual é mesmo, que eu coloquei aula EKS, se eu colocar aqui e executar, ele vai configurar aqui e se eu executar aqui agora, kubectl get nodes, eu tenho o cluster kubernetes criado, eu já tenho acesso a um cluster kubernetes, tanto que ele está se comunicando, mas quando eu executo kubectl get nodes, eu não tenho nada, eu não tenho nenhum nó ainda criado.

**[11:07]** Então, agora, no próximo vídeo, a gente vai criar o node group.

---

← [Arquivos Roles EKS](../m12-elastic-kubernetes-service/dp14-m12-a08-arquivos-roles-eks.md) · [Node Groups](../m12-elastic-kubernetes-service/dp14-m12-a10-node-groups.md) →
