---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 3
titulo: "Criando a operação de criar categoria"
duracao: "11:30"
status: transcrita
conteudo_id: 11725
video_id: "60e6e0c0-ccde-44c2-807c-a8c306d5d9eb"
temas: []
---

# Criando a operação de criar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Usando providers no controller de Categoria](../m11-api-rest-de-categoria/f344-m11-a02-usando-providers-no-controller-de-categoria.md) · [Criando camada de apresentação do resultado dos casos de uso](../m11-api-rest-de-categoria/f344-m11-a04-criando-camada-de-apresentacao-do-resultado-dos.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuando essa saga aqui do nosso CodeFlip, nós estamos indo no catálogo. Agora, vamos começar a brincadeira para valer ali no controller. Nós vamos criar as lógicas dentro do controller. Claro que o controller, em si, não vai ter a lógica. A lógica está toda dentro do caso de uso para frente, mas nós temos que pegar os serviços que já estão injetados no nosso controller e terminar de fazer a ligação para poder formar a nossa API REST. Fez ali a ligação com os casos de uso, a nossa API REST está pronta. Como diria o outro, só falta testar. Então, vamos aqui para o VS Code. Eu quero começar com o caso de uso de criação que vai ficar ligado com o create. Então, a gente sabe que vai usar o create use case que está aqui em cima, .execute.

**[00:52]** Logo aqui, de cara, nós temos que pensar em passar aquele input. Nós recebemos aqui um create category input, mas nós estamos recebendo um Boring, é o corpo da requisição já totalmente formatado para um objeto JavaScript, com um tipo create category DTO, que é algo que o Nest já gera, esse formato de objeto de transferência de dados, data transfer object, que está vazio no momento, que eu não posso passar aqui para o .execute, mas ele vai falar que não é do mesmo tipo. Ele vai falar que a gente está faltando ali a propriedade, pelo menos o name, que é o description e o execute, não é obrigatório.

**[01:38]** Aqui a gente tem algumas questões a pensar de como nós vamos resolver isso, porque primeiro, nós recebemos esse DTO, eu poderia muito bem colocar aqui o nome, que é string, a descrição, que é string também, a gente pode até colocar que ela pode ser nula, e o execute. Esses dois não são obrigatórios, a gente está trabalhando dessa forma, então eu posso falar que eles são facultativos aqui com a interrogação. Agora, a gente vai ter algum erro? Não, não temos nenhum erro, mas a gente está passando os dados para o useCase sem validar, que é o intuito da gente ter gerado aquele category, ou melhor, aquele createCategoryInput, é justamente trabalhar aqui com a validação de dados.

**[02:34]** Agora, todo arquivo vai ficar tentando conversar por apóstrofe. A gente não está validando os dados. E como nós estamos trabalhando com o mesmo validador que o Nest usa para poder validar os dados de uma request, a gente pode aproveitar já direto esse tipo aqui como o Bory. Então, olha só o que a gente vai fazer. Aqui eu vou passar o createCategoryInput. Ele já vai saber fazer a hidratação aqui, ele vai jogar todas as propriedades, inclusive um detalhe importante, ele não vai usar o construtor, mas o construtor está aqui por conveniência para poder ficar fácil de a gente gerar essa instância. Aqui, por padrão, ele não vai fazer nenhuma validação, porque a gente não colocou nada.

**[03:25]** Eu poderia usar o usePipe, o usePipes, na verdade, do Nest, com o newValidationPipe, para poder informar aqui para ele, para ele poder fazer essa validação. Então, isso aqui forçaria a validação somente deste método. Mas vamos pensar de um modo geral, que a gente vai querer sempre que as nossas requests sejam validadas. Eu quero que esse comportamento fique padrão para toda a minha aplicação. Então, nós vamos chegar lá no main da aplicação. Aqui eu vou passar o useGlobalPipes, porque é global, e passar o mesmo newValidationPipe.

**[04:17]** Posso passar vários aqui, colocando vírgula. Se eu quiser colocar outros aqui, eu passo mais um new. Mas uma outra coisa que eu quero falar aqui é que o erro, quando ele identificar um problema de validação, que ele retorne um 422, porque quando ele acaba gerando um erro, ele gera com um 400, que é um bad request, que é um erro do usuário que está passando as informações, que não está errado. Mas o 422 acaba sendo melhor ainda do que o próprio 400, melhorando mais a semântica da nossa API. Então, ele já vai criar e já vai fazer a validação. Então, olha só, se o caso de uso receber isso aqui, já vai estar validado.

**[05:06]** Então, isso é muito bom. Aí você pode falar assim, poxa, mas isso aí você já fez adequado por causa que o Nestle utiliza o Class Validator? Claro que se eu estivesse utilizando aqui como framework para poder gerar toda a questão do REST para mim como um express da vida, a gente teria lá a nossa rota dando como exemplo um app.post barra categories. Eu teria que gerar esse input passando os dados da minha requisição. Então, faria um new category melhor. Create category input passando aqui o request bar. E aqui eu já faria essa validação.

