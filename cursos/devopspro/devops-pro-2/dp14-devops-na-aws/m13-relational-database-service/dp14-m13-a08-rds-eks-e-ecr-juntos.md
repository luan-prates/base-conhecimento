---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Relational Database Service"
aula: 8
titulo: "RDS, EKS e ECR Juntos"
duracao: "07:04"
status: transcrita
conteudo_id: 1026
video_id: "5979fb95-8594-46c9-894b-fd99467cebf2"
temas: []
---

# RDS, EKS e ECR Juntos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Relational Database Service](dp14-m13-relational-database-service.md)

← [Banco de Dados Privado](../m13-relational-database-service/dp14-m13-a07-banco-de-dados-privado.md) · [Pesquisa de Satisfação](../m14-pesquisa-de-satisfacao/dp14-m14-a01-pesquisa-de-satisfacao.md) →

## Transcrição

**[00:00]** Agora vamos ver como trabalhar aqui com essa solução, com esse projeto Terraform, colocando o RDS, o EKS e o SCR também todos juntos aqui para conseguir fazer o deploy de uma aplicação. Você vai ver que como você agora conhece os componentes e sabe como criar isso com o Terraform, vai ficar muito mais simples, principalmente com esse módulo aqui de VPC. Vou te mostrar aqui porque, se a gente for aqui na documentação desse módulo e a gente procurar aqui em inputs, eu posso ver aqui colocando aqui database eu tenho vários recursos aqui também para criar minha rede do database então por exemplo, eu tenho aqui o database subnet group, ou seja, ele já cria para mim aqui um database subnet group.

**[00:50]** E eu tenho aqui também o database subnet, onde ele cria para mim as subnets para o próprio banco de dados. Então, eu posso alterar aqui, adicionar aqui, na verdade, o database subnet cadê aqui ó subnet a lá e aí eu consigo adicionar aqui o database E aí para isso eu vou ver aqui aqui e vou criar o Insider Blocks. Aqui no caso eu vou botar 111, 112 e 113. É claro que no seu caso tem que estar seguindo a regra de rede, de subrede que você está utilizando.

**[01:39]** E eu já vou colocar aqui também para ele criar para mim o Database. Aqui, Create Database Subnet Group. vou colocar aqui também para ele criar para mim o database, aqui, create database subnet group eu vou botar aqui como verdadeiro, certo? para ele criar para mim, database subnet, quero que ele crie para mim, create database subnet group, quero, quero que ele crie aqui para mim, e aí ele já vai criar as subnets para o banco de dados e também vai criar aqui o grupo de subnets do database aqui, o database subnet group e aí aqui no caso no R10 eu posso até tirar esse cara e aí eu venho aqui no db subnet group name eu venho aqui em module vpc database subnet group name eu venho aqui em módulo módulo vpc database subnet group name e aí ele vai fazer a criação aqui pra mim beleza é a chover aqui, EKS.tf, e aí aqui no caso eu vou utilizar o mesmo código name, certo? Que eu preciso definir.

**[03:06]** Deixa eu pegar aqui, ó. Variables.tf. Vou criar aqui o EKS name. Cadê, cadê, cadê? Tá aqui. Criar aqui o EKS name. Variable. EKS name. Vou botar aqui o default o default botar aqui é a já tá aqui ó aula e caes e é importante desse nome por conta das tags que eu preciso adicionar aqui na vPC que eu vou pegar aqui também certo que a gente já fez lá atrás na na aula de EKS eu vou botar aqui também deixa eu pegar ele aqui adicionar aqui as tags tanto no no private quanto no public subnet e eu vou ter também as subnets do database, certo?

**[04:08]** E aqui também eu vou criar o sr.tf certo? E aí eu vou pegar aqui o mesmo código que a gente utilizou certo? Aqui e aí eu tenho todas as soluções conectadas Então se você quiser criar uma solução Onde você tenha o EKS, o SR e o RDS juntos Você vai ter que trabalhar na mesma VPC Certo? E aqui o módulo facilita Ajuda você a criar essa solução Aqui com o SS também seria da mesma forma. Vamos lá. Vamos vir aqui agora. Terraform fmt. Beleza. Aqui vai formatar. Vamos executar aqui o terraform validate para validar e ver se está tudo certo.

**[05:02]** Ah, tem que baixar aqui os módulos, né? Terraform init. Aqui, ele já baixou tudo. Vem aqui, Terraform validate. Vamos ver se está tudo certo. Vamos lá. Beleza. Vamos botar aqui o Terraform fmt. E aí vamos executar o Terraform apply. e aí vai mostrar o plano de execução e a gente vai ver depois se vai dar um yes ou não para criar aqui os recursos. Vamos lá, beleza, dou aqui agora um yes e aí agora ele vai criar aqui para mim o cluster kubernetes o SR e o RDS esse cara aqui ele vai demorar porque o EKS demora o SR nem tanto mas e o RDS e demora também então vamos esperar ele terminar aqui eu vou cortar e aí a gente vê como ficou pronto aqui Terminou de fazer a criação aqui.

**[06:05]** Demorou uns 15 minutos por aí. Mas vamos ver agora aqui no painel da AWS tudo isso criado. Se a gente for aqui no... Vamos passo a passo. Se a gente for aqui no Elastic Container Registry. Está lá o nosso repositório de imagens criado. Se a gente for aqui no Kubernetes Service, no Elastic Kubernetes Service, também está aqui criado. E aqui o RTS eu tenho o database. Eu tenho a instância do banco de dados. Então, eu consegui criar aqui todos os recursos e você já é capaz de fazer o deploy de uma aplicação nesse ambiente, inclusive tá aí o desafio, pega a aplicação Kubinios enfim, o análise de review de vídeo enfim, pega essa aplicação e coloca pra rodar aí no ambiente e me dá depois o feedback lá na comunidade, fechou?

---

← [Banco de Dados Privado](../m13-relational-database-service/dp14-m13-a07-banco-de-dados-privado.md) · [Pesquisa de Satisfação](../m14-pesquisa-de-satisfacao/dp14-m14-a01-pesquisa-de-satisfacao.md) →
