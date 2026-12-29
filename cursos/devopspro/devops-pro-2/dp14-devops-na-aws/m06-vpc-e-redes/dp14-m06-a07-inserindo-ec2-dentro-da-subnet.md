---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 7
titulo: "Inserindo EC2 dentro da Subnet"
duracao: "07:56"
status: transcrita
conteudo_id: 379
video_id: "b8db79db-0590-404e-8806-c2467fb2cc46"
temas: []
---

# Inserindo EC2 dentro da Subnet

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [Criando uma Subnet](../m06-vpc-e-redes/dp14-m06-a06-criando-uma-subnet.md) · [Internet Gateway](../m06-vpc-e-redes/dp14-m06-a08-internet-gateway.md) →

## Transcrição

**[00:00]** Bom, show de bola. Agora, vamos entender o seguinte. Como é que eu vou testar esse cara? Eu vou testar se a minha subnet pública e a privada funcionaram, colocando aqui duas EC2. Uma EC2 na minha rede pública e outra na minha rede privada. Então, agora, vamos vir aqui e adicionar as EC2 aqui nesse ambiente. Vou pegar aqui a EC2, vou criar aqui duas instâncias e vincular nas minhas redes, nas minhas subnets. Então vou rodar aqui a instância. A gente já viu na aula passada como fazer isso. Eu vou vir aqui em Launch Inst launch instance vou colocar aqui minha s2 pública certo deixa eu não vou salvar aqui certo eu vou adicionar aqui a imagem que no caso eu vou trabalhar com a Ubuntu certo vou colocar aqui um free tire beleza vai ser uma maquininha que não vai ter nada demais, certo?

**[01:09]** Arquitetura 64 bits, beleza, aqui no caso foi a definição da imagem, o AMI, aqui eu vou definir a instância, também vou botar um free tire, beleza, aqui no caso eu vou criar um novo key pair, vou botar aqui aula, vou utilizar PEN e vou criar esse key pair ele já baixou aqui para mim e agora eu tenho também as definições de rede e aqui eu vou editar por quê? Porque aqui você vê que ele está botando na rede padrão como foi na aula anterior. E eu não quero isso. Eu vou editar. Vou colocar aqui a parte de VPC. Você vê que aqui eu tenho a default e tenho a minha VPC.

**[01:54]** Eu vou definir na minha VPC. Defini aqui a VPC. E agora eu tenho como colocar aqui na minha subnet privada e na pública. Você nota que toda vez que eu seleciono a VPC, ele me mostra as subnets que fazem parte desse cara. No caso aqui, deixa eu voltar, minha VPC. Eu vou escolher aqui, no caso eu botei a pública. Coloquei aqui a máquina primeiro, a pública. É isso aí. Então, eu vou manter aqui. Cad cadê tá aqui ó vou botar aqui na minha no subnet pública aqui eu posso colocar para ele auto assinar um ip público né para ele criar um ip pública por acessar externamente a gente fez isso também na aula passada. No caso aqui, eu vou habilitar, porque eu quero ter um IP público.

**[02:48]** Aqui são as regras de firewall, o Security Group, a gente não vai cuidar disso agora, eu vou criar aqui um de aula, a gente não vai entrar aqui nesses detalhes, a gente vai ver isso ver isso depois e por conta disso eu vou colocar aqui tudo aberto, vou colocar aqui que, cara, praticamente não tem segurança, praticamente desabilitei firewall, mas a gente vai ver depois como fazer isso em mais detalhes. A parte aqui de storage, beleza? Vou rodar esse carinha aqui para a gente já começar a ver como é que funciona aqui as minhas as minhas S2 acessando externamente utilizando o conceito de rede. Vou rodar aqui de novo, launch instance para a gente rodar aqui uma outra instância, só que agora vai ser a privada, certo?

**[03:48]** Vou colocar aqui a imagem do Ubuntu tá aqui, Ubuntu vou colocar aqui a mesma definição, aqui no caso vai ser free tire, vou definir aqui o key pair vou botar aqui a aula, que foi isso que agora que eu acabei de criar vou editar aqui e colocar a minha PPC, vou colocar aqui no caso a subnet privada, porque agora esse cara é privado. na minha rede privada. O Security Group, eu vou botar ele para utilizar aqui o mesmo Security Group que eu criei antes, porque ele está liberando ali tudo. Beleza, o Storage, eu vou rodar esse carinha e vamos ver aqui o que vai acontecer.

**[04:38]** Bom, beleza, aqui, já terminou aqui a criação. Agora vamos fazer o teste aqui de conectividade lembrando como é que está a estrutura eu tenho uma SE2 dentro da minha subnet pública e eu tenho uma SE2 na minha subnet privada vamos dar uma olhada o que acontece aqui na prática nesse cenário que eu acabei de fazer onde eu criei a subnet coloquei o nome deixa eu abrir aqui o meu terminal eu vou copiar a minha chave né que eu acabei de fazer o download é como eu tô trabalhando com WSR ele foi lá para minha parte no Windows eu vou copiar esse carinha né deixa eu botar aqui downloads certo vai ser aqui o aula.pen e eu vou cop ver aqui no caso ele não pode criar aqui o arquivo vamos fazer aqui a criação, beleza deixou agora listar esse cara .ssh, está aqui, aula.pen. Se eu vir aqui e mudar aqui primeiro, vou ter que mudar aqui chmod, botar aqui 400, mudar aqui a permissão, certo? Dessa forma aqui Agora vamos fazer o seguinte Eu criei aqui a máquina

**[06:26]** E eu vou na pública Pegar aqui o meu IP público E acessar esse carinha Vamos ver o que vai acontecer Vem aqui SSH Vou botar aqui a chave No caso menos i Botar aqui .ssh aula.pen usuário ubuntu arroba aqui o ip executo vamos ver o que que vai acontecer olha lá não acontece nada é por favor mas peraí tu criou aqui a minha AEC2, você colocou aqui na rede pública, colocou aqui na rede privada. Esse carinha aqui, você tem que conseguir acessar.

**[07:14]** Eu tenho o IP público dele, deveria conseguir acessar. Por que eu não consigo fazer isso? que eu não consigo fazer isso? Acontece que eu simplesmente criei a VPC e criei lá a minha subnet pública e a minha subnet privada, mas foi por uma simples nomeação. Eu falei, ó, você é público, você é privado. Só isso não define se uma subrede ela é pública ou se ela é privada. Eu tenho alguns elementos a mais que eu tenho que inserir na minha rede na AWS para fazer isso realmente acontecer. E o primeiro elemento que eu tenho que inserir aqui é o Internet Gateway.

---

← [Criando uma Subnet](../m06-vpc-e-redes/dp14-m06-a06-criando-uma-subnet.md) · [Internet Gateway](../m06-vpc-e-redes/dp14-m06-a08-internet-gateway.md) →
