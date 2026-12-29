---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 3
titulo: "Subnet"
duracao: "01:42"
status: transcrita
conteudo_id: 375
video_id: "3dcd68e4-3da6-4b65-bb42-638a3f133db9"
temas: []
---

# Subnet

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [VPC](../m06-vpc-e-redes/dp14-m06-a02-vpc.md) · [Criando uma VPC](../m06-vpc-e-redes/dp14-m06-a04-criando-uma-vpc.md) →

## Transcrição

**[00:00]** Bom, legal. Então, falei de VPC, você entendeu aí o que é VPC. E o que é uma subnet? O que é uma subrede? Uma subnet é uma subrede criada dentro da VPC. E é importante você entender que a subnet é vinculada a uma zona de disponibilidade. a uma zona de disponibilidade. Lembra que eu falei que a distribuição regional, a distribuição de data centers da AWS é feita através de regiões, que são áreas globais onde a AWS tem um conjunto de data centers e que cada data center é uma zona de disponibilidade, é uma availability zone. Então, toda vez que você cria uma VPC você tá vinculando a VPC uma região e quando você tá criando uma subnet uma subrede você tá vinculando uma zona de disponibilidade então aplicações soluções que você tá rodando com alta disponibilidade você inevitavelmente vai ter ali mais de uma subrede.

**[01:06]** Por quê? Porque se você vai trabalhar com múltiplas zonas de disponibilidade, você vai ter que ter ali várias subnets, você vai ter várias subredes. E nós vamos trabalhar com subnets que são públicas e com subnets também que são privadas. Pô, Fabrício, mas que definição é essa? O que é uma subnet pública e o que é uma subnet privada? A gente vai ver no decorrer das aulas. Então, eu vou mostrar para você agora na prática como montar uma VPC e duas subnets.

---

← [VPC](../m06-vpc-e-redes/dp14-m06-a02-vpc.md) · [Criando uma VPC](../m06-vpc-e-redes/dp14-m06-a04-criando-uma-vpc.md) →
