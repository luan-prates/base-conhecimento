---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 17
titulo: "Route table"
duracao: "08:09"
status: transcrita
conteudo_id: 11788
video_id: "7b6d73db-ac9d-41b5-b3c4-7fb208b421bc"
temas: []
---

# Route table

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Internet gateway](../m03-aws/f314-m03-a16-internet-gateway.md) · [Bastion host](../m03-aws/f314-m03-a18-bastion-host.md) →

## Transcrição

**[00:00]** O route table, ele vai justamente ser uma tabela de rotas onde eu posso vincular a diversas subnets, não necessariamente uma subnet só, e lá eu vou ter todas as tabelas, eu vou ter todas as rotas de acesso que a minha subnet vai conhecer. Por padrão ele já vem com a rota da VPC inteira, você consegue acessar qualquer endereço que esteja na VPC, mas se você quiser otimizar isso, criar uma conexão com a internet ou com uma outra VPC, você precisa adicionar essa rota na route table. Então vamos criar a route table para a subnet pública e para a subnet privada, porque a minha subnet privada ela não vai ter as mesmas regras de rota que a minha subnet pública, porque a minha subnet pública vai ter acesso à internet, a privada não vai ter, então a gente vai criar as duas route tables, uma para a minha subnet pública e outra para a privada, vamos lá.

**[00:59]** Eu vou vir aqui em VPC, no meu serviço de VPC, e aqui eu tenho a route tables, venho aqui em route tables e vou criar a minha route table pública, então vem aqui FC, minha route table, opa, minha RT, route table, e eu vou botar aqui pública, dessa forma aqui, eu vinculo a minha route table a minha VPC, po Fabrício, mas isso não é a subnet e tal? Calma, primeiro eu vinculo a VPC, eu já copiei aqui para criar também a privada, certo? Então eu vinculei aqui a VPC, poderia colocar tag aqui tranquilamente, se eu quisesse, colocar aqui para ter uma governança melhor sobre os meus elementos de infra, vou criar aqui a route table, ok, já criei a route table, vou criar a minha route table privada, vou já criar logo as duas, e aí eu coloco aqui, privada, vou vincular a minha VPC, aqui, então agora eu já tenho as duas route tables criadas, duas tabelas de rotas, vamos começar aqui na pública, na pública eu vou colocar aqui as associações que a minha route table precisa ter, se você ver aqui, eu tenho os detalhes, tenho aqui todos os detalhes da minha route table, tenho as rotas, que a gente vai mexer daqui um pouquinho, eu tenho aqui as subnets, associações, as associações de subnets, eu tenho aqui a edge também, tenho o route propagation e tenho as tags, aqui a gente vai trabalhar com a route, com as

**[02:44]** routes e com a subnet association, que é justamente as associações, ou seja, a quem essa route table vai estar associada, qual subnet essa route table vai estar associada, então aqui no caso eu vou editar aqui e vou adicionar a minha subnet pública, certo? salvo aqui a associação e agora eu volto aqui na pública e coloco aqui ó, as regras de rota, por quê? ou a regra de rota, por quê? aqui, como eu disse antes, a minha route table, ela conhece qualquer endereço que faz parte da minha vpc, consegue acessar qualquer endereço que faz parte da minha vpc, mas a internet ela está fora da minha vpc, então preciso colocar essa rota, eu edito aqui as rotas, certo? e aí eu vou, não vou editar a rota não, pera aí, eu vou editar aqui a minha rota, em caminho aqui, beleza, e aí editei aqui a minha rota, botei para editar, e aqui eu já tenho a rota padrão, que é a local, agora eu posso adicionar aqui uma nova rota e aqui o destino eu vou colocar 0.0.0.0 barra zero, que é qualquer endereço fora da minha vpc, certo? para onde esse cara vai? qual vai ser o target? para onde eu vou direcionar essa rota? eu vou direcionar para a internet, consequentemente eu vou direcionar para o meu internet gateway, vem aqui internet gateway, ele vai mostrar aqui quais são

**[04:27]** os internet gateways, eu vou colocar aqui o meu internet gateway, e aqui eu salvo as alterações, aí a partir desse momento a minha EC2 tem acesso à internet, porque eu dei ali a regra de rota para esse cara, então vem aqui, coloca aqui, vou dar um clear, vamos tentar agora, vamos ver, já mudou o cenário, eu consigo acessar a minha máquina virtual, a minha EC2, vamos mudar aqui, chmod 4.0.0, opa, vai ser ufc, pé, vamos acessar agora, vamos ver, agora eu consigo acessar a minha máquina, ok? se eu tirar a rota, a tabela de rota, ele não vai funcionar, e putz, beleza Fabrício, eu criei lá a minha route table pública e botei lá na subnet pública, se eu vincular essa route table também a minha subnet privada, o que que acontece? ela vai virar pública, a sua route, a sua subnet, ela vai virar pública, tão simples quanto isso, se eu pegar aqui ó, editar e colocar a privada também, ou pegar a route table que está vinculada à privada e colocar essa regra de rota para o internet gateway, vai ter acesso também à internet, se eu pegar aqui, cadê lá a máquina, vou pegar aqui a instância, se eu pegar aqui a instância, certo?

**[06:10]** a mesma OCP aqui de acesso, colocar aqui, ele tem acesso à internet, então ele está exposto à internet também, mas não é isso que eu vou fazer, porque eu vou vir aqui, na minha route table, e vou tirar essa associação, vou ver aqui né, vou editar, tirar a associação da privada, se eu executar aqui, olha lá, ele vai estar aqui tentando conectar, por quê? porque eu tirei essa associação, eu vou associar a subnet privada, a route table privada, vou editar aqui, associação, vou botar aqui a minha subnet privada, salvo, e aí, beleza, essa subnet, ela não vai ter acesso à internet, eu não vou conseguir acessar aqui diretamente a minha máquina EC2 privada, eu vou ter aqui, deixa eu pegar aqui, vou botar aqui o desenho da EC2, deixa eu ver se eu acho aqui, eu tenho uma EC2 aqui, e eu tenho, cadê? eu tenho uma outra EC2 aqui, que vai estar na subnet privada, essa aqui eu tenho acesso, deixa eu botar aqui, bonequinho, usuário aqui, essa aqui dá pra acessar, porque ela está com acesso à internet, mas essa aqui não dá, eu não vou ter acesso direto, certo?

**[07:53]** então, isso é que faz uma subnet ser pública ou privada, ela ter uma regra de rota definida na route table, apontando para o internet gateway, que aí sim eu tenho acesso a ela pela internet

---

← [Internet gateway](../m03-aws/f314-m03-a16-internet-gateway.md) · [Bastion host](../m03-aws/f314-m03-a18-bastion-host.md) →
