---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Níveis de Maturidade de Richardson"
aula: 1
titulo: "História do Richardson Maturity Model"
duracao: "06:13"
status: transcrita
conteudo_id: 14748
video_id: "ac450724-1ce9-4b68-a6f3-1f38d8ac9128"
temas: []
---

# História do Richardson Maturity Model

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Níveis de Maturidade de Richardson](f406-m04-niveis-de-maturidade-de-richardson.md)

← [Não ter padrão no retorno dos dados](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a09-nao-ter-padrao-no-retorno-dos-dados.md) · [Level 0 - The Swamp of Pox](../m04-niveis-de-maturidade-de-richardson/f406-m04-a02-level-0-the-swamp-of-pox.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua a nossa saga aqui no nosso curso de Resting. Agora nós vamos falar do tão famoso nível de maturidade de Richardson ou modelo de maturidade. Na verdade, o nome oficial disso é Richardson Maturity Model, mas em inglês também você encontra levels em vez do models, enfim, você pode às vezes pesquisar de várias formas para poder tentar achar alguma coisa, mas em português a gente pode falar do modelo de maturidade do REST, para não ficar pronunciando Richardson também, enfim. A questão é que a gente volta àquele post lá de 2008 do Roy Fielding, como estabelecer que uma API, de fato, é uma API RESTful, ela tem que ser guiada por hipertexto.

**[00:50]** Mas aqui no próprio post do Roy Fielding, ele vai respondendo algumas pessoas diante do que ele falou aqui, e aí ele fala que ele fracassou em estabelecer critérios claros para a gente poder falar assim, ó, a API é REST ou não é. Ele fala que ele falhou não porque ele tentou fazer isso, mas porque ele não teve tempo. Ele tem uma bela dissertação ali de doutorado, mas ele não se concentra em vezes pra você poder analisar. Então, em 2008, um cara chamado de Leonard Richardson, eu tenho que lembrar de falar dessa forma, porque às vezes eu falo também da outra, ele fez uma apresentação, ele conta que ele estava incomodado, justamente porque desde 2000 ali até 2008, na verdade, a gente já falou aqui que o REST estava sendoodado, justamente porque desde 2000 até 2008, na verdade, a gente já falou aqui que o REST estava sendo criado desde 1994, então muito mais que oito anos nesse momento, a comunidade ficava se debatendo para poder falar o que é REST e o que não é, justamente por isso que o próprio criador do termo faz uma postagem dessa aqui falando que se a sua API REST não tem hipertexto, ela não é uma API REST.

**[02:07]** Então, nessa apresentação, que inclusive está nesse endereço aqui, eu vou colocar esse link também para vocês, uns slides lá bem antigos, a gente pode clicar aqui no ato 3, a apresentação é bem legal de ler, inclusive o que resume os níveis de maturidade é isso aqui, a gente tem o nível 1, 2 e 3, mas tem o nível 0 que é onde a gente está aqui, que é justamente o poço da varíola, né, chamado de Swamp of Pox ele estabeleceu esses níveis de maturidade pra gente conseguir ter uma análise melhor de quão madura essa API em relação ao REST, do quanto ela implementou. Eu gosto desse tipo de análise porque muitas vezes você tem uma API que não necessariamente tem todos esses pontos e às vezes não precisa ter, pelo seu contexto, a análise aqui já seria uma outra história porque se tem uma API privada para algo mais específico no contexto da sua empresa está atendendo, então eu não vou fazer esse julgamento tem uma série de problemas e com certeza com o tempo você vai ter que lidar com esses problemas mas aí a gente tem esses níveis de maturidade que agora fica muito mais fácil de analisar se ela é uma API RESTful ou não.

**[03:29]** E ele se concentra em alguns pontos principais do REST para poder analisar, eu considero que você tem que ter aquelas pilares, aqueles cinco pilares principais também sendo analisados, mas aqui fica mais fácil. Então, essa imagem que fica um pouco melhor, nós temos esses quatro níveis, mas o de baixo a gente desconsidera, porque esse The Swamp of Pox, que é o pântano da varíola, é onde que a gente está com a nossa API. Não tem interface uniforme, não é stateless, tem vários problemas ali nas URIs, enfim, não tem esses padrões. Então, a ideia dessa questão do pântano da varíola, a gente está num lugar cheio de problemas, doença, enfim, coisas ruins.

**[04:19]** E nós queremos chegar aonde? Na glória do REST. É aqui que a gente quer chegar. Porque nós queremos implementar essa arquitetura porque essa arquitetura vai permitir que a gente tenha uma boa API construída. Então nós temos que passar por todos esses níveis. Não significa que você tem que desenvolver o nível 1, depois o 2, depois o 3, não. Você pode já estar desenvolvendo a sua API e já trabalhando com os três níveis ao mesmo tempo. Mas o ponto que a gente pode olhar para uma API e falar assim, essa API aqui tem um nível de maturidade nível 0. Vou começar aqui pelo 0. Na verdade, não tem nenhum nível de maturidade. Ou senão ela tem 1, ou senão tem o dois, ou se não tem o três.

**[05:08]** E se você chegou no três, você está aqui na glória do resto, que é onde nós queremos chegar, onde nós queremos aprender também. Então, esse nível três, inclusive, eu quero deixar esse comentário aqui registrado, é interessante o Richardson falar sobre hypermedia porque é muito bem esse conceito de como chegar ali à glória, né? Como se você tivesse a iluminação lá na frente e a gente quer chegar lá. Então, o que eu vou fazer é nas próximas aulas nós vamos falar um pouquinho sobre cada um dos níveis, nós vamos falar na teoria e depois nós vamos nos concentrar em implementar cada um dos níveis de maturidade, vai ficar muito claro, você vai fixar muito melhor e aí nós vamos ter a glória do nosso REST, então vamos seguir a nossa saga, é isso aí e até a próxima

---

← [Não ter padrão no retorno dos dados](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a09-nao-ter-padrao-no-retorno-dos-dados.md) · [Level 0 - The Swamp of Pox](../m04-niveis-de-maturidade-de-richardson/f406-m04-a02-level-0-the-swamp-of-pox.md) →
