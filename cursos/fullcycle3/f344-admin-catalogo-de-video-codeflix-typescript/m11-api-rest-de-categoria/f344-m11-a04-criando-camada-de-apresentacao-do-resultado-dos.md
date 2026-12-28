---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 4
titulo: "Criando camada de apresentação do resultado dos casos de uso"
duracao: "10:56"
status: transcrita
conteudo_id: 11726
video_id: "fc1fc9c7-0fec-4600-a00a-35aeb2e9538c"
temas: []
---

# Criando camada de apresentação do resultado dos casos de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando a operação de criar categoria](../m11-api-rest-de-categoria/f344-m11-a03-criando-a-operacao-de-criar-categoria.md) · [Criando a operação de atualizar uma categoria](../m11-api-rest-de-categoria/f344-m11-a05-criando-a-operacao-de-atualizar-uma-categoria.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos essa saga aqui no nosso CodeFix, falta de mim do catálogo. Agora vamos falar, na verdade, vamos não só falar, como implementar também na aula, daquela necessidade com a qual o Bob fala na Clean Architecture, de uma camada de apresentação para o usuário e do que o caso de uso retorna como resultado. Porque essas necessidades, elas tendem a ser divergentes. Porque imagina só, a gente tem ali o REST no momento, que vai retornar os dados como um JSON, mas eu posso ter um GraphQL e o resultado do meu caso de uso, do que eu estou usando ali na minha aplicação, é a mesma coisa, mas a necessidade, como o usuário precisa daquela informação, é diferente.

**[00:45]** Às vezes eu estou trabalhando diretamente com HTML. Então, separar o resultado de um caso de uso do que o usuário precisa ver, é importante para desvincular isso. Então, a gente vai fazer uma implementação aqui nessa aula, a gente vai criar aqui um categories.presenter.ts e aqui eu quero levantar uma bola para uma biblioteca que a gente instalou lá atrás, que é o Class Transformer, que ela está aqui presente ou não está presente ainda. O Class Transformer a gente não instalou, achei que a gente tinha instalado. A não ser que eu não joguei ela para cá, eu quero só confirmar isso.

**[01:34]** A gente não instalou essa lib. É dos mesmos criadores do Class Validator, mas ela serve para a gente poder trabalhar com a serialização, que é o ato de a gente pegar esse objeto e sair com o JSON, ou pegar um JSON e criar o objeto que é de serialização. Então, a gente está sempre convertendo para String, da String convertendo para um objeto. O Class Transformer também é a mesma coisa do Class Validator na questão de utilizar os decorators. A gente consegue usar decorators nas variáveis para poder omitir, para poder concatenar, fazer um processamento personalizado, algum tipo de transformação. Mas o nosso presenter aqui, como ele não é uma classe que às vezes está misturando com o próprio modelo do banco de dados, que a gente já adiantaria isso, vai ser uma classe pura, nós não vamos ter o uso muito massivo do Class Transformer, mas sempre lembre-se dele, porque ele pode ajudar a fazer uma transformação melhor dos dados.

**[02:36]** Então, aqui eu vou expor um category Presenter, que vai servir basicamente para todos os métodos, porque a gente não vai ter necessidade diferente. Se tiver necessidade diferente, a gente cria um Presenter para cada tipo de método. Então, aqui a gente vai colocar, vou ter uma String, vou ter um nome, a descrição, que vai ser uma String ou Null, que todos os campos vão estar presentes, mesmo que seja Null ali. A gente vai passar o valor e o createdAt, que vai ser uma data. São esses dados aqui. E aí, no construtor, eu posso receber aqui as propriedades de um output do caso de uso. A gente não está usando todos os outputs. Até o de listagem, que tem a questão de paginação, não está envolvendo lá com o category Output.

**[03:25]** Então, a gente importa ele aqui. E para cada propriedade, a gente vai fazer thisId é igual a output.id. Aí, fazendo para os campos a mesma coisa. Beleza. Aí, eu posso imaginar aqui uma seguinte situação. Na hora que eu quero converter a minha data, eu tenho esse objeto aqui. Como que eu quero converter para ser retornado em uma resposta HTTP? Nós podemos usar o class Transformer com o Transformer. Então, aqui eu vou instalar o class Transformer. Ele tem esse Transformer. Então, aqui eu vou passar esse decorator em cima.

**[04:13]** E aí, eu vou falar aqui o valor. Vai ser... Eu não importei o Transformer, né? Aqui, pronto. Então, eu vou pegar aqui o valor. E aqui eu tenho que colocar, para poder pegar o valor exatamente do campo, a gente coloca ainda um objeto. Falando que... Se eu passar... Tem que passar uma tipagem aqui, né? Posso falar que esse value aqui vai ser uma data. Aí, se eu concatenar, acho que vai ficar bacana.

