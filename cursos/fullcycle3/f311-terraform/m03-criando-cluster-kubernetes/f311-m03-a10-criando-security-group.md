---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Criando cluster Kubernetes"
aula: 10
titulo: "Criando security group"
duracao: "07:02"
status: transcrita
conteudo_id: 7309
video_id: "b089b72e-125e-48c2-ad10-d539e6c8bbad"
temas: []
---

# Criando security group

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Criando cluster Kubernetes](f311-m03-criando-cluster-kubernetes.md)

← [Internet Gateway e Route Table](../m03-criando-cluster-kubernetes/f311-m03-a09-internet-gateway-e-route-table.md) · [Criando role e policies](../m03-criando-cluster-kubernetes/f311-m03-a11-criando-role-e-policies.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente deixou a parte de rede do lado, a gente vai começar a mexer e preparar o nosso ambiente para o EKS funcionar, o Elastic Kubernetes Service, legal? Como que a gente vai fazer isso, meu povo? A gente tem algumas tarefas e algumas tarefas dessas realmente não são muito triviais, tá? Inclusive, sem documentação é muito difícil conseguir executar essa parada, mas a gente vai seguir, vamos passo a passo, para que você consiga entender. Primeira coisa que a gente tem que entender é o seguinte, o nosso cluster, ele precisa de uma determinada proteção, porque ele precisa ter acesso à internet para que ele consiga, por exemplo, fazer instalação, para que ele consiga acessar determinadas coisas, ou se você tem uma API que ele precisa fazer consulta, ou seja, ele precisa ter acesso à internet, mas eu não vou deixar ninguém acessar os nossos nós, o nosso cluster, para quem tem internet, então eu tenho que proteger o nosso cluster, por quê? Porque quando alguém for acessar, vai acessar de um load balancer, daí é uma outra história, tá?

**[01:10]** Então, nesse nosso ponto, o que a gente vai fazer? Nós vamos ter que criar um grupo de segurança, um security group, para garantir que ninguém vai acessar esse camarada, legal? Então, vamos lá, o que eu vou fazer é o seguinte, galera, eu vou criar um arquivo aqui chamado de cluster.tf, que é o nosso cluster do Kubernetes, que a gente vai trabalhar, tá? Vamos lá, olha só, então, acabei de criar aqui o meu cluster.tf, e nesse meu cluster.tf, eu tenho que fazer o meu resource, tá? Então, olha só que interessante também, se você olhar aqui na minha AWS, e se você for aqui em security groups, você vai perceber aqui que eu tenho dois security groups, etc, e um desses security groups aqui, inclusive, é o principal, tá? Ele tem aqui default e etc, então, o que eu posso fazer? Eu posso criar um security group, deixa eu ver se um deles aqui mostra qual que é o principal e qual que não é, deixa eu ver, owner, deixa eu olhar aqui, inbound rules, deixa eu ver o outro aqui, acho que esse aqui é o principal que ele já vem. Então, o que acontece, galera? A gente tem que pegar um desses security groups e fazer o que? E dar as permissões exatamente para aquilo que a gente precisa. Então, a gente tem duas opções aqui, uma é criar um novo security group, tá? E utilizar esse cara, e a outra opção é utilizar o security group que é default ali, que ele utiliza. Então, vou fazer o seguinte, olha só, resource, e aqui eu posso colocar AWS security group, legal? E aqui eu posso

**[02:58]** chamar de SG, que é security group, aqui pra mim. Nesse security group, eu tenho que falar qual que é a VPC dele, legal? E aí, a gente tem qual que é aquela grande parada, né? Que é a nossa AWS vpc.newvpc.id. E agora, aqui nesse camarada também, eu tenho que taguear, então vou colocar minha tag, e aqui a minha tag com o meu name, opa, tá? Vou colocar aqui, name, tá difícil, hein? E o meu name aqui, eu vou fazer o seguinte, eu vou pegar aqui, não aqui, colocar aqui, e aqui eu vou chamar de SG, de security group, legal?

**[03:52]** Então, agora que eu tenho esse cara, eu tenho que adicionar algumas regras pra gente, tá? E a gente tem dois tipos de regras, lembra? A gente tem regra de ingress, e regra de egress, lembra? Ingress e de egress. O que eu quero configurar agora, nesse momento, pra esse cara, é minha regra de egress, pra permitir com que o meu cluster, ele tenha acesso à internet, e não pra que as pessoas acessem ele, tá? Então vamos lá, como é que eu faço? Eu coloco assim, egress, e agora aqui, nossa meu deus do céu, eu não quero assustar você, com esse monte de coisa aqui ainda, pera aí, tem hora que ajuda, tem hora que atrapalha, então vamos lá, o que eu vou fazer? Eu vou colocar assim, from port 0 to port 0, quando eu faço isso, eu tô falando todas as portas estão liberadas, e quais protocolos? Todos, quando eu coloco protocolo menos um, é que todos os protocolos estão liberados, e quais IPs que tem acesso? Todos os IPs, legal? Então, basicamente, é essa pegada aqui, que a gente acaba trabalhando, legal? E uma outra coisa que ele tem aqui, que é prefix list ID, eu vou colocar, se ele tiver alguma lista, qualquer coisa, tipo, eu quero zerar isso aqui, eu quero que basicamente, o meu cluster, ele tenha acesso a 100% de tudo, legal? Ou seja, ele pode acessar qualquer site, legal? Então essa que é a minha grande sacada, aqui, que eu vou fazer, deixa eu jogar o meu tags aqui para baixo, só para seguir meio que o padrão que a gente vem fazendo, tá? Então

**[05:33]** vamos colocar aqui, show de bola aqui pra gente. Então, tá aqui o nosso security group, que a gente criou, com a política de egresso, basicamente, liberadinha. Agora, o que eu vou fazer? Vou rodar essa parada aqui, e vamos ver se ele vai criar esse cara aqui pra gente, ele tem que criar um security group, criou o security group aqui pra gente, então vamos ver agora aqui, vamos lá, security groups, e olha só, full cycle security group, legal? E agora, eu vou entrar, agora, aqui nesse security group, e você vai ver a seguinte, inbound rules, ou seja, regras de entrada, ou seja, quando eu quero acessar, não tem nenhuma regra, o cara não pode fazer nada, tá tudo bloqueado. Agora, outbound rules, é aqui ó, todo tráfego, com todo protocolo, com todas as portas, independente do destino, podem ter acesso, tá? Era basicamente isso que eu queria fazer agora aqui, porque fazendo isso, galera, já começa a ficar mais fácil, porque a gente já vai ter o security group, que a gente vai aplicar, quando a gente subir o nosso cluster.

**[06:55]** Maravilha? Então, até o nosso próximo vídeo, porque esse próximo vídeo vai ser pesado, vamos lá.

---

← [Internet Gateway e Route Table](../m03-criando-cluster-kubernetes/f311-m03-a09-internet-gateway-e-route-table.md) · [Criando role e policies](../m03-criando-cluster-kubernetes/f311-m03-a11-criando-role-e-policies.md) →
