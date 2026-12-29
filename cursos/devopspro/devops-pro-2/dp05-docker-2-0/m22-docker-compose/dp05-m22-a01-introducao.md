---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 1
titulo: "Introdução"
duracao: "05:26"
status: transcrita
conteudo_id: 551
video_id: "7acfb398-53d9-4aa1-8849-86b916ed3db0"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Atualização da aplicação](../m21-aplicacao-100-no-docker/dp05-m21-a06-atualizacao-da-aplicacao.md) · [A evolução do docker compose](../m22-docker-compose/dp05-m22-a02-a-evolucao-do-docker-compose.md) →

## Transcrição

**[00:00]** Até agora você aprendeu aqui comigo como criar suas redes no Docker, criar os volumes, criar vários containers, conectar containers entre si. E, putz, a gente conseguiu colocar uma aplicação no ar 100% utilizando containers. Mas vamos combinar uma coisa? Todo esse processo é complexo. Eu tenho que criar o container do banco de dados ou da persistência mapear volume criar Network criar vários containers conectar entre si e cara a chance de dar problema ali na hora de criar aí a sua stack a sua solução de desenvolvimento, de infraestrutura, de estudo, cara, é grande, né?

**[00:47]** Você pode esquecer ali um comando, executar na ordem errada e acaba dando errado. Então, agora, esse capítulo aqui é dedicado a te ensinar um recurso muito interessante do Dockercker que é o docker compose o docker compose ele é uma receita para você criar diversos containers a sua stack todas as tecnologias que você vai utilizar para desenvolver a aplicação para executar os containers em um ambiente para testar um conceito para você estudar e o docker-compose vai te ajudar a criar toda uma stack de containers então isso vai fazer com que você ganhe muito mais produtividade no seu dia a dia o docker-compose basicamente é um arquivo embo com toda a especificação de containers, volumes, networks e outros detalhes mais para você rodar ali uma solução com um simples comando. Você vai criar ali um arquivo em YAML e você vai fazer ali a criação de todos os seus containers, de todas as suas networks para a solução que você quer rodar.

**[02:02]** Isso é irado, por quê? Porque você começa a deixar de executar comandos docker container run, docker network create, docker volume create, e passa a especificar tudo de uma maneira declarativa num arquivo emul e simplesmente aplica. E esse conceito de criação declarativa, você vai levar também para o Kubernetes, quando você for estudar o kubernetes porque você vai passar a trabalhar com código não deixa de ser uma infraestrutura como código talvez não igual terraform e ansible mas você começa a montar as suas soluções declarando e código e aplicando na ferramenta e a ferramenta faz isso para você. Então, isso ajuda na documentação do seu ambiente, porque você passa a não colocar mais comandos para serem executados.

**[02:56]** E entrega ali o arquivo em YAML. Isso sobe tudo de uma vez. Facilita a construção de ambientes, se você está com uma equipe de desenvolvimento, chegou alguém novo para começar a desenvolver, ao invés de simplesmente fazer todo o setup do seu computador, colocar SDK, colocar banco de dados e tudo mais, você vai colocar um Docker Compose no repositório na esse profissional vai baixar esse docker compose e vai utilizar ali para montar todo o ambiente todas as dependências e começar a desenvolver vai ser muito mais produtivo muito mais produtiva ali na hora de iniciar o projeto para você estudar para você aprender uma nova ferramenta, vai ser muito mais fácil você criar ali um Docker Compose com tudo necessário para aprender essa ferramenta, esse novo recurso.

**[03:51]** E, cara, subir e descer esse ambiente vai ser muito mais simples de você estudar. Inclusive, eu vou mostrar para você como montar um catálogo de Docker Compose para você ter vários ambientes para você estudar. Isso é irado, isso ajuda muito no seu dia a dia. Enfim, são diversas vantagens que você vai ter aprendendo o Docker Compose. Mas é importante você entender uma coisa. O Docker Compose não é igual ao Dockerfile. Ele não tem ali o mesmo objetivo que o Dockerfile. O Dockerfile é utilizado para criar receita, para criar imagem de container. Com o Dockerfile você vai criar imagem de container, imagem Docker. Com o Docker Compose você vai criar receitas de containers. Receitas entre aspas.

**[04:37]** Você vai criar diversos containers. Então, Dockerfile você vai criar as imagens e o Docker Compose você vai criar os containers. E eu estou falando isso porque é muito comum essa confusão ali quando está começando a estudar esses elementos. Então, eles dois vão se complementar. Um não exclui o outro. Inclusive, eu vou mostrar como utilizar o Docker Compose vinculado a um docker-file para construir ali a imagem na hora que você está ali subindo uma stack, subindo um conjunto de containers com docker-compose. Mas calma, a gente vai ver como fazer isso. Por agora, eu só quero que você entenda que docker-compose e docker-file tem objetivos diferentes. Docker-file cria imagem e docker-compose cria containers, certo?

---

← [Atualização da aplicação](../m21-aplicacao-100-no-docker/dp05-m21-a06-atualizacao-da-aplicacao.md) · [A evolução do docker compose](../m22-docker-compose/dp05-m22-a02-a-evolucao-do-docker-compose.md) →
