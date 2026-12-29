---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 2
titulo: "Security Context - Introdução"
duracao: "02:23"
status: transcrita
conteudo_id: 853
video_id: "958c36f8-aec0-4572-83b7-d127ba61e21c"
temas: []
---

# Security Context - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Introdução](../m17-seguranca/dp06-m17-a01-introducao.md) · [Security Context - Definição de usuário e grupo](../m17-seguranca/dp06-m17-a03-security-context-definicao-de-usuario-e-grupo.md) →

## Transcrição

**[00:00]** Bom, a primeira coisa que eu quero falar com você aqui é sobre o Security Context. O que acontece? No Docker, a gente sabe que eu consigo definir alguns níveis de permissões. Eu consigo definir as Linux Capability, ou seja, os níveis de segurança do que o meu processo pode executar a nível de Linux, de sistema operacional dentro do containers. Ele pode escalar a permissão. Eu posso definir também o usuário que vai ser utilizado ali dentro do meu container para executar a aplicação. Tudo isso a gente já viu no Docker, que são boas práticas de segurança, inclusive eu fazer esse refinamento. Mas muitas vezes, esse refinamento, essa limitação na criação da imagem e na execução dos containers, ela não é feita.

**[00:51]** E eu consigo fazer isso aqui no Kubernetes utilizando o Security Context. Então, quando eu falo do Security Context, ele nada mais é do que a definição dos níveis de execução, de segurança dos meus containers dentro de um pod. Então, com o Security Context, eu consigo definir as Linux KBits, adicionar ou remover KBits, eu consigo definir o usuário e o grupo de usuário que vai ser executado o meu container, executado o meu container, permissionamento de sistema de arquivo, execução em modo privilegiado, caso eu queira, inclusive, trabalhar com o Docker em Docker, tudo isso eu vou definir no security context. Então, ah, criei ali uma imagem que eu não adicionei um usuário, não defini um usuário e estou executando como root.

**[01:42]** Eu posso alterar isso aqui no security context. Cara, eu preciso executar um container em modo privilegiado dentro do cluster Kubernetes, porque eu vou utilizar o docker em docker ou qualquer outra coisa. Eu consigo fazer isso aqui também. Então, tudo relacionado à execução do container, os níveis de permissionamento, o usuário, o grupo de usuário, permissionamento de sistema de arquivo, eu vou fazer aqui no Security Context, certo? Então vamos fazer aqui na prática o uso dele para você ver como ele funciona e como é que você vai fazer para combinar isso com as seguranças que devem ser feitas também no container Docker.

---

← [Introdução](../m17-seguranca/dp06-m17-a01-introducao.md) · [Security Context - Definição de usuário e grupo](../m17-seguranca/dp06-m17-a03-security-context-definicao-de-usuario-e-grupo.md) →
