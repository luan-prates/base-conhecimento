---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 6
titulo: "Criando uma Subnet"
duracao: "03:53"
status: transcrita
conteudo_id: 378
video_id: "cb7bb332-ca45-4634-84f5-0ff85913c9ba"
temas: []
---

# Criando uma Subnet

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [Cidr Block](../m06-vpc-e-redes/dp14-m06-a05-cidr-block.md) · [Inserindo EC2 dentro da Subnet](../m06-vpc-e-redes/dp14-m06-a07-inserindo-ec2-dentro-da-subnet.md) →

## Transcrição

**[00:00]** Entendido então esse ponto do CiderBlock, deixa eu fechar aqui esses caras, vamos voltar aqui para a nossa tela da AWS. Eu vou criar agora dentro da minha VPC as minhas subnets. Vou vir aqui, deixa eu voltar lá para aquele desenho. Eu vou montar esse cenário aqui, onde eu tenho a minha rede na AWS, a minha VPC dentro da AWS, vou criar uma rede, uma subrede pública e uma subrede privada. Esse aqui vai ser o nosso objetivo. Então, eu venho aqui, vou vir agora aqui em subnet, aqui eu já tenho várias subnets que fazem parte da minha VPC padrão.

**[00:45]** Eu vou vir aqui em subnet e eu vou criar a minha primeira subnet. Aqui, no caso, eu vou criar duas subnets. Eu vou criar uma pública e uma privada. Dessa forma, eu vou primeiro ter que especificar a VPC que eu vou utilizar. No caso, eu vou utilizar a minha VPC. Poderia utilizar No caso, eu vou utilizar aqui a minha VPC. Poderia utilizar a default, mas não vou utilizar a minha VPC. E ele já me dá aqui uma estrutura para eu criar a minha primeira subnet. Eu vou utilizar aqui o nome minha subnet traço pública. Eu vou criar uma pública e uma privada. Então então eu vou botar minha subnet pública lembra que eu falei que cada subnet ela é vinculada a uma zona de disponibilidade que sempre que eu crio uma subnet ela é vinculada a uma zona de disponibilidade então aqui eu vou ter que definir a minha zona de disponibilidade qual zona de disponibilidade eu vou especificar essa subnet?

**[01:49]** Eu vou vincular essa subnet. No caso, eu vou utilizar aqui a 1A. No nosso cenário, como eu vou trabalhar com uma pública e uma privada, as duas vão estar aqui na mesma availability zone, na mesma zona de disponibilidade. Aqui, eu já vou ter que utilizar o CIDR block, eu vou especificar o endereço da minha subrede. Eu vou utilizar aqui o 10.0.0 barra 24. Então, aqui eu já estou definindo, o 10, o 0 e o primeiro 0 vão ser endereços referentes à rede. Eu só vou ter aqui o último como endereços de dispositivo.

**[02:35]** Tem aqui as tags, se eu quiser adicionar aqui tags também. E aqui eu poderia já criar diretamente a subnet, depois entrar na tela de listagem, criar outra subnet, mas eu tenho aqui a opção de adicionar direto mais uma subnet. Então, eu vou fazer isso, já vou colar aqui a estrutura do nome, no caso, ao invés de pública, vai ser privada, certo? E eu vou escolher a mesma availability zone, a mesma zona de disponibilidade. O CIDR Block vai ser diferente, não pode ser igual, porque vai ser outra subnet, mas ele precisa estar ali na mesma definição do CIDR Block. No caso, eu vou botar aqui 10.0.1.0 barra 24. Então, eu tenho uma subnet 10.0.0.0 barra 24 e eu tenho aqui a 10.0.1.0 barra 24.

**[03:33]** Certo? Agora, eu venho aqui e crio as minhas subnets. Deixa eu terminar aqui. Beleza. Criei aqui a minha subnet. A minha subnet privada e a minha subnet pública. Esses dois aqui acabaram de ser criados. Beleza?

---

← [Cidr Block](../m06-vpc-e-redes/dp14-m06-a05-cidr-block.md) · [Inserindo EC2 dentro da Subnet](../m06-vpc-e-redes/dp14-m06-a07-inserindo-ec2-dentro-da-subnet.md) →
