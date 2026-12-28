---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 14
titulo: "Subnets"
duracao: "06:19"
status: transcrita
conteudo_id: 11785
video_id: "bf84ea4d-8006-4ece-8e5b-f7911f5274c7"
temas: []
---

# Subnets

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [VPC criação](../m03-aws/f314-m03-a13-vpc-criacao.md) · [Ec2 subnet](../m03-aws/f314-m03-a15-ec2-subnet.md) →

## Transcrição

**[00:00]** Para isso, eu volto aqui no meu painel da AWS e aqui eu tenho subnets. Se você abrir aqui a listagem de subnets, você vai ver aqui uma porrada de subnets que estão vinculadas à VPC default. Lembra que eu disse que cada subnet é vinculado a uma zona de disponibilidade? Aqui eu tenho as subnets vinculadas às zonas de disponibilidade. Aqui, no caso, é a região. E aqui, no caso, é a subnet vinculada à VPC padrão. Nós vamos criar agora as nossas subnets. E eu vou colocar aqui, create subnet, e aí eu vou vincular aqui a minha subnet, ou melhor, a minha VPC, a VPC que eu acabei de criar.

**[00:53]** Ele já me fala o cider block associado. E aqui eu vou colocar a minha subnet. Eu vou trabalhar aqui com um conceito de subnet pública e subnet privada. O que é esse lance de subnet pública e subnet privada? Basicamente, a subnet pública tem acesso à internet e a subnet privada não tem. Ela não tem acesso à internet. Ela não expõe os elementos de infraestrutura que fazem parte dessa subnet. Então, eu vou criar uma privada e uma pública. Então, aqui eu já vou nomear FC subnet... Vou botar aqui, subnet pública, certo?

**[01:44]** Vou botar aqui, FC minha subnet pública, certo? Aqui eu tenho que escolher a zona de disponibilidade. Eu vou colocar ambas na mesma zona de disponibilidade, que aqui, no caso, o esquema vai ser mais ou menos esse aqui. Eu não vou utilizar zona de disponibilidade. Várias zonas de disponibilidade. Uma aqui vai ser pública e a outra aqui vai ser a minha privada, ok? Essa aqui vai ter acesso à internet, vou colocar aqui um verdinho. E essa aqui, no caso, não vai ter, certo? Não vai ter acesso à internet.

**[02:29]** Vai ser mais ou menos dessa forma aqui. Então, eu vou colocar aqui a pública, depois a gente vai criar a privada. Eu vou escolher a zona de disponibilidade, no caso, o S-IST1A, certo? Aqui eu vou colocar o CIDER block. Eu vou deixar o 10.0.0.0 mesmo, mas aqui eu vou colocar... Ah, não, aqui, no caso, é o CIDER block da VPC. Aqui eu crio da subnet. Aí eu vou colocar 10.0.0.0 barra 24, para poder derivar a minha subnet. Então, aqui, eu vou ter 256 IPs disponíveis para colocar meus elementos de infraestrutura.

**[03:15]** Então, eu coloco aqui dessa forma, crio aqui a PEG, se eu quiser, no caso, eu não quero, e eu posso adicionar uma nova subnet. No caso, eu vou colocar aqui, subnet privada. Uma vai ter acesso à internet e outra não. Vou botar a mesma zona de disponibilidade, o S-IST1A. Aqui é a VPC, o CIDER block da VPC. E aqui, como eu já estou trabalhando com esse CIDER block aqui, o 10.0.0.0 barra 24, eu tenho que pegar aqui e mudar. Se eu colocar aqui, vai dar ruim, porque ele não vai deixar eu salvar. Se eu colocar aqui, dessa forma, aqui, 10.1.0.1.0, ele também não vai deixar, por quê?

**[04:04]** Porque esse carinha vai estar em um outro range de rede. Aqui, no caso, eu reservei para a rede o 10.0, no caso, lá é zero. Se eu botar aqui o 1, eu já estou indo para uma outra rede. Então, esse carinha não vai deixar fazer o cadastro. Eu tenho que colocar aqui, 0. Posso até testar aqui. Se eu colocar aqui, create, ele diz, não faz parte do CIDER block da VPC. Se eu colocar aqui 0.1, aí ele vai deixar. E aí, eu vou criar as minhas duas subnets, certo? Então, beleza, criei a minha subnet pública e a minha subnet privada. Uma vai ter os dispositivos expostos para a internet e o outro também não vai ter, certo?

**[04:55]** Ou melhor, um vai ter acesso à internet, vai expor os meus dispositivos à internet, e o outro não vai ter acesso direto à internet. Dessa forma aqui, mais ou menos. Deixa eu botar aqui. Qualquer coisa, eu mudo aqui de novo o desenho. Vou colocar uma nuvenzinha aqui, horrorosa, que vai ser, no caso, a minha internet. Esse carinha aqui vai ter acesso à internet, esse carinha aqui não vai ter. Vai ser assim, beleza? Dessa forma aqui. Então, vamos montar aqui essa estrutura, mas vamos fazer antes o seguinte, vamos testar, já que eu tenho a minha subnet pública e a privada, antes de a gente dar aqui o segmento nas nossas configurações de rede, vamos fazer o seguinte, eu já vou pegar aqui e vou colocar as minhas EC2 direto em cada subnet para a gente ver isso acontecendo na prática.

**[05:59]** Uma tem acesso à internet, outra não tem. Vamos fazer isso acontecer aqui e visualizar em tempo real. Então, agora que eu tenho a VPC e a subnet, vamos criar aqui as nossas máquinas EC2. Uma aqui na subnet pública e outra na subnet privada. Então, vamos lá.

---

← [VPC criação](../m03-aws/f314-m03-a13-vpc-criacao.md) · [Ec2 subnet](../m03-aws/f314-m03-a15-ec2-subnet.md) →
