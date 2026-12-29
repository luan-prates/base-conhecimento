---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01 - Terraform"
aula: 6
titulo: "Route table"
duracao: "07:44"
status: transcrita
conteudo_id: 413
video_id: "e618a88c-6189-499a-95f3-338cd7d39252"
temas: []
---

# Route table

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01 - Terraform](dp14-m08-laboratorio-handson-01-terraform.md)

← [Internet nat gateway](../m08-laboratorio-handson-01-terraform/dp14-m08-a05-internet-nat-gateway.md) · [SG web](../m08-laboratorio-handson-01-terraform/dp14-m08-a07-sg-web.md) →

## Transcrição

**[00:00]** Então vamos lá, agora vamos criar então as nossas route tables, tanto a pública e a privada para poder fazer aí o redirecionamento da rota. Eu vou voltar aqui para a minha documentação do Cloud Provider da AWS e eu vou procurar aqui route table, vou procurar aqui a tabela de rota. Então verifico aqui, deixa eu proc parará tá aqui ó aws route table mas olha aqui um ponto muito importante também assim como internet gateway eu tenho aqui ó route table e route table association route table e vai ser aí a minha tabela de rotas certo e eu vou ter ali a minha tabela de rotas certo e eu vou ter também a association que vai vincular a route table a minha subnet então aqui no caso eu vou criar a route table vou utilizar aqui o exemplo né do bloco de código aqui do resource e vou criar aqui primeiro a minha Route Table pública. Então, eu já vou vir aqui.

**[01:06]** Já vou mudar para avg underscore rt underscore pública. Certo? E vou colocar aqui, no caso, o nome da minha VPC. Que vai ser avg vpc ponto id. Para vincular o id da minha vpc qual qual vpc esse route table vai estar vinculado novamente quer saber mais detalhes aqui sobre cada campo é só verificar aqui a documentação então aqui ó eu tenho o vpc id eu tenho aqui o meu route que vai ser a atribuição da minha rota, como a gente fez lá no terminal web, na interface web, e eu vou fazer aqui a mesma coisa.

**[01:54]** Então já defini aqui a VPC e aqui eu vou definir o meu CIDR block né ou seja o endereço ali o bloco de IPs que vai ser ali bloco de rede que vai ser vinculado essa rota que eu vou criar aqui e no caso eu vou vincular o meu internet gateway, que já está aqui aws internet gateway eu já tenho até aqui o nome do meu internet gateway vou colocar aqui, e aí beleza todas as rotas aqui vão estar vinculadas ao internet gateway pô, mas e se eu quiser criar outras rotas, você vai criar outras rotas aqui no caso aqui da gente, como a gente está trabalhando com o IPv4 eu não preciso desse carinha aqui mas eu poderia adicionar caso estivesse usando o IPv6 vou colocar aqui o nome também certo? dessa forma aqui beleza? e está criada a minha route table eu posso colocar várias rotas aqui na route Table e eu posso vincular vários elementos.

**[03:09]** Se você olhar aqui embaixo, eu posso botar aqui não só o Internet Gateway, mas eu posso botar um NAT Gateway, eu posso botar um VPC Endpoint, eu posso colocar aí diversos elementos, certo? Posso colocar aqui um Transit Gate e por aí vai. Mas aqui no caso, eu vou colocar um Internet Gateway. E eu posso ter também mais rotas aqui vinculadas, ok? Bom, legal. Então aqui, criei a Route Table. Agora, eu vou adicionar também a Route Table Association. Vou associar a minha Route Table também à minha subnet. Por enquanto, eu só vinculei a VPC. Então, eu vou pegar aqui esse bloco de código da Route Table Association, um exemplo aqui de uso, e vou adicionar aqui.

**[04:02]** adicionar aqui. No caso, vou colocar aqui AVG underscore RT underscore pública. Vou botar aqui um A no final, só para diferenciar. E aqui eu vou botar o ID da minha subnet e o ID aqui da minha route table. No caso aqui, a route table vai ser essa aqui. Beleza? E em em seguida eu vou botar aqui na o ID da minha subnet que no caso vai ser a pública tô trabalhando aqui com minha subnet pública então tá aí tem aqui a minha route table para minha subnet pública aqui para facilitar o processo eu vou pegar esse mesmo bloco e vou colocar aqui embaixo vou copiar e colar só que agora eu vou mudar aqui para privada certo eu vou criar minha route table privada então aqui eu vou alterar, não vai ser aqui pública, vai ser aqui também, vai ser privada, aqui também vai ser privada e aqui também vai ser privada.

**[05:12]** A única coisa que eu vou alterar é que não vai ser aqui o gateway ID, não vai ser o internet gateway, vai ser aqui na verdade o NAT gateway ID. vai ser aqui na verdade o NAT Gateway ID e aí eu vou colocar o AWS underscore NAT Gateway já tem aqui o autocomplete né E aí eu coloco aqui o ID que vai vincular o endereço nessa rota aqui na rota externa aqui ao NAT Gateway lá a minha subnet privada. Então, agora, essa estrutura aqui de rede, a VPC, aqui a parte de Internet Gateway, de NAT Gateway, Route Table, tudo isso eu já vinculei, eu já criei.

**[05:59]** Se eu vir aqui agora e executar o terraform apply, ele vai verificar as alterações e vai aplicar para mim criando as route tables. Vai criar quatro elementos a mais, dou um yes e ele vai fazer aqui todo o processo. Já criou aqui para mim. Dom yes. E aí, ele vai fazer aqui todo o processo. Vai vir aí. Aí, ó. Já criou aqui para mim. Dom clear. E se eu verificar aqui, né? Em tabelas de rota. Aqui, ó. Eu tenho as minhas route tables. Se eu ver aqui, ó. Tem ela aqui associada. Certinha. Privada. Tem aqui a pública também.

**[06:47]** E aqui eu tenho as regras de rota, apontando para o Internet Gateway. E aqui apontando para o NAT Gateway. Olha lá, para o NAT Gateway. Certinho. Então, beleza. Funcionando aqui. Ou pelo menos a configuração até aqui aparentemente está correta. Vamos ver como é que vai ser aqui em seguida. Mas agora que eu criei essa infraestrutura inicial de rede, antes de colocar aqui as EC2, eu vou fazer o seguinte. Eu vou criar a minha camada de segurança. Eu vou adicionar aqui a minha Network acl e também os meus sete security groups eu vou colocar a network acl da minha rede pública da minha rede privada e também o security group da minha máquina que web e também a de banco de dados vamos fazer isso agora

---

← [Internet nat gateway](../m08-laboratorio-handson-01-terraform/dp14-m08-a05-internet-nat-gateway.md) · [SG web](../m08-laboratorio-handson-01-terraform/dp14-m08-a07-sg-web.md) →
