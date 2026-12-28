---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Kafka e Kafka Connect na prática"
aula: 10
titulo: "Testes de unidade no consumidor de categoria"
duracao: "10:44"
status: transcrita
conteudo_id: 15063
video_id: "caf1f57b-087f-4f16-82cc-8a99e6706314"
temas: []
---

# Testes de unidade no consumidor de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Kafka e Kafka Connect na prática](f345-m11-kafka-e-kafka-connect-na-pratica.md)

← [Dinamizando registro de eventos no Nest.js](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a09-dinamizando-registro-de-eventos-no-nest-js.md) · [Reflexão sobre a abrangência dos testes](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a11-reflexao-sobre-a-abrangencia-dos-testes.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Conte na nossa saga aqui na nossa API do catálogo. Agora vamos trabalhar com alguns testes para que a gente veja como que vai funcionar essa questão toda de testar ali o consumidor. A gente vai fazer os testes de unidade que nesse estágio aqui do curso não é algo que é complicado para a gente poder fazer. A novidade que vai ter de fato vai vai ser os testes de integração. Então, bora aqui para a nossa aplicação. Eu já adicionei aqui alguns testes. Nessa aula, nós vamos ver apenas o teste de unidade, que é exatamente esse aqui que eu estou marcado. Eu vou até jogar ele aqui para a tela toda. Então, o meu objetivo aqui não é usar Kafka, não é usar Elasticsearch nesse teste, mas a gente pode montar aqui um módulo do Nest para poder pegar tudo como um serviço e fazer as chamadas conforme a gente precisa.

**[01:00]** Então, eu vou criar um módulo passando o consumidor ali como controller, e as dependências desse consumer são os dois casos de uso, obviamente. Eu não tenho mais nenhuma outra dependência direta dele. As únicas duas dependências são essas aqui. são essas aqui. Tá, então no caso dos dois casos de uso, a gente faz um override provider passando um mock para as funções execute dos dois. E aí a gente captura os dois valores. Então, eu adicionei aqui alguns testes para poder avaliar algumas coisas, por exemplo quando eu chamar o método handle ali diretamente passando uma mensagem com a operação de read, então não tem nada acontecendo, mas posso fazer um spy no logger.

**[01:57]** E aí eu vejo se ele aparece a mensagem ali discarding read operation, né? Quando eu chamar a função ali do execute do save, né? Passando os dados de criação ou de update, então aqui a gente vai ter um arrange lá com o test each, então aqui embaixo passo aqui a que depois a gente consegue ver se eu quiser usar aquela extensão do OctaGest aqui, enfim. Aí nós vamos sempre passar as mensagens, né?

**[02:43]** sempre passar as mensagens, né? Então eu tenho aqui a operação que eu estou passando, o before sempre vai ser no e as informações repetidas que servem apenas para poder mudar, eu quero mudar uma informação específica, só não preciso ficar passando todas. Então a gente vai fazendo ali as variações,ções passando o isActive igual a zero passando todo tipo de informação para ver o que acontece é aqui que a gente deve fazer esse tipo de teste porque é um teste muito barato de se fazer então principalmente para essas questões de números booleanos a gente deve passar as informações mais variadas possíveis, então a gente vai fazer aqui um spy no método de execute, para que a gente depois possa verificar qual a informação que está caindo ali.

**[03:48]** Então, eu passo a mensagem que veio aqui do nosso Arrange, e aí eu vejo se é igual a categoria, o name, a description. Agora, para o caso do isActive, como a gente está fazendo ali uma variação, como a gente está fazendo ali uma variação, então se foi passado lá um true ou for true, ou for igual a 1 como número, ou for igual a 1 como string, então sempre aqui vai ser true, aqui é apenas para poder facilitar, e eu coloquei essa mensagenzinha aqui porque o isactive lá ele está rastreando ele como boolean, então estou fazendo o force para poder fazer esse teste, obviamente pessoal a princípio, a gente não por causa do schema registry o schema registry ele estando certo, o isactive ele vai sempre vai ser um boolean mas lembre-se que a gente está recebendo as informações de uma outra aplicação, a gente não deve confiar totalmente nesses dados, né e aí a gente vai fazendo para os outros também, aqui para o caso da exclusão passa ali os dados, passa o CategoryId no Before, ele tem que ser passado exatamente dessa forma ali para o método do Spy, e aí tem as validações que na verdade é o que vai ser o mais importante aqui, porque nós vamos ter dados inválidos de tudo é jeito. Então, olha só, na hora de fazer a criação e o update, eu estou passando o after

**[05:31]** como null, o after como objeto vazio, aí depois eu passo como o category de não sendo um UID, aí ele tem que retornar justamente o erro, então eu tenho a mensagem e os erros esperados. aí ele tem que retornar justamente o erro, então eu tenho a mensagem e os erros esperados. Então a gente vai ter um teste it, eu passo ali a chamada e obviamente isso aqui vai lançar a exceção. Então a primeira coisa, eu vejo se ele é um unprocessable entity exception, porque quando ele for lançar esse erro aqui, a gente tá olhando esse erro porque o do payload dá até pra poder forçar, mas aqui não vai ser o momento num teste integrado que a gente forçaria um consumidor, daria pra poder testar isso aqui. A gente está testando exatamente isso aqui.

**[06:25]** Então, ele vai lançar o Unprocessable Entity Exception, a gente vai ver ali seu status 422, né, que é a informação que está dentro da exceção, não estou trabalhando com HTTP, e depois a gente espera que a mensagem tenha os erros que foram passados aqui. Então, isso também é muito importante para que a gente já certifique-se que as validações estão funcionando como um form esperado. Agora, aqui tem um detalhe em relação ao after, porque o after estou passando ele como nu e como vazio aqui olhando pro tipo que nós recebemos aqui, esse cdc payload.dto receber aqui um after NULL ou um objeto está dentro do que é válido é está dentro do que é válido.

**[07:31]** A gente até poderia criar algo aqui para melhorar um pouco mais, seria uma melhoria, um tipo de decorator one-off. Poderia colocar esse one-off em algum dos dois, falando, ah eu tenho que ter o after ou o before porque no final das contas a gente está colocando aqui que os dois eles podem ser nus, mas ao mesmo tempo eles não podem, ou tem que ter o after ou tem que ter o before, a regra é essa e a gente não tem essa validação então poder criar um decorator personalizado, a gente já viu isso no curso anterior seria legal aqui também para poder melhorar mais esse cenário, mas como eu posso receber ali no momento um objeto vazio, então eu fiz uma mudança aqui no input before validate, antes da gente passar aqui para esse validation pipe, porque naquele teste ali, se eu passo no aqui, estou tentando acessar cada informação, ele vai lançar lá que eu não consigo acessar uma informação de no ou de undefined, né? Então eu acrescentei o optional chain aqui do javascript de NULL ou de UNDEFINED. Então eu acrescentei o OPTIONAL CHAIN aqui do JavaScript para justamente eu conseguir acessar a informação.

**[08:52]** Obviamente aqui seria UNDEFINED aqui, UNDEFINED aqui, UNDEFINED aqui, na hora que passar para a validação, ele vai acabar tendo um erro. Então o OPTIONAL CHAIN acaba nos ajudando a evitar problemas. Eu adicionei também aqui no Before. Então, se eu não receber o Category ID, ele vai acabar passando Defined. E o meu caso de uso vai ser responsável por fazer as suas próprias validações também. No caso aqui da exclusão, ele vai falar lá que não existe, enfim. Então, essa mudança aqui, ela é necessária. Então, um teste desse, a gente poderia testar mais coisas. É muito importante que esse teste seja muito bem feito. Veja a responsabilidade, você está recebendo as informações ali de um consumidor.

**[09:39]** É um teste muito barato. Você pode criar várias coisas aqui, que isso aqui é executado num tapa. Show de bola. Então, esse teste já está feito aqui. Eu vou até rodar ele só para a gente poder garantir que está tudo ok. Então, está vendo a parte lá do it, que ele vai colocar a mensagem. Eu não acrescentei nenhuma mensagem específica. Esses são vários testes. No final das contas, aí gastou nem um segundo pra poder rodar tudo isso aqui, né? Tudo é muito rápido. E ainda montando ali um pouquinho da estrutura do próprio Nest. Show de bola! Agora, na próxima aula, nós vamos ir para a parte de teste de integração com a questão do Kafka.

**[10:28]** Aí são testes bem mais pesados, vão usar teste container, a gente vai conversar muito sobre também estratégias de como a gente poderia testar esse consumidor. Então pessoal, vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Dinamizando registro de eventos no Nest.js](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a09-dinamizando-registro-de-eventos-no-nest-js.md) · [Reflexão sobre a abrangência dos testes](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a11-reflexao-sobre-a-abrangencia-dos-testes.md) →
