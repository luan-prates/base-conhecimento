---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 9
titulo: "Route Table"
duracao: "05:05"
status: transcrita
conteudo_id: 381
video_id: "41f025e9-8902-4cb2-b6b8-3f7aa24f3f93"
temas: []
---

# Route Table

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [Internet Gateway](../m06-vpc-e-redes/dp14-m06-a08-internet-gateway.md) · [Conectividade entre EC2](../m06-vpc-e-redes/dp14-m06-a10-conectividade-entre-ec2.md) →

## Transcrição

**[00:00]** Route Table é uma tabela de rotas onde eu coloco todas as regras de rotas que aquela minha subnet vai ter acesso. Então eu vou utilizar o Route Table não só para colocar na internet, não só para colocar acesso à internet, vincular o Internet Gateway, mas a outras subnets. Eu posso colocar a outra VPC. Então todas as regras de rotas são vinculadas ao Route Table. Então agora vamos criar a nossa VPC. Então todas as regras de rotas elas são vinculadas a Route Table. Então agora vamos criar nossa Route Table. Para criar a Route Table eu vou vir aqui em VPC, vou vir aqui em Subnet, no caso já tenho aqui minhas VPCs, vou vir aqui em Subnet e aqui você... opa, Subnet não, em route tables, faz certo que dá certo.

**[00:46]** E agora o que eu vou fazer? Eu vou criar a minha route table. Então eu clico aqui e agora eu vou criar a minha route table. Eu coloco minha RT e coloco aqui pública. Pô Fabrício, mas você vai colocar pública, privada, você vai criar várias Route Tables? Sim, já vou mostrar por quê. Eu vinculo a minha Route Table à minha VPC, certo? E aqui eu posso colocar a tag como é em qualquer objeto na AWS, qualquer serviço. Vou criar aqui a route table, vai entrar aqui ó nas configurações da route table, mas antes de ir para a configuração da route table, vou fazer o seguinte, eu já vou vir aqui e vou criar uma outra route table que vai ser a minha privada, dessa forma aqui, beleza? Crio aqui a minha route table também privada, ah, tem que vincular a VPC, certo? Beleza? Crio aqui a minha Route Table também privada. Ah, tem que vincular a VPC.

**[01:47]** Certo? Beleza. Está aqui funcionando de boa. E agora, o que acontece aqui? O que vai rolar nessa configuração aqui? No caso, eu estou na privada. Eu vou agora aqui na pública. E vou fazer o quê? Essa minha rede, ou melhor, essa minha tabela de rota, ela primeiro tem que ser vinculada à subnet. Se você reparar, deixa eu diminuir aqui um pouquinho o zoom, se você reparar, eu tenho as minhas duas subnets, só que as minhas tabelas de rotas, elas não estão vinculadas a nenhuma route table. Então agora eu vou vincular. Como essa route table aqui vai ser pública, eu vou editar a associação e eu vou colocar aqui na minha subnet pública.

**[02:36]** Certo? É importante o seguinte. A route table ela é vinculada a VPC. Você está pegando aqui a tua tabela de rotas e vinculada a VPC. Você está pegando aqui a sua tabela de rotas e vinculando a VPC. Não é vinculada a subnet. Então, a Routtable abrange todas as suas zonas de disponibilidade. Não é específico a uma zona de disponibilidade. Eu posso utilizar uma Routtable para várias subnets em várias zonas de disponibilidade? Pode, sem problema nenhum, você pode fazer isso. Aqui no caso, estou na mesma zona de disponibilidade, eu vou só vincular aqui a minha subnet pública à route table, mas é importante que você entenda que a route table abrange a VPC inteira.

**[03:26]** Você pode associar a subnet ou não. Isso é muito importante você ter em mente. Beleza. Então agora a minha Route Table está aqui, pública. Beleza. Associei aqui a minha rede, a minha subnet pública. Vamos testar. Rodo aqui. Mes mesma coisa. Por que? Eu criei a route table, vinculei a minha subnet, mas se eu vir aqui nas regras de rota referentes a VPC inteira, a minha rede inteira. Ele sabe chegar em qualquer elemento que está aqui na minha rede, certo?

**[04:14]** Mas fora, que no caso é a internet, ele não sabe. Eu preciso editar aqui as minhas rotas e adicionar uma rota que me leve à internet. Então, eu vou adicionar uma regra para que ele vá para o meu Internet Gateway. A regra aqui, no caso, vai ser, cara, qualquer IP que não seja da minha rede interna, ele vai bater a ONG no meu Internet Gateway e eu vou escolher aqui o Internet Gateway. Tão simples quanto isso. Salvo aqui e agora o carinha aqui eu tenho que ter acesso. Vou cancelar, aplico aqui. Olha só como é que já mudou. Agora eu consigo ter acesso a minha máquina EC2 pública. Eu consigo ter acesso a minha máquina EC2.

---

← [Internet Gateway](../m06-vpc-e-redes/dp14-m06-a08-internet-gateway.md) · [Conectividade entre EC2](../m06-vpc-e-redes/dp14-m06-a10-conectividade-entre-ec2.md) →
