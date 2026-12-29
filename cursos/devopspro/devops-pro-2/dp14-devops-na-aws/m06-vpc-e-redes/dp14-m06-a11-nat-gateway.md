---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 11
titulo: "Nat Gateway"
duracao: "04:50"
status: parcial
conteudo_id: 383
video_id: "a10c0ced-8af4-4086-be54-6eeadcf6346d"
temas: []
---

# Nat Gateway

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [Conectividade entre EC2](../m06-vpc-e-redes/dp14-m06-a10-conectividade-entre-ec2.md) · [Seguranca AWS](../m06-vpc-e-redes/dp14-m06-a12-seguranca-aws.md) →

## Transcrição

> A legenda da plataforma termina em 04:17 de 04:50. O restante está pendente.

**[00:00]** O NAT Gateway, ele vai fazer o que? Ele vai fazer com que eu consiga trabalhar com acesso à internet, só que de dentro para fora. De fora para dentro, isso não vai acontecer, certo? Então, agora, o que eu vou fazer? Eu vou criar o meu NAT Gateway, vou criar aqui a minha ponte de internet botando aqui a minha NAT, vou especificar subnet e aqui é importante o seguinte, eu vou colocar aqui minha NAT, certo? E aqui é importante o seguinte, eu vou especificar, ué, porque que não tá aparecendo aqui? Opa, minha VPC, beleza, tá? Agora deixa eu ver aqui minha NATGator, create NATGator, beleza, botar aqui o name minha NAT e agora vou botar aqui a minha, ah tá aqui a minha subnet, tá aqui.

**[01:19]** Aí eu vou colocar agora a subnet, que no caso vai ser a pública. Pô, Fabrício, mas por que a pública? Porque eu quero utilizar esse cara como canal de acesso à internet. Então eu vou colocar ele na minha subnet pública. Coloco aqui a conectividade, que no caso vai ser pública. Vou ter que alocar aqui um endereço IP, certo? Vou alocar aqui o endereço IP e eu vou criar o meu NAT Gateway, certo? Beleza. Criei aqui, ele vai ficar aqui em pending. Deixa eu rodar aqui. Beleza. Beleza, deixa eu atualizar aqui. ele vai ficar aqui atualizando e aí o que eu vou fazer eu vou dar um clear um exit aqui eu vou sair vou para minha máquina pública certo e agora o que eu vou fazer aqui eu vou fazer aqui? Eu vou criar o meu, deixa eu pegar aqui, eu vou pegar aqui a minha route table.

**[02:34]** E o que eu vou fazer? Eu vou pegar a minha route table privada, certo? E vou colocar aqui, associado à minha subnetnet que no caso vai ser a subnet privada coloco aqui edit association boto na minha subnet privada dou um save aqui E agora, vamos ver aqui se vai funcionar. Deixa eu acessar. Beleza, cadê aqui o apt? Não rolou. Vamos ver aqui agora o seguinte. Por que não rolou?

**[03:24]** Porque eu tenho que mudar aqui na minha regra da Route Table. Minha Route Table privada, eu tenho que colocar aqui a minha rota, editar minha rota e adicionar aquela minha rota para fora. E aí, ao invés de colocar o InternetGator, eu vou colocar o NATGator. Salvo aqui. E agora, o que vai acontecer? Vamos ver. Olha lá, agora ele atualizou. Bom, então nessa aula vocês entenderam aí os principais elementos de rede da AWS. VPC, a subnet, o internet gateway, a route table e o NAT gateway. Esses são os cinco principais elementos para que você consiga montar a rede na AWS.

**[04:14]** Sem eles, você não consegue fazer nada.

---

← [Conectividade entre EC2](../m06-vpc-e-redes/dp14-m06-a10-conectividade-entre-ec2.md) · [Seguranca AWS](../m06-vpc-e-redes/dp14-m06-a12-seguranca-aws.md) →
