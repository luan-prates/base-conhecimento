---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 8
titulo: "Service Account - Introdução"
duracao: "02:32"
status: transcrita
conteudo_id: 859
video_id: "2d070a20-3a63-4c9c-ba4b-c4d4720dfd19"
temas: []
---

# Service Account - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [User Account](../m17-seguranca/dp06-m17-a07-user-account.md) · [Service Account - Prática](../m17-seguranca/dp06-m17-a09-service-account-pratica.md) →

## Transcrição

**[00:00]** Show de bola! Então você entendeu o que é um User Account, mas agora, aqui nesse capítulo, eu quero focar com você no Service Account. O que é o Service Account? O Service Account é o usuário do seu processo. Toda vez que você cria um pod dentro do Cluster Kubernetes, você vai ter um Service Account vinculado a ele. Ah, Fabrício, mas até agora a gente não fez isso, não criou esse account, nada disso. Pois é, quando você não cria, o service account utilizado é o default. E por que é importante você ter um service account vinculado ao seu pod? Porque mesmo que você não saiba e não faça isso diretamente, o seu pod vai interagir com objetos do Cluster Kubernetes ele precisa acessar os serviços ele precisa acessar os config maps os secrets para fazer o gerenciamento de configuração para ele se configurar então ele é importantíssimo nessas etapas mas também existem outros cenários como por exemplo quando você desenvolve um software que vai interagir com o Kubernetes.

**[01:07]** Por exemplo, uma ferramenta de dashboard, um operator, que a gente vai falar depois o que é um operator, mas qualquer software que vai interagir com o Kubernetes, ele precisa ter um service account com permissão para acessar esses objetos. permissão para acessar esses objetos então é importantíssimo no cluster kubernetes é importante você ter o service account com o mínimo de permissão é necessária para rodar a aplicação você não vai sair dando permissão ali de qualquer forma porque novamente se alguém acessar o seu pod, invadir o seu container e ter acesso ao service account, ele consegue fazer qualquer operação dentro do cluster Kubernetes. Então, é importante você ter cuidado com isso. Um outro ponto muito importante também que você vai utilizar o service account é caso você esteja utilizando repositório privado.

**[01:58]** Você pode vincular uma autenticação de um repositório privado, um repositório de containers, um repositório docker, pra não precisar definir isso não pode. Você define no cfc account toda vez que você utilizar aquele cfc account já tem ali a autenticação. Então você consegue gerenciar esses acessos. E como é que você faz para refinar essas permissões aos objetos que você vai utilizar do Kubernetes? Tudo isso a gente vai fazer com o RBAC que a gente vai ver depois de aprender mais sobre o Service Accounting. Então, vamos lá.

---

← [User Account](../m17-seguranca/dp06-m17-a07-user-account.md) · [Service Account - Prática](../m17-seguranca/dp06-m17-a09-service-account-pratica.md) →
