---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Introdução"
aula: 2
titulo: "Como vai funcionar"
duracao: "02:29"
status: transcrita
conteudo_id: 10797
video_id: "26163d4d-94d0-43fd-804c-bc720f9620fd"
temas: []
---

# Como vai funcionar

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Introdução](f339-m01-introducao.md)

← [Boas-vindas ao microsservico api catalog video](../m01-introducao/f339-m01-a01-boas-vindas-ao-microsservico-api-catalog-video.md) · [Graphql](../m01-introducao/f339-m01-a03-graphql.md) →

## Transcrição

**[00:00]** Então agora, com o nosso diagrama secreto, vamos mostrar exatamente o que a gente vai fazer e em que ponto a gente está dentro do CodeFlix. Então, no módulo anterior, a gente criou, obviamente, o admin do catálogo de vídeo, onde a gente fez o upload dos vídeos, criou castmembers, categorias e etc. Então, toda essa parte, inclusive questões de upload do arquivo, conversão, conectar com outro microserviço, que é justamente o de encoder, já foi feito justamente no outro módulo, que é pré-requisito para este. E agora, então, o que a gente vai fazer? A gente está neste ponto aqui, nós já temos a base de dados MySQL, que é justamente o banco de dados utilizado no outro treinamento, no outro módulo, então agora a gente pega esses dados, vou dar um zoom para aumentar, para ficar mais fácil de ver, então a gente pega os dados do banco de dados MySQL com o Kafka Connect, então aqui eu vejo o nosso Kafka Connect, a gente vai utilizar ele aqui, justamente para pegar esses dados e replicar no Elasticsearch, então a gente vai fazer isso neste módulo daqui, que é um conceito bem de alto nível, bem legal, a gente vai fazer na prática, bem passo a passo aqui.

**[01:02]** Então mesmo que você não tenha experiência com essas ferramentas, mesmo que você não tenha experiência nenhuma, você vai conseguir na boa seguir esse treinamento aqui, porque eu vou mostrar bem de maneira bem fácil, embora são ferramentas de altíssimo nível, vai ser bem fácil trabalhar com isso daqui. Uma vez que a gente tem esses dados no Elasticsearch, o que a gente pode fazer? Não só podemos, nós vamos fazer neste módulo aqui. Então nós vamos construir nossa API, justamente com os dados que estão no Elasticsearch, e vamos disponibilizar os endpoints justamente para este aqui, para fazer o playback dos vídeos. Então agora entra um ponto bem legal, porque a gente não vai consumir os dados diretamente no MySQL, mas sim, os dados estarão replicados, serão replicados de forma automática através do Kafka Connect, justamente no Elasticsearch, então vai ser algo bem interessante mesmo.

**[01:49]** E com o Elasticsearch na mão, a gente pode fazer milhares de coisas, como por exemplo, filtros mais avançados, trabalhar com muitos mais dados, é justamente um grande ponto de todo esse nosso projeto prático, justamente pensar em uma aplicação que vai ter milhares de dados, uma aplicação realmente escalável. Então é justamente isso que a gente vai ver a partir de agora. Obviamente, tem também questões de autenticação, como Key Cloaks, não é qualquer pessoa que vai poder simplesmente consultar esse API de forma aberta, então tudo isso que a gente já viu também no módulo anterior, neste módulo aqui vai ser novamente reforçado, porque é um pré-requisito extremamente importante. Então é isso aí, e bora pra prática.

---

← [Boas-vindas ao microsservico api catalog video](../m01-introducao/f339-m01-a01-boas-vindas-ao-microsservico-api-catalog-video.md) · [Graphql](../m01-introducao/f339-m01-a03-graphql.md) →
