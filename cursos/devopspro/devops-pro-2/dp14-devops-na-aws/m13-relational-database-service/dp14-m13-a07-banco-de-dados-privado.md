---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Relational Database Service"
aula: 7
titulo: "Banco de Dados Privado"
duracao: "02:12"
status: transcrita
conteudo_id: 1025
video_id: "02516a7f-d787-450e-a739-120ac7ee3a30"
temas: []
---

# Banco de Dados Privado

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Relational Database Service](dp14-m13-relational-database-service.md)

← [Banco de Dados Público](../m13-relational-database-service/dp14-m13-a06-banco-de-dados-publico.md) · [RDS, EKS e ECR Juntos](../m13-relational-database-service/dp14-m13-a08-rds-eks-e-ecr-juntos.md) →

## Transcrição

**[00:00]** Agora, vamos montar aqui o nosso banco de dados de forma privada. Você vai ver que o ajuste é muito pequeno, você já deve saber mais ou menos onde a gente vai trabalhar. Deixa eu só compartilhar aqui a minha tela. Como o objetivo é fazer com que ele seja privado agora, o que eu vou fazer? O acesso público eu vou tirar aqui e vou botar como false, certo? E aqui, no no db subnet group, eu vou mudar aqui as subnets de públicas para private subnets, certo? Dessa forma aqui. Fabrício, é só isso? É só isso. Se eu vir aqui agora, executar o terraform apply, botando aqui o auto-aprove, porque a gente já sabe que vai ser feito.

**[00:50]** Eu vou criar novamente o banco de dados, só que agora com acesso privado. E a gente vai testar. Eu vou pegar ali o endpoint e você vai ver que eu não vou conseguir acessar aqui da minha máquina. Deixa ele só já começar aqui a executar deixei terminar de criar que eu vou fazer o corte aqui agora aqui ó ele terminou de criar e agora vamos ver lá no portal da AWS aqui tava o que a gente criou antes certo aqui ó beleza certo se atualizar aqui ó eu tenho aqui criado o meu banco de dados mas esse end Point aqui eu não vou conseguir acessar deixou até editar aqui cadê cadê cadê editar aqui a conexão vou trocar aqui e aí esse cara a lá eu não vou conseguir acessar porque ele está privado, certo?

**[01:47]** Então é dessa forma que eu crio o banco de dados. Olha lá, time out, não consegui acessar. Agora você deve estar pensando, pô Fabrício, como é que eu faço agora para conectar o RDS com o EKS para poder montar ali a minha solução? Isso eu vou te mostrar no próximo vídeo. Eu vou deletar aqui esse banco de dados e vou mostrar no próximo vídeo para você.

---

← [Banco de Dados Público](../m13-relational-database-service/dp14-m13-a06-banco-de-dados-publico.md) · [RDS, EKS e ECR Juntos](../m13-relational-database-service/dp14-m13-a08-rds-eks-e-ecr-juntos.md) →
