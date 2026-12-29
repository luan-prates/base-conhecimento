---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Relational Database Service"
aula: 5
titulo: "Passo a passo para criar o RDS"
duracao: "01:17"
status: transcrita
conteudo_id: 1024
video_id: "6702ce74-f3b1-4b63-8586-dc71c2ea3146"
temas: []
---

# Passo a passo para criar o RDS

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Relational Database Service](dp14-m13-relational-database-service.md)

← [Link Valores do RDS](../m13-relational-database-service/dp14-m13-a04-link-valores-do-rds.md) · [Banco de Dados Público](../m13-relational-database-service/dp14-m13-a06-banco-de-dados-publico.md) →

## Transcrição

**[00:00]** Antes da gente começar a criar aqui o nosso banco de dados utilizando o RDS, vamos ver todo o passo a passo aqui de criação para a gente ter um banco de dados no ar. Primeira coisa, você precisa definir a estrutura de rede. Qualquer componente, qualquer serviço que roda na AWS precisa ter essa estrutura de rede. Bom, pelo menos a maioria. E o RDS é um dos casos que você precisa definir então primeira coisa estruturar a VPC colocando as subnet route table e tudo mais segundo ponto você precisa criar aqui o database subnet grupo ou seja o grupo de subnet onde aquele banco de dados vai rodar isso é muito importante a gente vai fazer isso aqui depois e é por último criar o banco de dados vinculando a esse data esse database subnet grupo então são basicamente aqui três passos criar a VPC depois criar o database subnet grupo para definir os grupos é o melhor definir o grupo que vai ter ali as subnets e depois criar o RDS vinculando esse database subnet group, certo? Então a gente vai fazer tudo isso utilizando o Terraform Bora lá!

---

← [Link Valores do RDS](../m13-relational-database-service/dp14-m13-a04-link-valores-do-rds.md) · [Banco de Dados Público](../m13-relational-database-service/dp14-m13-a06-banco-de-dados-publico.md) →
