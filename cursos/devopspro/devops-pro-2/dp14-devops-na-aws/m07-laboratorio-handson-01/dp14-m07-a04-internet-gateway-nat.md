---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01"
aula: 4
titulo: "Internet gateway nat"
duracao: "04:35"
status: transcrita
conteudo_id: 390
video_id: "70e56730-5874-40ff-b625-54adf6c1d584"
temas: []
---

# Internet gateway nat

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01](dp14-m07-laboratorio-handson-01.md)

← [VPC](../m07-laboratorio-handson-01/dp14-m07-a03-vpc.md) · [Route table](../m07-laboratorio-handson-01/dp14-m07-a05-route-table.md) →

## Transcrição

**[00:00]** Para criar aqui o Internet Gateway e o NAT Gateway, eu continuo aqui no gerenciador da VPC e eu vou fazer o seguinte, eu vou ver aqui, cadê, cadê? Aqui embaixo, em Virtual Private Cloud, eu tenho Internet Gateway. Então, já vem aqui e vou criar a minha Internet Gateway. Eu tenho aqui já duas Internet Gators, um da minha rede padrão, da minha Vpc padrão e desse projeto que eu já tenho no caso eu vou criar aqui uma nova internet gateway e aí eu vou botar aqui, avg-internetgateway, você pode colocar o que você quiser vou pode colocar que a tag não vou colocar mais não você no caso aí pode colocar para fazer a governança da sua infraestrutura vou criar aqui o internet Gateway e beleza criei aqui o internet Gateway mas lembrando vou voltar aqui na listagem simplesmente colocar aqui é o AVG, Internet Gateway Criar aqui a minha Internet Gateway Não faz a minha VPC ter acesso à Internet Gateway Eu tenho que atachar ela aqui Eu tenho que vincular essa minha Internet Gateway à VPC No caso aqui, foi criada Não fiz ainda nenhum atache, não vinculei Vou fazer isso agora Seleciono actions attach to vpc no caso aqui, seleciono a vpc e faço aqui o vínculo e aí beleza, agora ela está vinculada beleza, então eu já criei o internet gateway, eu já criei

**[01:41]** o canal de comunicação entre a minha vpPC e a internet, mas o internet gator é utilizado na rede pública, eu vou criar lá as rotas com o route table, vou fazer isso daqui a pouquinho e a minha internet vai ser pública, eu vou conseguir ter acesso de entrada e de saída da internet nessa minha subnet. Mas a internet privada, ela precisa também ter acesso à internet. Eu preciso fazer ali que a minha máquina EC2 aqui, ela tem acesso à internet para poder fazer atualização, instalar o Docker, poder baixar a imagem do MongoDB, esse tipo de coisa. Mas eu não posso deixar o acesso aberto na parte de entrada.

**[02:32]** Não é qualquer um ali que pode acessar a minha máquina. Eu só posso ter acesso à internet em forma de saída, onde a minha máquina C2 vai se comunicar à internet e, é claro, receber as respostas. Mas o Internet Gateway não vai atender essa necessidade. Eu preciso ter o NAT Gateway vinculado aqui na minha rede pública para poder fazer esse acesso. Então, agora eu vou criar também o meu NAT Gateway. Vou vir aqui, NAT Gateway gateway e vou criar um NAT gateway aqui e vincular a minha subnet pública vou criar aqui o meu NAT gateway, vou botar avg traço NAT gateway certo? vou colocar aqui a minha subnet, que no caso vai ser a avG subnet pública.

**[03:28]** A conectividade vai ser pública. Eu vou alocar um IP público aqui para esse NAT Gateway. E aqui poderia colocar a tag, mas aqui eu não vou criar. Você coloca aí as tags do seu projeto. E aqui criei o NAT Gateway. pegar a tag na mas aqui eu não vou criar você coloca aí as tags do seu projeto e aqui tem um natgator certo pô show de bola então toda a parte de conectividade com a internet tá feita que nem o internet gateway que eu natgator e tudo funcionando aqui cert Agora, eu preciso criar as regras de rota. Fazer com que a EC2 saiba chegar aqui no NAT Gateway para se comunicar à internet. Fazer com que a minha EC2 aqui, que está na minha subnet pública, se conecte ali com o Internet Gateway para acessar a internet, para expor a aplicação para a internet.

**[04:22]** E para isso, eu preciso criar o Route Table. Vou ter que criar aqui uma Route Table para a minha e para isso eu preciso criar um route table. Vou ter que criar aqui uma route table para a minha subnet pública e uma route table para a minha subnet privada. Então vamos fazer isso agora.

---

← [VPC](../m07-laboratorio-handson-01/dp14-m07-a03-vpc.md) · [Route table](../m07-laboratorio-handson-01/dp14-m07-a05-route-table.md) →
