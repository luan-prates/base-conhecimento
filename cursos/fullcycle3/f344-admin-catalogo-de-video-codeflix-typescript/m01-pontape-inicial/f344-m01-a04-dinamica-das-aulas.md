---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Pontapé Inicial"
aula: 4
titulo: "Dinâmica das aulas"
duracao: "04:11"
status: transcrita
conteudo_id: 11468
video_id: "89375b07-67f8-4575-b5da-92142b7b3e45"
temas: []
---

# Dinâmica das aulas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Pontapé Inicial](f344-m01-pontape-inicial.md)

← [Conhecendo a API REST a ser construída](../m01-pontape-inicial/f344-m01-a03-conhecendo-a-api-rest-a-ser-construida.md) · [Literatura recomendada](../m01-pontape-inicial/f344-m01-a05-literatura-recomendada.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos essa saga aqui no nosso CodeFlix. Vamos entender agora como que vai ser a dinâmica das aulas, como que nós vamos construir esse microserviço administrativo. Então, nós vamos começar montando o ambiente de desenvolvimento. Como a gente aprendeu bastante aqui no Full Cycle, o Docker é a ferramenta principal e inicial para que a gente possa fazer todo o nosso desenvolvimento. Então, nós vamos desenvolver do começo ao fim sempre com o Docker. Nós vamos falar também sobre a ideia de desenvolvimento. A gente vai utilizar o VS Code, mas deixo esse assunto para depois. Mas algumas preocupações também com o IDE acabam sendo interessantes, porque quanto melhor a sua experiência, quanto mais prático for o desenvolvimento, mais produtivo você vai ser.

**[00:50]** Então, como eu falei, nós não vamos começar com o Nest logo de cara. Nós vamos ver que é possível a gente modelar, criar a nossa aplicação TypeScript com o Node, utilizando essas fundamentações que a gente já passou aqui no curso, Clean Architecture, Domain-Domain Design, sem nenhum framework. Então, nós vamos construir o nosso core. Vamos chamar aqui o core da aplicação TypeScript. A gente vai ter testes e mais um monte de outras coisas. E nós vamos começar pela categoria. Então, nós vamos montar essa entidade, montar toda a estrutura sempre trabalhando com testes, aqui nós vamos trabalhar com pirâmide de testes. A famosa pirâmide de testes, testes unitários, testes de integração e end-to-end.

**[01:38]** Aí, a nossa aplicação vai ter os casos de uso e também o repositório para poder lidar com essa entidade aqui. E depois vai vir os testes end-to-end para que a gente possa finalizar a parte da categoria. Aí nós vamos repetir para gênero e cast member. Na verdade, o cast member vai ser primeiro aqui, porque ele vai ser um... Vou até colocar o vídeo, que o vídeo vem por último. O cast member vai ser uma parte de projeto, que é basicamente as mesmas coisas de categoria, exceto ali pelo campo de tipo, que ele pode fazer a gente ter dificuldade para filtrar e para organizar isso através das camadas.

**[02:26]** Então, a gente vai acabar tendo esse desafio, mas nós vamos ver como resolver também. E aí, o caso aqui da API com o Nest, eu vou até jogá-la para cima, porque aqui nós vamos criar a API com o Nest e ir repetindo isso para todas as outras entidades. Depois que a gente fizer essa parte aqui do vídeo, nós vamos comunicar lá com o encoder de vídeo através do RAPTMQ, nós vamos agregar o RAPTMQ no Nest. Essa parte aqui vai ser bem interessante. Key Cloak para trabalhar com a autenticação. E, na verdade, aqui eu vou até colocar que a gente vai também trabalhar com logs. Nós já vamos plugar a nossa aplicação ali para poder rastrear tudo o que está acontecendo nela e nós vamos montar um CI.

**[03:15]** Então, aqui nós já vamos ter uma esteira ali com GitHub Action. GitHub Actions. E também a montagem de um Dockerfile para produção. Vamos montar toda a esteira com testes, etc. Isso aqui vai ser bem legal, porque o nosso intuito aqui é criar uma imagem menor, otimizada, que o nosso processo de CI seja bem rápido para depois o CD ser feito, o CD em outra parte ali na parte dos nossos deploys. Então, nós vamos começar aqui montando a nossa aplicação Core. Preparados, pessoal? Se segurem na cadeira, porque vai ser uma jornada que vai abrir a cabeça de vocês em relação a esse desenvolvimento de software, principalmente com o Node.

**[04:04]** Espero que vocês curtam demais esse módulo aqui do curso. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Conhecendo a API REST a ser construída](../m01-pontape-inicial/f344-m01-a03-conhecendo-a-api-rest-a-ser-construida.md) · [Literatura recomendada](../m01-pontape-inicial/f344-m01-a05-literatura-recomendada.md) →
