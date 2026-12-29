---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01 - Terraform"
aula: 9
titulo: "SG db"
duracao: "06:14"
status: transcrita
conteudo_id: 416
video_id: "afa88d96-a07e-40aa-82ee-0266bdfec8f7"
temas: []
---

# SG db

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01 - Terraform](dp14-m08-laboratorio-handson-01-terraform.md)

← [Net acl web](../m08-laboratorio-handson-01-terraform/dp14-m08-a08-net-acl-web.md) · [Net acl db](../m08-laboratorio-handson-01-terraform/dp14-m08-a10-net-acl-db.md) →

## Transcrição

**[00:00]** Então eu vou vir aqui, eu vou fazer o seguinte, tá? Eu vou copiar esses blocos aqui, né? E vou mudar só as regras. Eu vou primeiro vir aqui, ó, terraformfmt e vou pegar aqui esse bloco, né? Esses blocos aqui e vou copiar e colar. Deixa eu pegar aqui, ou melhor, vou fazer o seguinte, pra não dar ruim vamos fazer o seguinte eu vou pegar aqui é esse bloco inicial certo eu vou vir aqui embaixo e colar aí vou fechar aqui certo e aqui no caso eu vou botar o DB, vai ser o banco de dados, vou botar aqui também DB, certo?

**[00:47]** E aqui para o banco de dados, o banco de dados, certo? Dessa forma aqui, ok? Agora, está aqui na VPC, correto? E agora eu vou colocar as regras de Ingress, e aí eu vou copiar um bloquinho aqui também para colocar as de Egress. E aí eu vou colocar baseado aqui na tabela de regras que eu tenho aqui, certo? Bom, a primeira regra de Ingress vai ser acesso ao MongoDB para liberar aqui o acesso e aí eu vou colocar aqui a porta 27017 a 27017 TCP e agora eu posso fazer aqui de uma forma diferente eu posso pegar esse cara aqui e tirar eu vou comentar esse cara e eu vou fazer o seguinte eu vou buscar a minha régua de inglês eu vou permitir a entrada do mundo bebê quem implementa o security group baseado no security group da minha da minha instância da minha s2 lá no meu security Group da aplicação web então eu posso vir aqui e colocar aqui ó aws underscore Security Group aqui ó avgsgweb.id dessa forma aqui certo simples assim posso colocar dessa forma e só vai liberar as instâncias que implementam esse Security Group não preciso colocar aqui o IP né dessa forma fica muito mais específico

**[02:35]** fica muito mais granular ali para dar o acesso aqui de ingress beleza bom aí agora eu vou colocar as outras regras vou colocar aqui o SSH no caso vai ser a porta 22 22 aqui no caso eu vou tirar certo aqui eu vou tirar e aqui eu já posso fazer diferente eu posso colocar aqui também na o CIDER block na da minha VPC na que eu só vou permitir acesso SSH a quem tiver dentro da minha VPC então posso colocar aqui ó aws vpc avgvpc .sider block cadê aqui o sider block ip6, cadê aqui, pega aí cadê, cadê, cadê, cadê deixa eu pegar lá o campo mais fácil pegar o campo lá, né deixa eu pegar aqui cadê, ah, tá aqui em vpc tá aqui, ó, sider block posso colocar aqui Cadê? Ah, tá aqui em IPC. Tá aqui, ó, CIDER BLOCK.

**[03:48]** Eu posso colocar aqui direto. Dessa forma, ele já vai especificar aqui pra mim o CIDER BLOCK, certo? E aqui no caso, eu posso até remover, certo? Eu não vou utilizar aqui IPV6, tem problema posso colocar aqui direto certo aqui o CIDR block do acesso via SSH beleza bom aí agora eu vou colocar aqui também né aqui as regras de egress de saída porque aqui eu só vou permitir mongodb e entrada também mongodb e aqui o SSH lembrando Security Group é stateful então não preciso colocar as portas efêmeras vou começar aqui com egress agora onde eu vou colocar deixa eu até copiar aqui esse bloco é que por acaso está o HTTPS, mas eu vou trabalhar com o HTTP, porta 80, aqui 80, lembrando que isso aqui é a 53 acesso DNS aqui também aqui no caso vai ser a UDP dessa forma e é isso dessa forma que eu criei as minhas regras de ingress e diagress do security group aqui no caso vou colocar aqui a tag e aí no caso aqui eu vou colocar cadê o nome

**[05:34]** aqui do meu security group no caso aqui eu vou botar web, vou colocar, opa, vou colocar aqui web também, e é isso aí, ou melhor, web não, db, e é isso aí, tão simples quanto isso, certo? Bom, vamos lá, então agora eu vou vir aqui, terraform, fmt, executo, aqui para dar uma formatadinha, né? E agora, vou criar o network, a série da minha rede privada.

---

← [Net acl web](../m08-laboratorio-handson-01-terraform/dp14-m08-a08-net-acl-web.md) · [Net acl db](../m08-laboratorio-handson-01-terraform/dp14-m08-a10-net-acl-db.md) →
