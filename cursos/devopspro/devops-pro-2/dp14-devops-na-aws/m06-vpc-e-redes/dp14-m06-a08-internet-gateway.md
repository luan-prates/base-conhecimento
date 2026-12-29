---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 8
titulo: "Internet Gateway"
duracao: "02:40"
status: transcrita
conteudo_id: 380
video_id: "1907ea7d-96ed-4923-a89b-a572b6500226"
temas: []
---

# Internet Gateway

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [Inserindo EC2 dentro da Subnet](../m06-vpc-e-redes/dp14-m06-a07-inserindo-ec2-dentro-da-subnet.md) · [Route Table](../m06-vpc-e-redes/dp14-m06-a09-route-table.md) →

## Transcrição

**[00:00]** O que é o Internet Gateway? O Internet Gateway é o meu serviço, o meu elemento na AWS que faz a conexão da minha rede da AWS com a internet. O meu canal de acesso à internet direto da AWS, direto da VPC na AWS. Então, o que eu tenho que fazer aqui agora? Eu tenho que colocar o Internet Gateway dentro da minha VPC na AWS. Então, o que eu tenho que fazer aqui agora? Eu tenho que colocar o Internet Gateway dentro da minha VPC. Para quê? Para que essa minha rede tenha acesso à internet. Então, vamos fazer isso aqui agora. Eu vou vir aqui. Vou vir em VPC. Certo? VPC. E vou fazer aqui a criação do Internet Gateway e vincular ele à minha VPC.

**[00:46]** Então, vem aqui Internet Gateway, Create Internet Gateway, minha Internet Gateway, vou botar aqui minha IG, definir aqui o nome, poderia colocar a tag e eu vou criar o Internet Gateway. Aí, beleza, criei a Internet Gateway. Pô, já posso utilizar não porque repare o seguinte eu criei internet gateway tá aqui o id da minha internet gateway mas olha o estado dela detached que que acontece eu criei a internet gateway mas eu não vinculei eu não fiz o attach na minha VPC. Então, além de criar a VPC, eu tenho que também attachar ela, eu tenho que vincular ela à minha VPC, certo?

**[01:33]** Então, eu vou pegar aqui o Internet Gateway e vou fazer aqui o attach to VPC. Venho aqui, vou botar na minha VPC e agora eu vinculo. Já venho aqui e coloco. Certo? Pô, beleza. Então agora a minha VPC ela tem um canal de acesso à internet. Ela tem um gateway de acesso à internet. Então, quer dizer que isso aqui faz funcionar? Eu vou conseguir acessar a minha máquina EC2? Vamos dar uma olhada. Olha lá. Até lá, olha. Até aí, nada. Não funcionou. Não consegui fazer funcionar ainda. O que acontece aqui? Eu criei a minha VPC, criei as subnets, criei o Internet Gateway para ter ali o canal de acesso à internet, mas falta eu colocar as regras de rota na minha sub rede, para que? Para que eu consiga ter o direcionamento de rota de rede para internet e para isso eu utilizo o route table.

---

← [Inserindo EC2 dentro da Subnet](../m06-vpc-e-redes/dp14-m06-a07-inserindo-ec2-dentro-da-subnet.md) · [Route Table](../m06-vpc-e-redes/dp14-m06-a09-route-table.md) →