**[05:00]** Então, a gente pega o valor dessa forma aqui. E aí, a gente faz um isoString. Caso a gente tiver esquecido alguma coisa no teste, que a gente vai fazer essa validação. Então, na hora que ele for fazer essa realização, que a gente vai, de fato, fazer essa transformação. Então, toda vez eu passo o output para ele, ele vai fazer a geração desse objeto para mim. Então, olha só, a gente vai chegar aqui. Vou falar assim, ó, recebo o output. E aqui, eu vou precisar fazer... E aqui, eu vou precisar fazer o uso do awaitAsync para fazer um newCategoryPresenter.

**[05:53]** Pronto. Então, está aqui a nossa dinâmica de trabalhar com os casos de uso. Tudo vai ser dessa forma, mas como isso aqui vai ser repetitivo, a gente poderia colocar aqui um método, sei lá, estático, um serializing, que eu recebo sempre um output que é do tipo categoryOutput, que devolve justamente o newPresenter recebendo o output. Então, aqui eu posso utilizar o categoriesController.serialize. E aí, vai ficar mais simples para os outros métodos também. Então, isso aqui é muito legal o entendimento, né?

**[06:40]** Daqui a pouco, se eu tiver um GraphQL, o output é o mesmo, mas eu teria um outro apresentador aqui para poder fazer a serialização desses dados. A gente vai testar tudo isso aqui ainda, vai ter testes unitários. A gente vai fazer isso bem com calma. Mas aqui a gente fecha o cerco. Então, para todos os outros métodos, a gente sempre vai fazer uma execução, pega o output aqui e chama o nosso apresentador. Quando tiver o caso que recebe aqui o boring, nós vamos usar lá o input do useCase para já trazer isso também aqui para validação. Então, aqui eu acho que antes da gente implementar, você já tem uma ideia do que vai acontecer com os outros métodos. Então, pessoal, o que está faltando aqui, na verdade, que eu não posso esquecer, é que isso aqui, se eu fizer isso, o Class Transformer não vai ser executado por padrão, ele vai apenas pegar as informações como elas estão descartando aqui o decorator, ele vai retornar isso lá.

**[07:46]** A gente quer que o Class Transformer tenha atividade. Eu poderia fazer aqui a chamada dele diretamente, mas o Nest é integrado com ele. Então, a gente vai fazer o seguinte, lá no app, lembra lá do useGlobalPipes? Aqui a gente vai fazer um outro uso. Nós vamos fazer o uso de um interceptor e useGlobalInterceptors. A gente poderia passar isso diretamente no método, mas eu posso passar aqui um ClassSerializerInterceptor passando um app.getReflector. Eu vou explicar o que significa isso que a gente está fazendo aqui. Então, eu preciso passar uma instância desse cara e o Reflector, eu importei.

**[08:38]** Do Nest aí é score, aqui é get, né? Não sei porque ele pegou e ficou grande. O interceptor se composta como se fosse um middler. Ele é bem parecido com um middler, só que ele é mais poderoso. Ele fica ali no processo entre o controller, entre a requisição que está sendo recebida e a resposta. Então, eu posso interceptar a requisição e fazer uma mudança nela, fazer alguma pré-validação. E na hora que vai ser emitida a resposta, eu posso capturar aquela resposta e fazer alguma coisa. Então, o que vai acontecer com esse interceptor, que eu poderia ter também aqui um UserInterceptor, interceptors mais locais, mas esse comportamento a gente quer que seja padrão, ele vai olhar...

**[09:26]** Opa, espera aí. Na verdade, ele não vai olhar. Ele vai tentar aplicar o ClassTransformer em tudo. A gente tem, por exemplo, o método aqui que ele vai aplicar no final das contas, é o InstanceToPlane. A gente passa aqui uma instância de um objeto qualquer, que tem lá os decorators, o ClassTransformer, esse aqui é o método do ClassTransformer para poder gerar o nosso JSON. Ele tem um método também que faz o processo reverso. Então, o que ele vai fazer aqui é aplicar sempre, de forma global, objetos que não tenha decorators nem nada, não vai ter nenhuma mudança, não tem incidência, não tem nenhum efeito colateral. E esse AppGetFlector aqui é justamente porque ele vai precisar que ele trabalhe por detrás com ReflectionMetadata para poder lidar com a captura dos decorators, para ele poder saber, de fato, quais são as variáveis que estão com os decorators, qual decorator que é, e ele vai lá e faz as execuções do que é necessário.

**[10:27]** A gente pode ter aqui uma serialização bem mais complexa. A gente vai ter depois com as outras entidades. Então, ele vai encontrar que esse Transformer... Opa, tem um Transformer. Então, ele não vai deixar o Date ali para poder fazer a conversão direta. Ele vai aplicar o formato ISO, que é o formato que o nosso front-end vai necessitar. Então, isso aqui já fecha o nosso arco. Vamos continuar essa saga. É isso aí. E até a próxima.

---

← [Criando a operação de criar categoria](../m11-api-rest-de-categoria/f344-m11-a03-criando-a-operacao-de-criar-categoria.md) · [Criando a operação de atualizar uma categoria](../m11-api-rest-de-categoria/f344-m11-a05-criando-a-operacao-de-atualizar-uma-categoria.md) →