**[05:54]** A gente já usaria... A gente não tem lá o create category. Na verdade, é o contrário que a gente fez. Eu não tenho aqui o método validate que eu passo o próprio input e daqui para frente eu escolho como que eu vou tratar esse erro. A questão é que o ValidationPipe já vai fazer isso para mim. Ele vai ajudar, quando ele vê que tem uma classe ligada com o Bory, ele vai hidratar e já tentar aplicar a validação com o Class Validator. No outro framework que eu mantei isso, eu teria essa situação aqui. Mas olha só, toda a minha aplicação que é o meu caso de uso ali com as entidades, já está me dando as ferramentas para poder lidar com essa validação de dados.

**[06:44]** Então, vamos voltar para cá. Aqui nós vamos fazer esse processamento e aí eu tenho que pensar agora no resultado, como que eu vou lidar aqui com o retorno. Eu poderia fazer um retorno diretamente no meu output. Esse Category Output estaria sendo retornado direto? Sim. Inclusive tem empresas, desenvolvedores e autores que vão falar que sim. Mas a gente vai trabalhar aqui explicitamente com as camadas da Clean Architecture justamente para poder separar a saída do caso de uso com a necessidade de aplicação de transformação para poder criar uma camada de apresentação justamente para poder desvincular a saída do caso de uso da necessidade do que tem que ser apresentado para o usuário apesar dessa necessidade ser idêntica.

**[07:41]** Mas o uso dessa camada é inteiramente caputativa. Mas uma questão que o Uncle Bob fala sobre isso é que se você retorna diretamente o seu output, então qualquer necessidade de apresentação para o usuário vai envolver uma mudança direta na estrutura do seu caso de uso que é o que ele está retornando. Então, fazendo essa desvinculação, a gente separa essas camadas do que é necessidade de apresentação para o usuário do que o caso de uso retorna. Mas no ambiente que você quer simplificar, o meu Category Output é a mesma coisa do que o usuário precisa? Não vejo problema nenhum em você retornar ele diretamente. Então, esse ponto tem que ter uma simplicidade. Então, esse ponto tem que ficar bem claro.

**[08:28]** A gente tem que lidar com essas metodologias de desenvolvimento de uma forma bem madura, que eu não preciso necessariamente usar tudo à risca. Às vezes, você usar tudo à risca pode mais é complicar o seu projeto tendo em vista que o que você está fazendo é mais simples. Maravilha, pessoal! Então, feito isso aqui, a gente já entendeu o caso que a gente está colocando justamente esse camaradinha aqui para poder fazer a criação. Inclusive, se eu quiser trabalhar com o conceito de DTO aqui, se eu quiser, às vezes, trabalhar com esse camaradinha aqui, eu posso fazer com que ele estenda de Create Category Input.

**[09:25]** E aqui eu passo o Create Category DTO. Eu posso fazer isso também sem nenhum problema num cenário em que, às vezes, eu quero agregar outras validações aqui. Eu tenho outros dados também que vão ser recebidos, que eu vou fazer alguma coisa. Eu poderia fazer isso também, mas eu vou tirar isso daqui. Inclusive, até para ficar melhor, a gente poderia deixar como exemplo. Eu não quero deixar nada confuso aqui.

**[10:12]** Se eu deixar aqui dessa forma, a gente vai estar passando o tipo do input, ou melhor, do tipo do DTO aqui para dentro. Eu não deixo problema dessa forma também, porque a gente vai acabar usando uma forma assim para o update. Então, eu vou acabar deixando dessa forma. Mas tanto faz aqui passar o input ou o DTO, que é um objeto que vai ser a mesma coisa. Mas a gente tem que entender também outro cenário, que às vezes a minha necessidade do que eu quero validar na minha requisição é diferente do que eu quero passar para o meu input. Então, muitas vezes, a gente pode também ter um DTO que valida algumas informações e deixar os outros dados para serem validados pelo input do use case também.

**[11:07]** A gente vai ver como ter esses dois tipos de validações aqui. A gente vai ter uma validação específica aqui e essa validação do input, mesmo assim, utilizando a estrutura do NASH para ele poder retornar o 4.2.2, como a gente está acostumado, que ele vai se realizar bonitinho ali com o caso ali dentro todos os dias. Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Usando providers no controller de Categoria](../m11-api-rest-de-categoria/f344-m11-a02-usando-providers-no-controller-de-categoria.md) · [Criando camada de apresentação do resultado dos casos de uso](../m11-api-rest-de-categoria/f344-m11-a04-criando-camada-de-apresentacao-do-resultado-dos.md) →
