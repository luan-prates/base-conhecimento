---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Apresentação do projeto"
aula: 3
titulo: "Didática e dinamica das aulas"
duracao: "05:18"
status: transcrita
conteudo_id: 13749
video_id: "973facbd-5e99-4779-9f1e-0b9088e3466c"
temas: []
---

# Didática e dinamica das aulas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Apresentação do projeto](f345-m01-apresentacao-do-projeto.md)

← [Sobre as tecnologias e decisões tecnológicas](../m01-apresentacao-do-projeto/f345-m01-a02-sobre-as-tecnologias-e-decisoes-tecnologicas.md) · [Recomendações de leitura](../m01-apresentacao-do-projeto/f345-m01-a04-recomendacoes-de-leitura.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua a nossa saga aqui, a nossa API do catálogo. Ainda a gente não começou, mas nós já iniciamos aqui a saga das aulas. Nessa aula, eu quero alinhar a expectativa com vocês. Espero que vocês já tenham visto, pelo menos, algumas aulas, algumas partes lá do microserviço número 1. Mas eu quero alinhar aqui, justamente, a dinâmica de como que eu vou lidar com a didática nesse módulo, tendo em vista que a gente já viu o Nest, já viu algumas coisas lá no primeiro módulo. Então, alinhar essas expectativas, já deixar isso claro pra você, já vai deixar a sua expectativa alinhada com o que eu vou seguir durante as aulas. Então, como nós já temos o NestJS explicado, montado ali a API REST com ele, a parte de testes com o Jest, todos os conceitos que a gente já viu, nós vamos utilizar boa parte daquele projeto. Então, eu vou até jogar aqui na tela o meu VS Code. Esse aqui é o projeto que a gente desenvolveu durante as aulas.

**[01:06]** Então, nós temos lá a parte do core, do command, lá que gera o consumidor com ReptMQ. Nós vamos utilizar essa base do Dockerfile, vai ser muito parecido. Então, muitas coisas a gente vai copiando. Eu vou avisando pra vocês durante as aulas, isso aqui eu copiei igual lá do outro projeto. Então, nós vamos gerar um projeto idêntico com as mesmas configurações do test-config. Essa configuração aqui do core vai ser a mesma coisa, utilizando o SWC para poder acelerar o nosso processo de testes e também até o build de dev e de prod do Nest. Então, essa configuração aqui vai ser a mesma coisa. A gente vai ter lá o Docker Compose de dev. Eu vou passar aqui algumas novidades também que a gente tem em relação ao DevContainer, até para melhorar o nosso ambiente. Mas, em se tratando do que foi desenvolvido, essa parte do shared, a gente vai usar basicamente ela inteira. Eu vou tentar copiar sempre o que eu vou utilizando para deixar bem claro o que eu estou utilizando no momento. Mas, por exemplo, essas questões aí de a base do agregate root, o idermonar, classe entidade, value object, é a mesma coisa. A gente não vai criar do zero, não vou fazer isso novamente. A gente só vai se concentrar em coisas novas. Nós vamos ser eficientes aqui. Eu só quero passar novos conceitos pra vocês. Então, algumas coisas também das entidades agregados, a gente vai acabar copiando também. Então,

**[02:50]** a dinâmica é justamente essa. Nos testes, o mesmo conceito. Pegando aqui o caso de testes do agregado de entidade. Eu não preciso mencionar novamente a questão de como trabalhar com o Jest, de como fazer a execução dele, de como usar as associações, a dinâmica dos mocks, spies, test hit, essas coisas todas nós já vimos. É claro que vão ter algumas coisas mais novas aqui, mas eu não preciso ficar... Quando você olha, eu espero... Nesse módulo aqui, eu espero que você já tenha visto boa parte do primeiro, pelo menos. Quando você olha para esse código aqui, você tem que entender o que está acontecendo. A gente está criando o agregado, fazendo aqui o teste de todas as propriedades. E eu sei que tem um teste dentro do describe, tem um before. Eu espero que você já entenda tudo isso. Então, a gente vai mais direto ao ponto. Somente no que é necessário, porque não tem sentido nenhum a gente fazer isso do zero novamente. Seria perca de tempo. Estaria eu perdendo o meu tempo e gastando tempo de vocês também. Então, por exemplo, na questão de repositório, na hora de a gente for criar os contratos, o contrato do repositório vai ser basicamente idêntico ao que a gente já tinha, mas aí a implementação do Elasticsearch que é diferente. A gente vai criar juntos, o teste container é um assunto totalmente novo. Os casos de hoje a gente já sabe o que é, já sabe criar, como que é a dinâmica deles. Então, nós vamos também um pouco mais direto. Então, a dinâmica é justamente surfar conceitos repetidos. Claro que

**[04:35]** às vezes eu posso refrescar alguma questão ou outra na memória aí de vocês, mas a gente já vai direto ao ponto. Então, o intuito do curso é esse. Vai ser um curso bem mais direto do que o anterior, porque no anterior a gente solidificou o Domain Domain Design, Clean Architecture, trabalhou com testes exaustivos em cada ponto, fez o teste end-to-end, fez teste de unidade para controller, criou o nest do zero, foi criando um monte de coisas do zero. Aqui a gente já não é mais leigo nessa situação. Então, maravilha pessoal. Explicado isso aí, vamos seguindo a nossa saga. É isso aí e até a próxima.

---

← [Sobre as tecnologias e decisões tecnológicas](../m01-apresentacao-do-projeto/f345-m01-a02-sobre-as-tecnologias-e-decisoes-tecnologicas.md) · [Recomendações de leitura](../m01-apresentacao-do-projeto/f345-m01-a04-recomendacoes-de-leitura.md) →
