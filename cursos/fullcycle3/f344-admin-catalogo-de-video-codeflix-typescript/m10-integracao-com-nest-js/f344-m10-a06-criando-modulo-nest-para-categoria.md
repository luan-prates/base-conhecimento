---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 6
titulo: "Criando módulo Nest para Categoria"
duracao: "08:47"
status: transcrita
conteudo_id: 11617
video_id: "f3718582-b16e-4031-a69b-c0cf8ae908ad"
temas: []
---

# Criando módulo Nest para Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Sobre o registro de servicos no Nest.js](../m10-integracao-com-nest-js/f344-m10-a05-sobre-o-registro-de-servicos-no-nest-js.md) · [Integração do Nest.js com Sequelize](../m10-integracao-com-nest-js/f344-m10-a07-integracao-do-nest-js-com-sequelize.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuando a nossa saga aqui no nosso Codeflip, que faz de mim do catálogo, para a gente poder fazer a integração com os serviços, a primeira coisa que a gente tem que criar é um módulo. O módulo é uma estrutura no NestJS que permite que a gente agrupe coisas pré-relacionadas para poder disponibilizar um tipo de serviço na nossa aplicação. Então, a gente tem dentro de um módulo controladores que vão disponibilizar rotos que a gente vai poder acessar, serviços que vão poder fazer qualquer coisa, executar regras de negócio, e tudo isso é utilizado pelo restante da aplicação. Então, o módulo é uma maneira bem legal de a gente organizar o projeto porque nós permitimos agrupar essas coisas correlacionadas que vão poder ser reutilizadas.

**[00:48]** Eu posso pegar esse módulo e transportar ele para outra aplicação. Então, de fato, é aquela situação de a gente modularizar a nossa aplicação e essa ideia de módulos não é inovadora no Nest, ela é inovadora na comunidade Node, mas é uma ideia tirada lá do framework Angular, porque você vai construir lá o seu front-end, é sempre tudo em módulo, não tem como você fazer nada sem módulo. Então, bora para a gente poder criar aqui o nosso módulo de categorias. Então, a gente vai criar um módulo por entidade que a gente tem, porque vai agrupar ali o controlador, vai agrupar os casos de uso, repositório e etc. É uma boa maneira de a gente organizar. Então, nós podemos usar o CLI do Nest, ele vai ser o nosso melhor amigo, ele tem o comando nest-generate, que gera um monte de coisas.

**[01:41]** Se eu digitar somente nest, a gente consegue ver aqui trocentas coisas para poder criar. Tudo isso aqui que tem em generate, eu consigo criar. Eu consigo criar, subir e descer, eu consigo criar, subir apps dentro do nest, service, resource, resolver, provider, pipe, module, etc. Até uma biblioteca também para poder trabalhar com o monorepo, enfim. Então, a gente poderia fazer um de-module passando categorias ou apenas categorias. E aí, ele vai criar um módulo. Isso aqui já seria suficiente, e depois a gente teria que criar um controller dentro desse módulo. Aí, se eu chamei ele de categories, eu coloco categories barra category para ele poder criar o nome category.

**[02:34]** Aí, ele vai criar assim. Mas nós podemos usar um outro comando que é mais poderoso, e aí você escolhe o momento que você usar, que é o resource. O resource já cria um CRUD completo com uma série de arquivos ali e tende a te dar mais produtividade. Então, eu posso colocar resource mais um nome qualquer, ou simplesmente dar um enter que ele vai perguntar qual o recurso que você está criando. A gente vai trabalhar ali com REST no plural, então, categories. Qual o meio de transporte? Então, além do REST, temos GraphQL, Microservices, WebSockets. A gente vai selecionar REST API. E aí, se eu quero que ele crie todos os CRUDs lá dentro do nosso controller, eu quero que ele crie, porque aí a gente vai ter os métodos para a gente poder trabalhar.

**[03:23]** Pronto. Então, ele vai criar um controlador, um módulo, um serviço, dois DTOs, um para a gente poder modelar os dados do BORI que vai criar a categoria, e outro do BORI do update, e a entidade que eu posso fazer a integração aí, inclusive, se eu quiser, com o SQLite ou com outros ORMs. E ele vai gerar, então, aqui o nosso módulo e vai registrá-lo já de forma automática. Inclusive, eu vou passar aqui, ele se importa para cima. Vai registrar ele aqui dentro do nosso módulo raiz. Então, a gente vai formando ali a arquitetura modular. Temos o módulo raiz e os módulos filhos. Módulo filho que vai ter filho de filho, filho de filho e por aí vai.

