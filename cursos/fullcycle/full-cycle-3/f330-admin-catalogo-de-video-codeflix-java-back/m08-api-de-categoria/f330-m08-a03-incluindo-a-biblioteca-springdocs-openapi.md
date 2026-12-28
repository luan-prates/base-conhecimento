---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 3
titulo: "Incluindo a biblioteca springdocs openapi"
duracao: "07:40"
status: transcrita
conteudo_id: 8516
video_id: "31cb124c-d454-4252-a51e-cd0f87188925"
temas: []
---

# Incluindo a biblioteca springdocs openapi

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Criando controller de categoria](../m08-api-de-categoria/f330-m08-a02-criando-controller-de-categoria.md) · [Criando a estrategia para testes integrados de controller](../m08-api-de-categoria/f330-m08-a04-criando-a-estrategia-para-testes-integrados-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai configurar o SpringDocs OpenAPI aqui na nossa aplicação para que a gente possa criar uma documentação em cima da aplicação que a gente está expondo, do microserviço para que outras pessoas que queiram eventualmente integrar com a gente, a gente compartilha apenas a URL do Swagger e eles vão poder ver a documentação viva. E o que a gente vai fazer então? A gente vai abrir aqui a aba de Project, dentro de Infrastructure, vamos até o build.gradle do nosso Infrastructure, eu vou colapsar aqui para a gente enxergar melhor, e a gente vai colocar aqui duas dependências. Deixa eu copiar aqui, para facilitar, a gente vai colocar essas duas dependências aqui. Então a primeira do modo SpringDoc e o artefato SpringDoc OpenAPI WebMVC-Core. Esse aqui é o mais importante de todos. É o cara que vai interpretar o Spring para gerar a documentação pra gente. E o segundo módulo que é o SpringDoc OpenAPI-UI, que é os WebJars que já vem pronta uma telinha para a gente poder ver essa documentação viva. Muito bacana. Então eu vou dar um sync do Gradle aqui e beleza, está syncado. E eu vou subir a aplicação agora no modo com o Profile Development. Então certifique-se de que você está utilizando o docker, que o docker esteja de pé. Então vou subir aqui a nossa aplicaçãozinha.

**[01:32]** Bacana, já quase subiu inteira e subiu na porta 8080. Então eu vou vir até o navegador, localhost 8080 e, peraí, deixa eu só ajustar o browser aqui que ele está muito pra fora da tela. Bacana, então a gente vai vir aqui para a barra Swagger-UI e ele já vai redirecionar para o índex pra gente. Está vendo? Essa rota aqui vai ser a rota do nosso Swagger, que é a implementação por debaixo dos panos, que o SpringDoc usa, mas seguindo o OpenAPI-Definition, que é a especificação aberta da documentação. Então está vendo aqui que ele já criou pra gente?

**[02:17]** CategoryController, tem até aqui o PaginationObject, que ele entendeu. Aqui a gente tem os dois endpoints, mas eles ainda estão meio sem definições, não está muito claro o que eles fazem. A gente vai começar agora a declarar as coisas. Então eu vou parar aqui a nossa aplicaçãozinha. Show de bola! E agora a gente vai começar a customizar para declarar e criar a documentação viva. Então eu entrei aqui no nosso Category API, onde a gente deixa as definições, e aí a gente vai definir aqui a tag, e essa tag a gente vai colocar name Categories com maiúsculo, então aqui é o nome do resource que estamos expondo. Aqui no CreateCategory eu vou arroba Operation, e aí a gente vai colocar aqui um Summary, e vamos colocar Create a New Category. E tem outras coisas que a gente pode colocar, então a gente pode colocar o nome do método, descrição, operation noidista, deprecador se não está, e muita coisa que a gente pode colocar aqui, mas vamos pôr o básico para eu te mostrar. Então, Create a New Category, e agora a gente vai colocar as respostas, então API Responses com S, para que a gente possa, dentro dele, colocar aqui uma lista de respostas. Então vamos lá, API Response agora sem S, então Response Status Code, 200, e Description

**[04:05]** Created, opa 200 não, 201 porque é Created, Created Successfully. Beleza, que marca a gente pode declarar aqui? Vamos declarar, por exemplo, um 422, então, 422 Unprocessable Error, então aqui é um Unprocessable Error, é claro que eu não estou colocando algo muito descritivo, poderia ser algo bem melhor, então aí cada um vai colocar na sua documentação o que for pertinente, mas por exemplo, 422 é quando a gente lança uma exception para o conto de algum Validation Error, então poderia ser, a Validation Error was Thrown, por exemplo.

**[04:59]** Que mais? 500, então esse cara aqui, a Internal, não é, a Uninternal Server Error was Thrown, ou a Unexpected Server Error was Observed, então aqui tanto faz, cada um vai colocar o que for pertinente para a sua aplicação, se quiser pôr em português também fica à vontade. Que mais? A gente pode fazer por List também, então vamos lá, aqui a gente pode colocar aqui, então Operation, vamos colocar Summary, e a gente vai colocar List All Categories Vaginated, beleza, então o que mais? Vamos trazer aqui o API Responses para cá, porque ele também tem respostas, então 200, ok, Listed Successfully, beleza, que mais? 422, acho que não é possível de lançar, ou melhor, até é possível né, se de repente a Validation Error was Thrown, então a Invalid Parameter was Received, então a gente recebeu um parâmetro inválido, 500, a Uninternal Server Error was Thrown, show de bola, então já temos aqui dois caras que estão começando uma documentação, vamos subir agora a aplicação para ver como que vai se

**[06:40]** comportar, então lembra como é que estava? Estava assim, já vou dar Refresh e vocês vão ver, e olha como começa a sujar bem mais, por isso que é importante deixar a documentação separada, esses markups separados do próprio controller em si, que fica bem mais clean, então vamos ver como é que ficou, vou dar um Refresh aqui, e show de bola, agora já mudou para Categories, aqui tem o descritivo do que é, aqui já tem as respostas que ele pode esperar, então por qual razão estava sendo lançada essa resposta, e assim por diante, também dá para descrever aqui os parâmetros, então você consegue, ele já até fala o Default Value, você consegue depois colocar um descritivo nos parâmetros também, então tem bastante coisa para a gente explorar, espero que vocês tenham gostado, a gente começou o básico de uma documentação de uma API, uma documentação viva, e vejo vocês na próxima aula.

---

← [Criando controller de categoria](../m08-api-de-categoria/f330-m08-a02-criando-controller-de-categoria.md) · [Criando a estrategia para testes integrados de controller](../m08-api-de-categoria/f330-m08-a04-criando-a-estrategia-para-testes-integrados-de.md) →
