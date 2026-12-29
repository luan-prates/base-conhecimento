---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 4
titulo: "Criando uma VPC"
duracao: "06:00"
status: transcrita
conteudo_id: 376
video_id: "95ede84e-b379-4cb4-9b33-df78870d2ad8"
temas: []
---

# Criando uma VPC

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [Subnet](../m06-vpc-e-redes/dp14-m06-a03-subnet.md) · [Cidr Block](../m06-vpc-e-redes/dp14-m06-a05-cidr-block.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos criar aqui a nossa VPC primeiro, certo? Eu, revisando aqui, eu vou estar aqui na área, na região da Virgínia, porque eu estou rodando aqui um ambiente de aula, estou rodando aqui um ambiente didático. Então aqui eu vou rodar na Virgínia o nosso ambiente, certo? Então eu vou criar aqui a VPC para isso eu já tenho aqui né serviços recentes que eu utilizei a VPC mas eu vou te mostrar o caminho completo eu posso vir aqui em search e vir aqui em VPC e eu vou criar aqui a minha VPC a minha minha Virtual Private Cloud. Certo? Então agora, vamos entrar aqui.

**[00:46]** E aqui, no serviço de VPC, você vai ver aqui todos os serviços referentes a VPC. VPC, Subnet, Route Table, Internet Gateway. A gente vai ver aqui boa parte desses caras. E aqui embaixo tem mais alguns itens de segurança que a gente vai ver na aula seguinte. Depois que eu ensinar para você a base de rede, VPC, subnet, route table, a gente vai ver também sobre segurança, utilizando os networks ACLs e também os security groups. Mas vamos focar aqui primeiro em VPC. Se eu vir aqui em VPC, eu tenho aqui a minha VPC criada por padrão na AWS. Então, toda vez que você tem uma VPC default na AWS, que você cria uma conta na AWS, você vai ter essa subnet aqui, essa VPC padrão, certo? Então, agora a gente vai criar aqui a nossa primeira vpc e para isso eu vou vir aqui ó na opção create vpc e aqui eu vou botar todas as definições de vpc que eu todas as definições da minha vpc então aqui eu tenho duas opções eu tenho tenho como colocar VPC only e como colocar VPC and more.

**[02:06]** O que quer dizer isso? Eu posso criar não só a VPC, mas todos os elementos vinculados à minha VPC. Eu posso colocar o route table e outros elementos de conectividade. Mas eu quero mostrar para você passo a passo, eu quero que você entenda todo o processo de criação. Então aqui eu vou colocar somente a VPC. Vou colocar aqui somente que eu vou criar a VPC. E agora eu vou colocar aqui minha VPC. Vai ser o nome da minha VPC. Primeiro ponto aqui é botar a definição do nome da minha VPC. primeiro ponto aqui é botar a definição do nome da minha VPC em seguida eu vou definir aqui o IPv4 a versão 4 do meu CIDER block então o que que eu vou colocar aqui 10.0.0.0 barra 16 esse cara aqui é importantíssimo quando a gente fala na criação de rede, quando a gente vai criar a rede não só na AWS, mas também em qualquer ambiente computacional.

**[03:13]** Todos os cloud providers vão utilizar aqui o conceito de CiderBlock, você vai utilizar isso em data center. A gente vai ver isso em seguida, depois que criar aqui a nossa VPC, certo? Então, beleza. Aqui eu posso escolher também IPv6, o Cider Block do IPv6. Eu aqui, no caso, não vou trabalhar com IPv6, só vou trabalhar com IPv4. Então, aqui eu vou passar. Aqui, no caso, o Tennis, se eu vou utilizar o default ou o dedicado, eu vou utilizar aqui o default. O dedicado é quando você quer montar um ambiente dedicado a você, utilizar uma infra dedicada. Eu não quero isso agora, então eu vou deixar aqui no default. Por quê? Porque isso aqui é mais caro.

**[03:59]** Você tem ali um ambiente dedicado para você, mas você vai pagar mais por isso. Se eu quisesse colocar aqui outras tags, eu também colocaria. um ambiente dedicado para você, mas você vai pagar mais por isso, certo? Se eu quisesse colocar aqui outras tags, eu também colocaria, no caso, ele está sempre adicionando aqui a tag name e o nome da minha VPC. Se eu quisesse colocar aqui, sei lá, projeto, vamos botar aqui, projeto, vamos botar aqui, aula DevOps Pro, posso paguear aqui também. Aula DevOps Pro. Posso taguear aqui também. Utilize sempre tag para você ter ali a governança dos seus elementos. Para você saber para que você criou esse cara. Quem está utilizando. Para qual projeto. Qual equipe está utilizando. Qual ambiente. Se você está utilizando produção, homologação. Enfim, utilize aqui sempre tag para isso. Beleza?

**[04:44]** E agora eu vou criar aqui a minha VPC mesmo que eu falei que a VPC ela é criada por região então quando eu venho aqui em VPC eu botei aqui as minhas duas vezes a default e também a minha VPC aqui no caso eu tô na na Virginia, estou utilizando aqui o S-IST1. Se eu vir aqui para Ohio, esse cara vai mudar. A minha VPC não vai estar aqui, só vai ter a default daquela região. Por quê? Porque a VPC é alincada por região. Então, preste atenção sempre nesse detalhe, certo? Assim como vários outros elementos de cloud, a VPC é vinculada a uma região. Então, vou utilizar aqui no caso, minha VPC vai ser a definição da minha VPC, da minha Virtual Private Cloud.

**[05:38]** Beleza, criei aqui a minha VPC, mas como eu disse, eui aqui ó um carinha chamado Cider Block botei essa definição aqui 10.0.0.0.0 barra 16 antes da gente continuar a falar sobre subnet deixa eu te mostrar esse conceito para que você entenda porque que eu utilizei ele

---

← [Subnet](../m06-vpc-e-redes/dp14-m06-a03-subnet.md) · [Cidr Block](../m06-vpc-e-redes/dp14-m06-a05-cidr-block.md) →
