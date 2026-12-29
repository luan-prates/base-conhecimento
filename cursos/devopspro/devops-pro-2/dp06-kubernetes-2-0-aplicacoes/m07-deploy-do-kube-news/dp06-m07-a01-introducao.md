---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Deploy do Kube-News"
aula: 1
titulo: "Introdução"
duracao: "03:09"
status: transcrita
conteudo_id: 687
video_id: "6766e671-b138-4792-b042-261481aa2d28"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Deploy do Kube-News](dp06-m07-deploy-do-kube-news.md)

← [Boas práticas](../m06-gerenciamento-de-configuracao/dp06-m06-a12-boas-praticas.md) · [Criar a imagem da aplicação](../m07-deploy-do-kube-news/dp06-m07-a02-criar-a-imagem-da-aplicacao.md) →

## Conteúdo

Link para o Kube-News:
 https://github.com/KubeDev/kube-news

## Transcrição

**[00:00]** Fala aí, beleza? Bom, agora a gente vai colocar aqui mais em prática o conhecimento que você aprendeu até agora sobre Kubernetes. A gente vai subir mais uma aplicação para um ambiente Kubernetes, mas não vai ser uma aplicação com uma conversão de temperatura, que é uma aplicação que só tinha ali um componente para ser executado agora a gente vai fazer o seguinte nós vamos criar dois elementos eu vou criar aqui o cluster kubernetes vou ter aqui o cluster kubernetes e nós vamos rodar um banco de dados vamos rodar aqui o database e vamos rodar também a aplicação aplicação web certo e aplicação vai ter que se comunicar é claro não é dessa forma aqui que eu tô mostrando na tem os elementos aqui que a gente vai criar tem um serviço tem ali é o pode que vai rodar aqui cada uma das aplicações e a gente depois vai expor esse cara então eu vou criar aqui um pode para o banco de dados que vai ser um postgreSQL e vou criar um um pod para o banco de dados, que vai ser um PostgreSQL, e vou criar um pod aqui para a aplicação web, e é claro, deixa eu colocar aqui direitinho, vamos fazer bonitinho, a gente vai ter aqui o service que vai expor aqui o banco de dados, e a gente vai criar também aqui o service que vai expor a nossa aplicação, e é claro, a gente vai expor essa aplicação é para fora do cluster kubernetes para a gente poder utilizar certo bom aplicação que a gente vai utilizar aqui vai ser a aplicação kubnews ela é uma aplicação escrita em Node.js que utiliza um banco de dados

**[01:42]** postgrips aqui embaixo na documentaçãoação eu tenho as variáveis de configuração que eu preciso especificar para acessar o banco de dados. Eu tenho aqui o nome do banco de dados, o usuário, a senha e o host que é o endereço do banco de dados. Então eu tenho que subir a aplicação e fazer essas configurações aqui. É claro também criando aqui o deploy do banco de dados. Então, a gente vai fazer o deploy do banco de dados e depois da aplicação, certo? E é claro, a gente vai criar também a imagem dessa aplicação. Então, eu recomendo que você faça um fork aqui desse projeto, do projeto é cubi news e utilize aí pra você poder subir e é o seu manifesto subir aqui as imagens e poder rodar de forma que você consiga alterar aqui o código se você tentar clonar aqui direto você não vai conseguir porque não tem permissão então faz um forte que conta, é só colocar aqui e vai dar bom, certo?

**[02:46]** Aqui no caso, eu já tenho ele aqui, já está aqui na minha máquina, eu vou abrir aqui o VS Code e deixa eu pegar aqui, ele abriu aqui na outra janela, eu tenho ele já aqui, certo? E como eu disse, ele é uma aplicação em Node.js, então a gente vai criar a imagem e depois fazer o deploy

---

← [Boas práticas](../m06-gerenciamento-de-configuracao/dp06-m06-a12-boas-praticas.md) · [Criar a imagem da aplicação](../m07-deploy-do-kube-news/dp06-m07-a02-criar-a-imagem-da-aplicacao.md) →
