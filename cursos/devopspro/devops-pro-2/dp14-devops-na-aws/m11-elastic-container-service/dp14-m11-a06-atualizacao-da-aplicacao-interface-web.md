---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Container Service"
aula: 6
titulo: "Atualização da Aplicação - Interface Web"
duracao: "05:43"
status: transcrita
conteudo_id: 1030
video_id: "64454c92-8bb6-4a67-98ec-c81753cfa05e"
temas: []
---

# Atualização da Aplicação - Interface Web

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Container Service](dp14-m11-elastic-container-service.md)

← [ECS Service - Terraform](../m11-elastic-container-service/dp14-m11-a05-ecs-service-terraform.md) · [Introdução](../m12-elastic-kubernetes-service/dp14-m12-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, a gente conseguiu aqui rodar a nossa aplicação utilizando o SES, mas faltou o que? A gente fazer a atualização, porque não é só colocar para rodar, e sim trocar a versão, colocar novas features, correções de bugs, e fazer esse cara funcionar sem downtime para o nosso cliente, para o usuário, para quem está utilizando a aplicação. Então, agora, eu vou voltar aqui para a tela e a gente vai ver que a aplicação está rodando. Está aqui funcionando, beleza? Eu alterei aqui para quatro réplicas. Se eu atualizar aqui, eu tenho quatro réplicas agora aqui rodando. E agora eu vou fazer o seguinte. Eu vou definir aqui no meu Terraform que eu vou atualizar essa aplicação.

**[00:46]** Como é que eu vou fazer isso? Aqui na declaração do meu service, eu vou mudar o quê? Eu vou mudar a minha revision. Eu vou mudar a revisão da minha task definition. Então, o primeiro que eu vou ter que fazer aqui é atualizar a minha task definition, botando mais uma revisão com a atualização da minha aplicação mudando aqui é a imagem do blue aqui pro green pra gente ver essa alteração acontecendo então eu vou vir aqui pra minha tela vou lá na teste definição Vou criar aqui uma nova revisão Vou vir aqui dentro da Task Definition Aula WebColor E eu vou vir aqui Vou selecionar esse cara E eu vou criar uma nova revisão Vou criar uma nova revisão Ele mostra aqui para mim qual é a revisão base A revisão que eu estou utilizando como base.

**[01:46]** E aqui ele mostra exatamente os mesmos parâmetros. E eu posso vir aqui e alterar qualquer um deles. No caso, eu só vou mudar aqui para green, certo? Dessa forma aqui. E aí eu vou vir aqui embaixo e vou criar. Ele vai criar aqui a nova revisão com a versão 2 certo? agora utilizando a imagem em green, e aí o que eu vou fazer eu vou vir aqui no meu terraform eu poderia criar aqui um terraform tfvars e tal, para poder criar aqui esse projeto, mas eu para fazer essa alteração no projeto mas eu não vou, eu vou vir aqui em variables mesmo, e vou mudar aqui de 1 para 2, e aí eu vou voltar aqui para o meu terminal, certo?

**[02:31]** e eu vou executar, terraform apply, executo ele vai verificar que teve a alteração deixa ele terminar aqui, está verificando lá as informações, a internet aqui também, eu acho que ela tá um pouquinho mais lenta, beleza ó, ele tá verificando tudo, viu que eu mudei aqui, né, e aí ele vai fazer uma alteração, eu dou um yes ele vai aplicar aqui, ó lá, já foi e se a gente olhar agora lá no meu cluster a gente vai começar a ver que ele vai fazer essa troca de versão aqui para mim. E a gente vai vendo aqui. Cadê? Olha lá. Ele está aqui atualizando. Está aqui zero impending.

**[03:17]** Mas daqui a pouco, olha lá. Ele já vai começar a fazer alteração. Se eu vir aqui em tasks, olha lá. Ele está provisionando aqui, a minha task definition 2, ele vai provisionar, e ele vai um por um, ele vai gradativamente fazendo essa atualização para mim. Está ativando, beleza. E aí quando estiver ativo, ele vai eliminar um, uma das tasks anteriores, e aí vai fazendo isso progressivamente. Vai criar mais um ele vai eliminar um, uma das tasks anteriores, e aí vai fazendo isso progressivamente, vai criar mais um, vai eliminar, vai criar mais um, vai eliminar até a gente ter aqui toda a alteração feita lá, já está executando, então se eu vir aqui e ir atualizando, em algum momento ele vai aparecer aqui um verde olha lá, apareceu um verde volta para o azul.

**[04:06]** Aparece o verde. E aí a tendência é que conforme ele vai colocando mais réplicas vai ficando ali mais verdes aparecendo até que chega um momento que só tem verde. Porque ele já atualizou todas as minhas réplicas. Então ele vai eliminando. Ou melhor, ele vai colocando e vai eliminando. Vai colocando e vai eliminando. Olha lá. Se eu olhar aqui agora, olha lá, beleza. Ele está com dois, né? E aí, ele vai, daqui a pouco, trocar tudo aqui para mim. Certo? E essa regra de alteração, essa política de elimina ou coloca e vai trocando, eu consigo configurar isso também na hora de criar o meu service.

**[04:56]** Eu consigo definir como é que vai ser a política de atualização. Então, beleza. Eu vou atualizando. Em algum momento, ele vai estar com tudo rodando. Deixa ele terminar aqui que aí a gente volta. Aqui, beleza, agora ele está aqui com os quatro rodando. Se eu vir aqui, agora ele só tem aqui o verde, beleza? Bom, então agora você já entendeu como declarar aqui o seu cluster SS, como criar o seu service, você já é capaz de colocar uma aplicação para rodar e atualizar. Agora, vamos fazer o seguinte. Para encerrar, eu vou mostrar para você como criar a Task Definition utilizando aqui o Terraform também.

---

← [ECS Service - Terraform](../m11-elastic-container-service/dp14-m11-a05-ecs-service-terraform.md) · [Introdução](../m12-elastic-kubernetes-service/dp14-m12-a01-introducao.md) →
