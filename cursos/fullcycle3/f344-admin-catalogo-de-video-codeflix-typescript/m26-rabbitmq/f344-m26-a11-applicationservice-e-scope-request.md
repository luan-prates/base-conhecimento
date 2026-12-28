---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 11
titulo: "ApplicationService e Scope Request"
duracao: "06:28"
status: transcrita
conteudo_id: 12184
video_id: "b13f4420-b823-4856-93a9-77cf1ac69999"
temas: []
---

# ApplicationService e Scope Request

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Corrigido erro de tipagem no evento de integração](../m26-rabbitmq/f344-m26-a10-corrigido-erro-de-tipagem-no-evento-de-integracao.md) · [Testes importantes para a publicação do evento de integração no RabbitMQ](../m26-rabbitmq/f344-m26-a12-testes-importantes-para-a-publicacao-do-evento-de.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuando essa saga aqui no nosso CodeFlip, faça de mim do catálogo. Nessa aula, eu quero falar novamente sobre aquela organização dos providers dos serviços do Nest, dado o escopo, os três tipos de escopos que nós podemos escolher. É um serviço, ele pode ser shared, request ou transient. E essa escolha, ela acaba afetando todo mundo que é dependente ali. Se você, por exemplo, coloca scope, request em um serviço, todo mundo que depende dele acaba se tornando scope, request também. Então, eu fiz uma modificação no application service que ele estava como scope, request explícito, e agora ele vai cair implícito justamente porque eu estava fazendo ali um teste com o Nest e ele não estava conseguindo entender um override provider que a gente já usou aqui no curso.

**[00:59]** Então, eu retirei essa configuração e eu quero reservar essa aula aqui para poder deixar claro também essa questão do scope, request. Então, vamos lá. Nós temos aqui o nosso use case módulo com o application service que estava com o scope, request. Agora, ele está sem o scope, request. Mas a questão é que o unit of work que está declarado lá no módulo database, ele é scope, request. Então, como o application service depende dele, ele acaba se tornando scope, request também. Isso significa que toda vez que ele for chamado ali no scope de uma requisição, vai ser gerada também uma instância do application service.

**[01:48]** Então, a gente não precisa colocar essa... flag aqui, que ele vai se comportar, mas também o que estava acontecendo. Na próxima aula, eu vou mostrar aqui um teste que eu fiz para mostrar um teste bem mais complexo envolvendo os eventos. Eu fiz aqui uma configuração, foi nesse aqui... Ah, não, esse aqui é do evento, é do vídeo módulo. É esse aqui. Como é scope, request, eu tenho que fazer aquele override provider que a gente já aprendeu.

**[02:35]** Então, na hora que eu estava fazendo esse... override provider, estando ele lá com o scope, request, ele não estava conseguindo lidar, provavelmente, com um bug aqui da versão. Então, quando tem dois encadeados, ele não está conseguindo fazer esse entendimento ali para que a gente faça esse override. Eu estava pegando um caso de uso aqui, ele estava vindo lá do contenidor de serviços como nulo. Então, nós temos essa consequência. Eu consigo ver essa consequência muito bem fazendo o seguinte. Chego no application service e aqui no construtor, eu posso colocar um console.log, veio aqui, porque sempre ele vai criar uma nova instância para cada requisição.

**[03:29]** Então, olha só, pegando o API HTTP, eu já tenho o vídeo aqui, provavelmente, não tem? Então, ao fazer aqui a request, para poder fazer o upload, por exemplo, que tem lá o application service, a gente vai ver que ele veio aqui. Se eu faço uma nova requisição, ele vai mostrar, veio aqui de novo. Isso significa que ele está forçando a criação de um application service por request, consequência do unit of work aqui. Então, todo mundo que vai depender... Se eu tenho alguém que depende do application service, esse também acaba virando scope request.

**[04:16]** É assim que se desencadeia quando eu tenho esse tipo de situação. Então, eu queria mostrar isso aqui para que ficasse claro que o comportamento continua a mesma coisa e que... Quais as consequências de fazer isso, para deixar bem claro mesmo que é importante a gente ter o scope request, porque muitas vezes eu posso ter um serviço delimitado com o scope request com uma malha de outras dependências. Então, toda essa galera vai ser instanciada toda vez que tiver uma nova requisição com o Nest. E dependendo dessa malha de dependências, dependendo do número de requisições que a gente tiver, o scope request é legal, porque eu tenho isolamento dos serviços, mas a desvantagem é se eu tiver algo muito grande que vai precisar de muita carga para poder ser instanciado.

**[05:15]** Então, pode-se utilizar muita memória e a gente vai consumindo recursos ali até mesmo a aplicação não conseguir lidar com as múltiplas requisições. Então, esse recurso aqui é tanto o request quanto o transient. Os dois têm que ser usados com muito discernimento, sabendo de fato o que você está fazendo. Muitas vezes você acaba utilizando o request ou o transient e dado o profiling que você faz ali na aplicação, você entende que tem que fazer outras mudanças e isso é absolutamente normal também. Mas é sempre interessante observar o que está acontecendo na aplicação e inclusive hoje em dia a gente tem a ferramenta do Nest DevTools, dê uma olhada lá na documentação, que te ajuda também a ter essas visões, mas tem outras ferramentas também que a comunidade criou, outras ferramentas criadas pela comunidade que ajudam a verificar e analisar ali a sua aplicação.

**[06:24]** Maravilha, pessoal. Então, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Corrigido erro de tipagem no evento de integração](../m26-rabbitmq/f344-m26-a10-corrigido-erro-de-tipagem-no-evento-de-integracao.md) · [Testes importantes para a publicação do evento de integração no RabbitMQ](../m26-rabbitmq/f344-m26-a12-testes-importantes-para-a-publicacao-do-evento-de.md) →
