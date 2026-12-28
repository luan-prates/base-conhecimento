---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Módulos"
aula: 3
titulo: "Iniciando módulo do EKS"
duracao: "07:47"
status: transcrita
conteudo_id: 7320
video_id: "46b781f0-a53f-46fc-bf2c-55b06b33df94"
temas: []
---

# Iniciando módulo do EKS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Módulos](f311-m04-modulos.md)

← [Criando módulo de VPC](../m04-modulos/f311-m04-a02-criando-modulo-de-vpc.md) · [Finalizando módulos](../m04-modulos/f311-m04-a04-finalizando-modulos.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior o que a gente fez? Nós criamos o nosso primeiro módulo e parece que foi muito fácil, foi muito fácil pra falar a verdade, mas você vai perceber que um módulo às vezes depende de informação do outro, de coisas desse tipo, então provavelmente a gente vai ter que voltar lá ainda, mas o grande ponto é que sim, nós criamos já o nosso primeiro módulo, então vamos continuar criando o nosso módulo aqui do nosso EKS, vamos lá. Seguinte meu povo, seguinte, seguinte, seguinte, nós já temos o nosso primeiro módulo e eu vou criar aqui o meu segundo módulo chamado de EKS, do Elastic Kubernetes Service, aqui que a gente precisa. E não diferente do outro, eu vou criar aqui os arquivinhos que eu estava querendo, boa prática tá? Criar o main, vou criar aqui pra mim também o output.tf e vou criar aqui também o variables.tf Maravilha? Então qual que é a primeira coisa que eu tenho que me preocupar aqui nesse momento? Seguinte, eu vou pegar aqui o meu cluster, vou copiar exatamente da forma como a gente tinha feito, legal? E agora eu vou chegar aqui, vou colocar no Wesley, eu não estou acreditando, vai ser só isso? Não, a gente vai ter que fazer algumas alterações aqui. Primeira coisa, se você perceber, aqui a gente está passando o AWS VPC, NeoVPC ID, eu não sei se você percebeu, mas esse cara aqui

**[01:40]** fazia referência pra VPC quando a gente nem estava trabalhando com módulos e é aqui que a coisa já começa a mudar. Por quê? Porque eu vou precisar das informações da minha VPC, legal? E é aí que a gente vai começar a se organizar. Então como que eu vou conseguir informações da minha VPC? Eu vou trabalhar com variáveis, então eu vou trabalhar com variável e eu não vou ter problema nenhum na hora que eu for trabalhar com a minha VPC. Então eu vou colocar o seguinte, olha, vou chegar aqui e vou colocar var.vpcid, mas pra eu fazer isso, adivinha o que eu vou ter que fazer? Eu vou ter que criar uma variável aqui chamada de vpcid aqui pra mim.

**[02:32]** Então eu vou colocar aqui, variable vpcid, eu vou precisar passar essa variável pra esse módulo, senão não vai rolar, legal? Show de bola, então vamos lá. Então estou no meu cluster.tf, eu vou até fechar aqui pra não confundir a gente. Vamos no main.tf aqui. Então aqui a gente tem o prefixo que a gente vai precisar utilizar, certo? Então vamos copiar o prefixo que a gente vai precisar utilizar o nosso prefixo aqui. Então variables, eu vou precisar do meu prefixo. Show de bola. O que mais que eu vou precisar? Prefixo e o cluster name. Então o que eu vou fazer? Eu vou pegar meu cluster name daqui e vou jogar pra minha variável aqui.

**[03:24]** Tem o meu cluster name aqui todo bonitão pra eu precisar utilizar. Então eu tenho var prefix, var cluster name, perfeito aqui pra gente. E agora é o seguinte, imrow etc, prefixo, cluster name, retentions, a gente vai precisar passar o retention days. Então vou copiar aqui o retention days, vou colocar nessas variáveis aqui que a gente precisa do retention days aqui também, legal? O que mais que nós precisamos aqui? Vamos lá. Eu estou aqui descendo e quando você olhar, você vai perceber que eu preciso dos IDs das minhas subnets. Então olha só que interessante, a gente estava pegando essas informações do relacionamento anterior.

**[04:20]** A gente criou um resource chamado subnets, onde a gente pegava os IDs. Isso aqui não vai mais rolar. Eu vou pegar isso aqui também, deu uma variável, olha só que interessante. Eu odeio quando eu copio e colo alguma coisa aqui no meu Terraform e o meu módulo aqui do VS Code sai querendo abrir janelas. Então vamos lá. Seguinte, eu vou precisar de uma VPC ID. Então vamos lá. Eu vou colocar .subnetsid .subnetsids Show de bola aqui para mim. E aqui eu vou precisar colocar esse cara aqui.

**[05:05]** Variable .subnetsids E aqui eu já consigo utilizar. Esse cara inclusive vai ser uma lista. Vamos lá. Agora eu tenho o meu security group e estou feliz da vida aqui. Eu acredito que eu terminei aqui essa parte. Então o que eu vou fazer? Eu vou chegar aqui e eu vou apagar o meu cluster.tf que eu não vou precisar mais dele. Show? Show de bola. Perfeito. Estou feliz e contente. Porém o que eu vou fazer agora? Eu vou clicar nesse nodes.tf. Vou copiar tudo nele. Vou deixar tudo nesse nosso main aqui. Olha só. Vou chegar aqui nesse final e vou pegar o nosso nodes.tf.

**[05:59]** Vamos subir aqui. Security group Cluster E aqui a gente começa com o node. Então eu tenho o var prefix Eu tenho o cluster name como node. Perfeito. O imrole está certinho. Imrole está certinho. Imrole está certinho. E agora aqui eu preciso do cluster name. Perfeito. .subnetsids. Aqui também a variável. .subnetsids. Depois a gente poderia colocar os instance types aqui pra gente. Inclusive .subnetsids. Vou até tirar esse último resource aqui.

**[06:50]** Aqui. Vou deixar só com uma máquina. E eu vou colocar aqui t3.micro. T3.micro aqui pra gente. Show? E aqui eu tenho algumas variáveis. DesiredSize, MaxSize e MinSize. Então eu sei que esse aqui tá aqui pra gente. Vou copiar. Vou no nosso outro de variables. Vou colar aqui. E agora eu tenho todas as variáveis que eu preciso aqui pra trabalhar com o nosso módulo. Perfeito? Eu acho que está muito claro o que a gente acabou de fazer. Agora que a gente criou esse nosso main.tf a gente tem que continuar fazer alguns ajustes. A gente vai fazer isso no próximo vídeo.

**[07:38]** Pra um input gerar um output que o outro módulo vai utilizar. Mas isso aqui vai ficar mais claro no nosso próximo vídeo. Então vamos nessa.

---

← [Criando módulo de VPC](../m04-modulos/f311-m04-a02-criando-modulo-de-vpc.md) · [Finalizando módulos](../m04-modulos/f311-m04-a04-finalizando-modulos.md) →
