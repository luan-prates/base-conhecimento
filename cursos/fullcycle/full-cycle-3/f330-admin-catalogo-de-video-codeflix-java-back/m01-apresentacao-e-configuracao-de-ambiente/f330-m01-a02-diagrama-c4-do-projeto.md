---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Apresentação e configuração de ambiente"
aula: 2
titulo: "Diagrama C4 do projeto"
duracao: "03:33"
status: transcrita
conteudo_id: 8259
video_id: "c601526e-f267-4146-b2df-f4baf343f722"
temas: []
---

# Diagrama C4 do projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Apresentação e configuração de ambiente](f330-m01-apresentacao-e-configuracao-de-ambiente.md)

← [Boas vindas ao módulo](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a01-boas-vindas-ao-modulo.md) · [Mais detalhes do microservice de catálogo de vídeos](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a03-mais-detalhes-do-microservice-de-catalogo-de.md) →

## Transcrição

**[00:00]** Olá seja bem-vindo a mais uma aula e nessa aula eu vou explicar todo o projeto CodeFlix, através do diagrama C4 que construímos para explicar como os componentes dos containers se conversam entre si. Então, como você pode estar vendo aqui, vamos começar pelos atores, que são três. A gente tem o assinante da plataforma, que no caso é o mais importante, temos o administrador dos assinantes e temos o administrador do catálogo da plataforma. Começando pelo primeiro, o assinante da plataforma ele vai ter acesso a dois serviços, o primeiro que é o front-end do catálogo de vídeos, então esse cara ele é literalmente o SPA que vai exibir quais os conteúdos ele pode assistir e assistir os conteúdos.

**[00:53]** O assinante ele acessa também o administrador das assinaturas, para ele poder gerenciar qual assinatura é a dele, para ele poder cancelar a assinatura ou fazer um upgrade para uma melhor e todas as ambas as autenticações serão feitas utilizando o KeyCloak. Então o KeyCloak é um serviço muito utilizado hoje em dia para fazer a autenticação e autorização e é um serviço ultramente customizável. Então inclusive tem até um módulo aqui de como customizar o front-end dele que está muito bacana. Partindo para o próximo ator, a gente tem o administrador dos assinantes. Esse cara ele vai ter acesso ao microserviço de assinatura e também utilizará o KeyCloak para fazer a autenticação e autorização e esse cara, o papel dele é justamente gerenciar quais os planos que são disponíveis para os assinantes utilizarem e também gerenciar as assinaturas. Eventual problema com algum assinante ele pode vir aqui e modificar algo manualmente. O terceiro autor é o administrador do catálogo de vídeo. Então esse cara ele é o cara que vai fazer o payload dos novos vídeos, é o cara que vai alterar a descrição, é o cara que vai alterar o nome, o elenco. Então ele é um papel muito importante que utilizará um front-end, que é um SPI em React, para fazer essa administração e se comunicará com o back-end do administrador do catálogo de vídeo, que é justamente o back-end que a gente vai construir aqui nesse módulo juntos.

**[02:23]** E eu vou fazer um deep dive dele no próximo aula. Esse back-end, ele é muito completo e você pode ver que ele vai ter duas partes que se conectam a ele. A primeira é o encoder de vídeo, que é um microserviço em Golang e a comunicação se dará através de filas com o RabbitMQ. Então no decorrer desse módulo a gente vai conectar o nosso microserviço com o Rabbit e enviar novidades toda vez que houver um upload de vídeo, para que o encoder se possa fazer todo o processo de encoding, transcoding, para tornar mais otimizado e em várias proporções para os nossos assinantes. Além disso, a gente vai ter um Kafka Connect lugado no nosso administrador de catálogo de vídeo, para que ele possa ficar replicando a informação para o próprio catálogo em si, que é a API que o front-end de catálogo vai utilizar para disponibilizar para os assinantes quais os vídeos eles podem assistir. Então como você pode ver, é um projeto muito completo, é um sistema muito parecido com o que a Netflix faz e vai ser um prazer enorme construir isso aqui junto com vocês.

**[03:29]** Então, vejo vocês na próxima aula.

---

← [Boas vindas ao módulo](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a01-boas-vindas-ao-modulo.md) · [Mais detalhes do microservice de catálogo de vídeos](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a03-mais-detalhes-do-microservice-de-catalogo-de.md) →
