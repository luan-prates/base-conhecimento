---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 3
titulo: "Ferramentas para o módulo atual"
duracao: "04:32"
status: parcial
conteudo_id: 9355
video_id: "0abaada5-40be-44f5-b942-d8b6fed7089c"
temas: []
---

# Ferramentas para o módulo atual

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Rodar o microsserviço de encoder de videos](../m37-rabbitmq/f338-m37-a02-rodar-o-microsservico-de-encoder-de-videos.md) · [Instalar e configurar package de php amqp](../m37-rabbitmq/f338-m37-a04-instalar-e-configurar-package-de-php-amqp.md) →

## Transcrição

> A legenda da plataforma termina em 03:23 de 04:32. O restante está pendente.

**[00:00]** Até então a gente trabalhou o nosso projeto com o mínimo de ferramentas possíveis. Na maioria das vezes eu tinha simplesmente o VSCode, rodava os testes no próprio terminal e tudo certo. Porém, agora a gente vai ter que trabalhar com várias ferramentas. Pra mim, com uma resolução bem pequena, fica um pouquinho mais difícil, mas pra você que tiver várias telas, quanto mais telas, melhor, porque você consegue dividir algo pra cá, algo pra lá, enfim. Então, algo que não pode faltar a partir de agora, você vai precisar acessar o teu microencoder, feito em Golang, o que a gente fez na aula passada, o CD, o Cycle, lembra que a gente tem o nosso microserviço, encoder, então eu vou ter que deixar ele rodando, então pra isso o docker exec o id do container, make server, ou o nome do container, que no caso foi o que eu coloquei aqui, foi o nome aleatório que ele criou, então esse cara aqui vai precisar estar rodando o Runtime, ou seja, o tempo todo, algo que eu vou fazer aqui no meu projeto do lado, se eu não ctrl-j aqui, vou vir aqui no bash, vamos pegar o deletar todas as minhas tabelas e criar de novo, pra zerar o banco aqui, trocou todas as minhas tabelas e criou de novo, agora o próximo passo que eu vou fazer, vou acessar aqui o Flinkr, vou criar aqui uma categoria, um gender, um castmember, antes de fazer isso,

**[01:41]** vou abrir aqui o meu postman também, que é outro que a gente vai precisar de ter aberto agora, vamos aqui no nosso create video file, que é simplesmente a URL, aqui estou passando as informações obrigatórias pra criar um vídeo, essas categorias que eu vou pegar agora do nosso artisan, que eu vou criar agora essas categorias, e eu preciso de um arquivo mp4, então aqui no nosso video file, lembrando que eu estou enviando aqui o body com form data, vou pegar aqui qualquer vídeo, tanto faz, deixa que eu envie um vídeo mp4, deixa que eu criei uma categoria, veja que eu estou passando a única categoria, vou pegar aqui o meu arquivo mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4, mp4,

---

← [Rodar o microsserviço de encoder de videos](../m37-rabbitmq/f338-m37-a02-rodar-o-microsservico-de-encoder-de-videos.md) · [Instalar e configurar package de php amqp](../m37-rabbitmq/f338-m37-a04-instalar-e-configurar-package-de-php-amqp.md) →
