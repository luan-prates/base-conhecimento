---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Relational Database Service"
aula: 3
titulo: "Valores do RDS"
duracao: "03:04"
status: transcrita
conteudo_id: 1021
video_id: "a85772b1-4068-4649-a96c-d16310867791"
temas: []
---

# Valores do RDS

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Relational Database Service](dp14-m13-relational-database-service.md)

← [O que é o RDS ?](../m13-relational-database-service/dp14-m13-a02-o-que-e-o-rds.md) · [Link Valores do RDS](../m13-relational-database-service/dp14-m13-a04-link-valores-do-rds.md) →

## Transcrição

**[00:00]** Agora vamos falar sobre os valores do RDS. Uma vantagem aqui do RDS é que ele está naquela camada gratuita da AWS. Naqueles 12 primeiros meses que você tem ali alguns serviços disponíveis de forma gratuita, o RDS está entre um deles. Então, eu vou compartilhar aqui a minha tela e o link que eu estou mostrando aqui vai estar aí embaixo, porque pode mudar dependendo do momento que você está vendo o vídeo, mas se você quiser começar a utilizar o RDS no período de 12 meses gratuitos, você tem aqui 750 horas por mês de uso de instâncias do banco de dados Mono AZ, ou seja, aquela instância que vai rodar só em uma zona de disponibilidade.

**[00:49]** Se você quiser rodar aqueles outros modelos, quando você tem instância multi AZ ou multi cluster AZ, você vai pagar por fora. Mas você tem aqui 750 horas para você utilizar banco de dados utilizando o perfil computacional T2 Micro, T3 Micro e T4G Micro, certo? E você tem também aqui 20 GB de armazenamento do banco de dados em SSD e tem também 20 GB de armazenamento para backup e snapshot do banco de dados. Então, já dá para você dar aí os seus primeiros passos. E se você quiser ver o custo aproximado de um serviço que você vai usar na sua arquitetura para rodar a sua aplicação, na calculadora aqui da AWS, você tem também essa possibilidade, colocando aqui, é claro, a região que você vai utilizar, porque o valor pode mudar.

**[01:45]** Aqui, no caso, eu vou botar Norte da Virgínia e vou botar aqui RDS. E aí eu tenho aqui os serviços que eu tenho disponível. Aqui eu tenho o Oracle, tem SQL Server, DB2. É claro que Oracle, SQL Server, eles vão ser mais caros. Por quê? Porque tem a questão da licença. Mas, SQL, MariaDB e Postgres vão ser mais baratos porque você vai ter ali o projeto Open Source gratuito, então não tem que pagar licença. Então, você vai escolher aqui o banco de dados que você vai utilizar, vai colocar aqui a quantidade de nós, o perfil computacional e vai ver aqui quanto que ele vai sair no final. É importante você ver aqui que é uma estimativa, então isso pode variar para cima ou para baixo um pouquinho, mas aqui, vou botar aqui um nó, o M1 LARGE, a utilização aqui do banco de dados.

**[02:46]** Aqui eu já tenho uma estimativa, então é só você montar aqui o perfil que você quer do banco e você vai ter aqui um valor aproximado. Agora vamos começar a montar aqui o nosso RDS utilizando o Terraform.

---

← [O que é o RDS ?](../m13-relational-database-service/dp14-m13-a02-o-que-e-o-rds.md) · [Link Valores do RDS](../m13-relational-database-service/dp14-m13-a04-link-valores-do-rds.md) →