**[04:12]** E aí, todos os módulos vão se conversando. Então, dentro desse módulo aqui, eu tenho um módulo com arroba no modular, com um controlador e com um serviço que o serviço vai equivaler ali à nossa camada de negócio. Dentro desse serviço aqui, a gente já vai ter todos os métodos ali para poder colocar as regras de negócio, poder criar, para poder pegar todos, pegar um, atualizar, remover, e os dois DTOs que eles são recebidos lá pelo controller e o controller repassa para cá. Controller repassa para o nosso serviço. Dentro do controller, já temos o arroba decorator com categórios.

**[04:57]** Então, eu tenho esse prefixo, barra categórios que vai servir para todas as nossas rotas. E cada rota que vai ser um decorator ligado com um método que vai ativar ali o verbo HTTP. Então, se eu fizer um barra post, vai acabar caindo nesse cara. E aí, eu já tenho decorator borre para poder pegar ali o borre da request. Aí, tem um find all para poder pegar tudo, fazendo ali o barra get. Ou se eu quiser pegar apenas uma categoria, eu passo ali o id, então, fica um parâmetro de rota que a gente pega com arroba para. Sempre a gente pega ele como string, então, tudo passando para o serviço. Já no patch, ele não usa o put, por padrão, ele usa o patch, mas o put está disponível, porque aí eu posso fazer a atualização parcial, aí eu passo ali o id, recebo esse id aqui e o borre dos dados que eu quero atualizar de forma parcial.

**[05:51]** E a exclusão com o delete passando também o id. A gente não vai ter serviço, então, a gente já tem os nossos casos de uso, isso aqui vai morrer, já vamos matar logo de cara. Aí, eu tenho que tirar ele dentro lá do meu módulo, especialmente o controller, e dentro do controller também, eu não tenho o serviço. A gente vai vir com os nossos casos de uso para cá. Então, os casos de uso separam as nossas regras aqui, cada caso de uso vai vir num método específico. A gente vai ver depois como que nós vamos receber esses casos de uso, beleza. A entidade cria vazia também, eu não quero.

**[06:43]** Os DTOs estão aí, depois nós vamos ver como que a gente vai integrar a questão do input dos casos de uso, tanto de criação de update e tal. Então, está aqui o nosso módulo. Ele só está dando um errinho por conta que a gente não está utilizando essas variáveis, mas agora, se a gente fizer um npm run startdevin, a gente vai ver aqui que ele identificou ali todas as rotas de categorias, isso que já serve para a gente poder... Ele vai mostrando... Então, se tiver muita coisa, ele vai mostrar um log verdinho muito grande. Então, com esse módulo, nós já... Conseguimos agora fazer a integração com o SQLite, registrar as outras coisas, a gente vai registrar os serviços no módulo, de categorias e não no módulo raiz, para poder ficar tudo agrupado aqui.

**[07:36]** E temos também que fazer a integração com o SQLite, mas uma lição importante dessa aula é justamente o de resourcing, que já cria ali os entry points para você, muito mais conveniente do que ficar fazendo na mão. Às vezes, você quer fazer na mão, aí você faz um de service para poder criar o serviço, um controller, lembrando que sempre que você tem um módulo ali já criado, você vai criar um serviço ou qualquer coisa, você vai sempre passar o nome do módulo barra o nome do que você está fazendo, o que você quer criar ali, para ele poder criar dentro do módulo, porque se você não fizer isso e passar apenas o nome, ele vai registrar dentro do módulo, e aí você vai ter que fazer a integração ele vai registrar na raiz, colocando no módulo raiz, ele vai criar a pasta também ali do que você está criando na raiz, e aí você vai ter que mover para o seu módulo, tirar daqui, mas são práticas comuns que acontecem com o NestJS.

**[08:44]** Então, pessoal, vamos seguir a nossa saga, é isso aí. E até a próxima.

---

← [Sobre o registro de servicos no Nest.js](../m10-integracao-com-nest-js/f344-m10-a05-sobre-o-registro-de-servicos-no-nest-js.md) · [Integração do Nest.js com Sequelize](../m10-integracao-com-nest-js/f344-m10-a07-integracao-do-nest-js-com-sequelize.md) →
