---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01 - Terraform"
aula: 4
titulo: "Sub-net"
duracao: "04:30"
status: transcrita
conteudo_id: 411
video_id: "f5c1476e-9dd8-4d4c-be15-56c55b019307"
temas: []
---

# Sub-net

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01 - Terraform](dp14-m08-laboratorio-handson-01-terraform.md)

← [VPC](../m08-laboratorio-handson-01-terraform/dp14-m08-a03-vpc.md) · [Internet nat gateway](../m08-laboratorio-handson-01-terraform/dp14-m08-a05-internet-nat-gateway.md) →

## Transcrição

**[00:00]** E para criar as subnets, o que eu vou fazer? Eu vou novamente lá na documentação do meu provider da AWS e vou procurar aqui subnet. Certo? Se eu procurar aqui nos recursos, ele vai mostrar para mim. Virtual Private Cloud, que é a parte de VPC, eu tenho aqui a ó, AWS subnet, é a parte onde eu crio ali realmente as minhas subnets. Inclusive, ele tem aqui um exemplo também, né, e aqui tem outros exemplos mais detalhados, e aqui, no caso, eu vou utilizar esse carinha aqui, né, onde eu especifico a VPC que eu vou utilizar, coloco o Cider Block e coloco aqui o nome.

**[00:49]** Então, vem aqui, vamos lá, vou colar aqui no mesmo subnet. E aí, aqui no main, eu vou colocar a AVG underscore subnet underscore pública. Aqui no caso, eu tenho a subnet privada e tenho também a pública. Então, eu vou ter que criar duas subnets. Então, eu vou criar uma subnet pública e uma subnet privada então vem aqui vou criar a minha subnet pública eu vou colocar também a minha subnet privada dessa forma e aqui o que eu vou alterar é o nome aqui Aqui não vai ser main. Vou botar AVG subnet pública.

**[01:49]** Aqui eu vou colocar AVG subnet privada. Dessa forma aqui. Aqui no caso o VPC ID vai ser diferente. Porque eu vou pegar aqui o AVG VPC. Eu só vou mudar aqui no main. Ao invés de main vai ser o AVG VPC ID vai ser diferente, porque eu vou pegar aqui o AVG VPC, eu só vou mudar aqui no main, ao invés de main vai ser o AVG VPC. E aqui o CIDER block também vai ser diferente. Aqui no caso vai ser o 0 e aqui no caso vou deixar o 10.1.024. Dessa forma aqui eu vou ter as minhas subnets igualzinho que eu fiz antes lá no modelo clickops clicando lá no terminal beleza ok agora eu venho aqui do um clear terraform apply poderia fazer o plane ali também validate todo o fluxo mas vou direto no apply vamos Vamos ver o que ele vai mostrar para mim. Olha lá, beleza. Tem aqui 2 para adicionar, 0 para alterar e 0 para destruir.

**[02:50]** É isso que eu quero fazer. É importante o seguinte. Como você está aprendendo, como você está fazendo ali o modelo evolutivo da infraestrutura, faz como eu estou fazendo aqui. Executa o código, código ver se foi funcionou tá no modelo que você quer se não tiver altera e aí você vai fazendo evolutivamente com o passar do tempo você for praticando fazendo tudo é já no seu dia a dia você vai pegar e vai codificar tudo na todo o seu projeto terraforma beleza e tal, e depois vai aplicar tudo de uma vez só. Mas aqui, a gente está evoluindo o projeto, vamos fazer passo a passo, aplicar, ver como é que está sendo criado e tal, não tem problema. Então aqui, eu estou na VPC, no caso ele já está aqui com a VPC, subnet, vamos ver se ele criou aqui a minha subnet criou AVG subnet pública e AVG subnet privada vinculada aí a minha VPC né que no caso vai ser a AVG VPC então beleza né com CiderBlock 10.0.0 barra 24 beleza é exatamente isso aqui que eu queria que ele fizesse criasse para mim as minhas subnet então agora que eu já criei as minhas subnet na a pública ea privada eu vou inserir também os meus elementos de internet aqui no caso eu vou já colocar o internet gateway e vou colocar também o meu NAT Gateway na para a gente poder já colocar todos os canais de comunicação externos com a internet.

**[04:29]** Então, vamos lá!

---

← [VPC](../m08-laboratorio-handson-01-terraform/dp14-m08-a03-vpc.md) · [Internet nat gateway](../m08-laboratorio-handson-01-terraform/dp14-m08-a05-internet-nat-gateway.md) →
