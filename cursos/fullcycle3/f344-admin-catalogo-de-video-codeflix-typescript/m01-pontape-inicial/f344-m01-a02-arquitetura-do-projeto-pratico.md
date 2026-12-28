---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Pontapé Inicial"
aula: 2
titulo: "Arquitetura do projeto prático"
duracao: "06:03"
status: transcrita
conteudo_id: 11466
video_id: "b071b4dc-cba0-45ed-b305-7daf28dab3fa"
temas: []
---

# Arquitetura do projeto prático

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Pontapé Inicial](f344-m01-pontape-inicial.md)

← [Apresentação](../m01-pontape-inicial/f344-m01-a01-apresentacao.md) · [Conhecendo a API REST a ser construída](../m01-pontape-inicial/f344-m01-a03-conhecendo-a-api-rest-a-ser-construida.md) →

## Transcrição

**[00:00]** Começando a nossa saga aqui no nosso admin do catálogo, a nossa aplicação administrativa, nessa aula, nós vamos entender a arquitetura do nosso projeto e também a arquitetura desse primeiro microserviço que nós vamos construir. Então, vamos lá, pessoal. Esse diagrama aqui é um diagrama C4, muito utilizado para que a gente possa ter essa amplitude, essa visão de que a gente está construindo um microserviço e essa visão de sistemas e também outras coisas. O diagrama C4 é muito bom porque a gente trabalha ali programando ele, não tem que ficar fazendo nada de arrastar setinha, então, você consegue ir mantendo ao longo do tempo. Dê uma olhada, se você não conhece, que é bem legal.

**[00:47]** Então, vamos começar aqui pela administração dos vídeos. A gente vai ter ali o perfil de um administrador que ele vai gerenciar... Será que eu consigo puxar um zoom aqui? Ele vai gerenciar o catálogo de vídeos, então, nós vamos ter cadastro de categorias, vídeos, cast member, gêneros. Mais tarde, a gente fala um pouco melhor sobre isso, mas aí vai ter o front-end, nós vamos ter o modo de react da parte administrativa, nós vamos construir uma SPA que vai conversar com essa aplicação que nós vamos construir aqui nesse módulo, que é o back-end do admin do catálogo de vídeos. Então, tudo que o admin vai fazer lá no front-end vai ser mandado para cá via uma API REST.

**[01:38]** Esse é o nosso objetivo. À medida que a gente vai fazendo tudo aqui nessa API REST, que vai ter um banco de dados, a gente vai enviando para o Kafka Connect, a gente tem um módulo aqui no Full Cycle, para poder sincronizar com a API do catálogo que vai servir os assinantes da nossa aplicação. Então, esse aqui é o outro microserviço que a gente tem. Mas, à medida que nós vamos mantendo os dados dessa aplicação, nós vamos ter os uploads dos vídeos. A gente tem ali um trailer, o vídeo oficial, tem também as imagens, mas esses vídeos, eles precisam ser convertidos de um formato MP4 para MPG Dash. Então, nós vamos, através do ReptMQ mensageiria, foi feito o upload, nós vamos subir para o storage e aí vai para esse encoder de vídeo, que é uma aplicação Golang, que também já tem um módulo disponível no Full Cycle, ele vai fazer a conversão para MPG Dash e a gente vai estar com a nossa tarefa concluída aqui.

**[02:47]** Então, essa aqui é a primeira comunicação também que nós vamos ver aqui nesse módulo. A gente vai ver o ReptMQ, juntamente com o Node e com o Nest. Toda autenticação é provida por um sistema centralizado, que é o Kikloke. Nós temos o módulo também já aí no Full Cycle. Então, quando o admin quer logar aqui nesse front-end, usar a API, ele vai ter que logar ali no Kikloke. Todo mundo vai ter que, de alguma forma, passar aqui pelo Kikloke. Mas aí eu tenho aqui o API do catálogo de vídeos, que aqui é o assinante acessando, ele acessa o serviço de assinatura para poder gerenciar a assinatura, fazer o pagamento ali e vai ter o front-end dele para poder consumir e assistir todo o nosso conteúdo, o nosso CodeFlix.

**[03:42]** E aí ele vai pegando aqui tudo do catálogo. Então, essas duas aplicações aqui sendo conectadas via o Kafka Connect, que ele vai sincronizar os dados do MySQL para o Elasticsearch, que vai estar aqui. Então, a nossa arquitetura, ela não é difícil de entender, mas nada é tão simples quanto parece. Olhando agora no nível, porque o C4 é legal que a gente consegue ir aprofundando níveis, não que eu fiz isso aqui, eu apenas mudei de imagem, mas eu poderia criar um diagrama que eu clicasse ali e criei agora no nível do meu back-end. Então, nós vamos ter aqui a nossa API REST. Aqui eu não quero falar do front-end, o front-end só vai se comunicar ali via REST, mas está no outro módulo.

**[04:27]** Nós vamos nos concentrar aqui. Então, nós vamos ter essa aplicação que vai utilizar o DDD, Clean Architecture, etc., com um banco de dados MySQL. E aí todo o armazenamento dos uploads dos vídeos, nós vamos usar o Google Cloud Storage. Então, fez o upload de vídeo direto lá na cloud, a gente vai ver isso mais para frente no curso e tudo o que vai sendo feito, nós vamos... Na verdade, não precisa fazer nada na aplicação, o Kafka Connect já vai plugar aqui no MySQL automaticamente e os dados vão sendo sincronizados a partir do Debezian no MySQL. Também tem outras coisas que a gente poderia utilizar. E quando o payload é feito para cá, a gente vai mandar uma mensagem lá para o encoder de vídeo via ReptMQ falando que tem um novo payload aí.

**[05:13]** Ele vai buscar o vídeo lá no storage, faz a conversão de MP4 para o MPEG e DASH, republica o vídeo e a gente recebe uma mensagem de volta via ReptMQ falando, beleza, está ok. Porque aí a gente sabe que esse vídeo, quanto para que seja um filme, uma série, está totalmente preparado para que seja assistido pelos nossos assinantes. A gente vai ter um controle de saber se o vídeo está em todas as informações prontas. Aí, sim, ele vai ficar disponível lá. Então, está aí a arquitetura do nosso projeto prático. Vamos, então, dando start aí na nossa saga.

**[06:01]** É isso aí e até a próxima.

---

← [Apresentação](../m01-pontape-inicial/f344-m01-a01-apresentacao.md) · [Conhecendo a API REST a ser construída](../m01-pontape-inicial/f344-m01-a03-conhecendo-a-api-rest-a-ser-construida.md) →
