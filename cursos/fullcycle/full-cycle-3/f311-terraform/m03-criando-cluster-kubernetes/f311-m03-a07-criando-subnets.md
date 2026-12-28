---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Criando cluster Kubernetes"
aula: 7
titulo: "Criando subnets"
duracao: "09:33"
status: transcrita
conteudo_id: 7306
video_id: "05c99f6f-d992-4693-9ed3-7acaab81579d"
temas: []
---

# Criando subnets

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Criando cluster Kubernetes](f311-m03-criando-cluster-kubernetes.md)

← [Criando VPC](../m03-criando-cluster-kubernetes/f311-m03-a06-criando-vpc.md) · [Refatorando subnets](../m03-criando-cluster-kubernetes/f311-m03-a08-refatorando-subnets.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente criou a nossa primeira VPC utilizando o Terraform e não doeu, né galera? Eu acho que foi de boas aqui pra todo mundo. E agora o que a gente vai fazer no final das contas? Nós faremos o seguinte. Nós vamos agora começar a criar as nossas subnets e a gente vai avançando basicamente seguindo aquele nosso plano. Então vamos lá aí pra gente ver como é que fica a parada. Então a nossa VPC aqui está criada, eu vou voltar aqui para o nosso VS Code. E agora o que acontece? Eu vou criar a minha subnet. Como que eu crio a minha subnet? Então eu vou fazer o seguinte. Eu vou colocar aqui, resource, e aqui eu vou colocar o seguinte, aws-subnet.

**[00:51]** E aqui eu vou chamar a minha subnet de new subnet 1, eu vou chamar essa aqui. E agora aqui, na minha subnet, se a gente for seguir a documentação, galera, não tem essa de ficar, como que eu posso dizer, ficar decorando as coisas. É muito, mas muito comum você entrar e ver a documentação no padrão. Então você vai ver que na subnet ele precisa da VPC ID e do CIDR block aqui da nossa subnet. Então é isso que a gente vai fazer nesse exato momento. Então eu vou colocar VPC ID. Qual que é o ID da minha VPC? Eu tenho aqui ó, aws-vpc.

**[01:40]** Se ele abriu a minha documentação, toda hora ele faz isso porque eu cliquei duas vezes e apertei o command. .newvpc.id Então agora eu já sei o ID da minha VPC aqui. Então se eu for olhar esse camarada, eu já sei que ele está seguindo mais ou menos o mesmo padrão. E agora aqui, eu vou ter que passar o CIDR block. Então eu vou colocar aqui CIDR block e eu vou passar esse meu CIDR block da seguinte forma. 10.0.0.0.1.0-24 Então é dessa forma como que a gente vai organizar. Wesley, da onde você tirou isso? Vamos lá!

**[02:30]** Se a gente chegar aqui no nosso IP Calculator, colocar 10.0.0.0 e colocar aqui 24, você vai ver, é 24 que a gente colocou? Não, 16. E aqui eu colocar 24, ele vai calcular aqui pra gente, olha só. Então esse vai ser o nosso endereço, a nossa máscara é 16. E aqui a subnet com 24, ele vai deixar eu criar quantas subnets aqui? 1, 2, 3, 4, 5, 6, 7. Ele vai deixar eu criar uma infinidade de subnets. Por quê? Porque quando a gente coloca com barra 24, ele vai deixar aqui a gente criar basicamente com 254 hosts pra gente trabalhar apenas.

**[03:22]** Então eu tenho um monte de subnet pequenininho, posso criar um monte de subnet aqui com 254 IPs aqui rodando. Aqui é o host mínimo e aqui é o host máximo, no final das contas, aqui pra gente. Então é basicamente essa pegada aqui quando a gente vai trabalhar com as nossas subnets. Fechou, galera? Então é basicamente essa pegada que a gente vai fazer. Maravilha? Então vamos lá, eu vou até colocar aqui o nosso Cider Blocks. Deixa eu até fazer o seguinte, acho que vai ficar até mais fácil. Bom, eu já mostro pra vocês que eu vou fazer uma paradinha aqui que vai ficar bem gostosinho aqui pra gente fazer.

**[04:10]** Eu vou deixar isso aqui como zero primeiro. E agora a gente tem que colocar o tag. Nessa minha tag aqui eu vou colocar full cycle subnet 1. Esse aqui é o ponto importante onde a gente vai trabalhar. Uma outra coisa que a gente vai ter que passar pra nossa subnet é a nossa zona de disponibilidade. Então isso aí é um ponto super importante que a gente tem que colocar. Qual que é a nossa zona de disponibilidade? Então vamos aqui na documentação somente pra você dar uma olhada. Então aqui é a utilização básica, e aqui eu posso passar, availability zone, que eu posso colocar. Então aqui é onde ele passa, qual que é a zona de disponibilidade que você quer passar, etc.

**[05:02]** Agora, uma coisa que dá pra gente fazer, e isso aí é bem interessante, é o seguinte. A gente pode pegar essas informações das nossas zonas de disponibilidade e exibir pra gente. Então olha isso aqui que eu tava querendo fazer, que eu tava meio pensativo. Olha só que interessante. Eu posso colocar aqui um data, ou seja, eu vou consultar algum dado. E olha só que muito louco, ele até já trouxe aqui pra mim. Então eu quero pegar as minhas zonas de disponibilidade que estão lá na AWS. E olha só o que eu vou fazer. Eu vou fazer um output aqui, somente pra você entender o que esse cara aqui acaba fazendo.

**[05:49]** Eu vou colocar aqui, content, content não, acho que é o velho. E eu vou colocar aqui os nomes das minhas zonas de disponibilidade. Somente pra gente ver. Vamos rodar o terraform aqui, apply. E somente pra você saber, galera, eu posso dar um terraform apply, menos menos, auto traço approve. Porque daí eu não preciso ficar dando yes toda hora. Vou dar um enter aqui. Vamos ver o que ele vai aparecer aqui pra gente. Ele vai ver que não criou uma VPC, mas olha só que legal, galera. Aqui a gente tem as nossas zonas de disponibilidade que ele trouxe. A, B, C, D, E, F. Então essas são as nossas zonas de disponibilidade que a gente acaba tendo.

**[06:35]** É bem bacana, galera, porque a gente consegue pegar essa informação aqui. Eu acho que eu nem precisava botar o output, né? Com o data só ia? Vamos rodar de novo. Aqui, ó. Ele não ia mudar o output, etc. É, não ia mesmo, a gente tinha que ter o output. Legal? Então vamos pegar uma zona de disponibilidade aqui. Tá? Então olha só o que eu vou fazer. Não quero mais isso. Deixa eu deixar ele ficar aqui. Agora o que eu vou fazer? Eu vou chegar nesse cara aqui e eu vou querer passar a zona de disponibilidade. Então eu vou colocar a viability zone. E aqui eu vou colocar o nome dessa minha zona de disponibilidade.

**[07:22]** Legal? Então eu vou criar agora aqui a minha primeira subnet que a gente acabou fazendo. Legal? Então vamos rodar agora aqui, ó. Um auto approve. Um apply. Vamos ver se ele vai criar aqui a nossa subnet. Criou a nossa subnet. Vamos agora entrar aqui no nosso painel da AWS. Vou clicar aqui em subnets. E tá aqui a nossa subnet bonitona, olha só. Cliquei aqui na minha subnet. Tá vendo a zona de disponibilidade aqui pra gente. Tá? Então isso aqui, galera, é uma parada bem bacana. E a quantidade de IPs que eu tenho baseado no nosso range que a gente pegou. Legal?

**[08:07]** Então isso aqui é um ponto super, mas super importante que a gente vai trabalhar. Agora o que a gente pode fazer aqui também, tá? É o seguinte. Eu posso chegar nesse outro cara aqui. Colocar new subnet 2. Posso colocar na zona de disponibilidade B. E posso colocar esse cara aqui no próximo range do meu cider block. Vou dar um auto approve e ele vai criar a minha outra subnet aqui pra gente. Show de bola. Criou. Vamos dar um atualizar aqui nas nossas subnets. E tá aqui, ó. Deixa eu até filtrar aqui pelo nome, ó.

**[08:53]** Subnet 1 e 2. Ele acabou criando cada um aqui com um bloco diferente pra gente trabalhar. Show de bola, meu povo. Show de bola. Agora o que acontece é o seguinte. Eu quero uma forma um pouco mais automática pra eu conseguir trabalhar com esses caras. E também eu não tô querendo deixar as coisas muito hardcoded. Ou seja, esse full cycle na frente, se eu quiser utilizar pra qualquer outro tipo de aplicação. Eu vou ter que sair alterando tudo isso. Então no próximo vídeo a gente vai dar uma refatorada no que a gente acabou de fazer pra ficar um pouco mais fácil. Fechou? Então vamos lá até o nosso próximo vídeo.

---

← [Criando VPC](../m03-criando-cluster-kubernetes/f311-m03-a06-criando-vpc.md) · [Refatorando subnets](../m03-criando-cluster-kubernetes/f311-m03-a08-refatorando-subnets.md) →
