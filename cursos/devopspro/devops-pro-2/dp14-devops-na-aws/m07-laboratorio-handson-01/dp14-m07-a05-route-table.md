---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01"
aula: 5
titulo: "Route table"
duracao: "04:43"
status: transcrita
conteudo_id: 391
video_id: "96bee3e9-4e3e-4caf-877c-9db8891396a8"
temas: []
---

# Route table

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01](dp14-m07-laboratorio-handson-01.md)

← [Internet gateway nat](../m07-laboratorio-handson-01/dp14-m07-a04-internet-gateway-nat.md) · [Segurança](../m07-laboratorio-handson-01/dp14-m07-a06-seguranca.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos lá criar as route tables. Então eu volto aqui no painel de gerenciamento da minha VPC e aqui eu tenho lá route tables. Vamos criar aqui as route tables. Lembrando que eu vou criar duas route tables. Eu vou criar a route table que vai estar com as regras de subnet pública e de privada. Uma segunda para privada. Então vou criar primeiro aqui a privada, uma segunda para privada. Então, vou criar primeiro aqui a privada, né? Então, vou utilizar aqui, é, rvg-routetable-privada, priv, e aqui eu seleciono a vpc, certo? Vpc, cadê aqui, ó AVG VPC, crio aqui a Route Table, certo? E aqui, junto com a criação, assim que ele termina, eu vou fazer a associação da subnet, vou editar aqui a subnet vincular a minha subnet privada nessa route table para ter as regras de rota da minha subnet privada salvo aqui associação no caso aqui eu já associei e eu preciso adicionar a regra de rota lembrando aqui ele já tá com a rota para se resolver internamente dentro da VPC mas eu tenho que fazer com que ele busque o acesso à internet caso ele não consiga resolver a rota internamente que vai ser quando eu for fazer instalação de pacote instalar o dock, atualizar o apt update, então eu preciso adicionar essa rota, vou colocar aqui,

**[01:50]** adiciono a rota 0.0.0 barra 0, que é a rota caso ele não se resolva aqui com nenhuma cheia de rota, ele vai buscar sempre essa, e aqui no caso eu vou apontar para o NAT Gateway, porque eu estou trabalhando com a privada. Seleciono aqui o NAT Gateway que eu vou utilizar, salvo as alterações e aqui está criada a minha regra de rota. Agora eu vou fazer o seguinte, eu vou adicionar uma nova Route Table, certo? E essa Route Table vai ser aqui a minha Route Table pública. Route Table, no caso aqui, vai ser a pública.

**[02:37]** Seleciono aqui a VPC, a VGVPC. Vou criar aqui a Route Table e eu vou vou criar aqui a route table e eu vou associar aqui a subnet vou adicionar aqui a minha subnet ou melhor associar aqui a minha subnet, no caso aqui a pública salvo a associação beleza, e vou adicionar a rota aqui também para buscar lá a internet 0.0.0.0 barra zero e aqui ao invés do NAT Gateway eu vou por internet Gateway aqui seleciono salvo as alterações beleza foi lá funcionou certo adicionei aqui na associação adicionei a rota para o meu internet gateway beleza agora a minha vpc ou melhor a minha subnet privada tem aí acesso ao NAT Gateway, caso precise acessar a internet. E aqui a minha subnet pública também tem acesso ao internet Gateway por conta das route tables.

**[03:53]** Agora, poderia colocar aqui as duas EC2 e fazer todo o processo? Poderia, mas não seria aquele profissional diferenciado, aquele profissional que eu quero que você seja. Por quê? Porque eu estou deixando de lado elementos de segurança. Eu não quero fazer isso. Eu quero trabalhar de forma profissional, criando soluções eficientes no ambiente da AWS. Então, vamos agora fazer o uso dos elementos de segurança. Vamos criar o Security Group e o Network, a série dos meus dois cenários, a minha subnet pública e da minha instância pública e da minha subnet privada e também da minha instância privada, certo? Então, vamos lá.

---

← [Internet gateway nat](../m07-laboratorio-handson-01/dp14-m07-a04-internet-gateway-nat.md) · [Segurança](../m07-laboratorio-handson-01/dp14-m07-a06-seguranca.md) →
