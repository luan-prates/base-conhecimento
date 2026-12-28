---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 15
titulo: "Criando interceptor para envolver os dados da API"
duracao: "13:07"
status: transcrita
conteudo_id: 11755
video_id: "a28504bb-f250-43c7-9766-31b0988ba68a"
temas: []
---

# Criando interceptor para envolver os dados da API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Rodando API em dev e ativando env de dev](../m11-api-rest-de-categoria/f344-m11-a14-rodando-api-em-dev-e-ativando-env-de-dev.md) · [Sobre tratamento de erros na API](../m11-api-rest-de-categoria/f344-m11-a16-sobre-tratamento-de-erros-na-api.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuamos a acessar aqui nosso CodeFlix, nosso admin do catálogo. Na última aula, a gente viu a necessidade de organizar melhor o nosso contrato de resposta da API, que nós precisamos colocar o data nos outros endpoints. No list já está tudo certinho, que a gente configurou ali um presenter para isso, mas eu não quero que os outros presenters fiquem ligados. A gente até poderia criar uma abstração, mas eu quero inserir aqui um conceito que é muito útil no NestJS, e você precisa aprendê-lo, porque você vai ter certas necessidades na hora de transformar uma requisição, ou transformar uma resposta, e você precisa saber como trabalhar com isso no Nest. Então, para que a gente possa organizar muito bem isso, nós vamos trabalhar com os interceptors.

**[00:49]** Eu quero levantar aqui a documentação do Nest, só para poder deixar como referência. O interceptor, fazendo a comparação com os middlewares, que a gente sabe muito bem lá no ExpressJS, eles têm um comportamento parecido, exceto que o interceptor tem mais poder, porque ele pode lidar com estruturas que não são necessariamente um HTTP. O middleware é focado ali exatamente para requisição e resposta. Já o interceptor pode trabalhar entre outros contextos, você está se comunicando com a mensageiria, tem um outro meio de comunicação, ele consegue interceptar no começo e no final, você consegue fazer transformações ali. Então, aqui é um bom lugar para a gente poder trabalhar.

**[01:34]** Vamos aqui para a nossa aplicação. Vou parar aqui o meu servidor. A gente já tem um shared module. Aí, eu vou criar ali dentro, vamos fazer aqui, pode entrar o nest-module, shared-module, acho que o command-line do Nest, vamos ver como ele vai se comportar aqui. Vamos fazer um nest-generate-interceptor. Vou chamar ele de whopper-data. Pronto. Porém, eu quero criar ele dentro de uma pastinha de interceptors, e mover essa pasta para lá.

**[02:34]** Beleza. Agora, vamos trabalhar aqui o nosso interceptor. Então, todo interceptor, ele vai ser uma classe que estende, ou melhor, que implementa essa interface, que vai exigir que a gente tenha um método interceptor. Ele vai receber aqui duas coisas, o contexto e o next. Isso aqui é muito parecido com o midor. O contexto é qual o contexto da execução, que você tem, é um HTTP que está vindo, é outro protocolo, então a gente consegue acessar esse meio, acessar os dados daquele meio, e o next vai ser essa funçãozinha aqui, que vai criar um streaming para poder transformar a resposta no final das contas.

**[03:23]** E aqui ele faz esse next handle, justamente para poder formularizar, formular, na verdade, a resposta que tem que ser feita. Então, isso aqui, na verdade, é um observable. O observable faz parte de uma lib, que eu gosto muito, que é o React-VX. Essa lib, inclusive, ela tem para várias linguagens de programação, tem para PHP, para Java, para C Sharp, para Go. Ela lida com o fluxo de eventos, ela lida de forma reativa. E aqui no JavaScript, ela é uma camada em cima da promessa. Então, ela vai adicionar uma série de recursos ali em cima das promessas JavaScript.

**[04:10]** E aqui a gente retorna isso, e eu posso falar para ele assim, eu vou acrescentar aqui no decorrer desse fluxo, um pipe que vai ser uma operação nesse fluxo que vai ser processado. Então, eu vou usar o operador map, vou fazer a analogia, aquele map, não temos lá o map do array, que a gente faz a transformação de cada item. Então, aqui eu quero pegar o boring, aqui eu consigo exatamente extrair o boring que vai ser processado. E aqui nós vamos fazer um retorno. Vamos considerar assim, se eu não tiver o boring, ou se eu tiver mera dentro do boring.

**[05:05]** Então, eu vou retornar esse boring, eu não posso interferir em outros controllers que possam querer retornar algumas outras coisas. Então, se eu não tenho o boring, se eu tenho mera lá, eu sei que é a listagem. Agora, para os outros casos, a gente vai forçar um data passando o boring. Então, aqui a gente está fazendo o nosso whopper, e aí fecha com essa chavezinha aqui. Então, eu posso ter outros interceptos nesse contexto sendo executados, esse aqui vai interceptar lá no final. Eu posso também pegar uma requisição que está chegando lá para os controllers e fazer uma pré-validação, verificar até a autenticação, que não seria o lugar adequado, mas eu consigo fazer. Agora, com isso feito, a gente vai chegar aqui no main, e a gente vai colocar isso global, porque o intercepto pode ser usado localmente no controller, mas vai ser um interceptor global, a gente simplesmente passa aqui esse interceptor fazendo um new whopper data interceptor.

**[06:12]** Apesar dele estar utilizando um injectable aqui, eu poderia receber um serviço do Nest no construtor, aí eu tenho que registrar ele em algum módulo. Mas, como não, é só passar ali um new e a gente já vai ser mais do que feliz. A gente já vai ver isso aqui funcionando, eu posso testar com a minha própria API, vamos fazer aqui um npm run start dev, a gente já vai ver aqui, vou fazer o post, já adicionou o data ali. Então, veja, eu não fiz uma transformação no controller, eu preservei aqueles presentes lá básicos para não ficar fazendo confusão na minha aplicação.

**[07:02]** Agora, em questão de teste, o que a gente poderia fazer aqui, vamos criar uma variável interceptor, vai ser do tipo whopper data interceptor, aí eu posso iniciar ela para ter uma instância a cada teste que eu tiver, aí vamos colocar assim, precisa fazer o whopper com o data key. E aí, a gente vai, primeira coisa, pode fazer ali um teste, colocar que se ele está definido, toDefined, toBeDefined, na verdade, aí tem alguma coisa, preciso fechar aqui em cima, e aqui vai ser, na verdade, não a chamada do método, só quero ver a instância mesmo.

**[08:09]** Aqui já está ok, né? Vamos rodar com o testwatch, que a gente vai vendo se vai passar ou não. Então, aqui é o primeiro teste que eu estou fazendo. Como ele é um observable, a forma de testar isso aqui vai ser bem diferente do que a gente está acostumado, que é assim, eu vou chegar aqui e vou passar o interceptor.intercept, em relação ao contexto de execução, nós não estamos nem utilizando nada. Então, tanto faz aqui passar um NULL, passar um vazio, qualquer coisa, tanto faz. Mas o que interessa aqui para a gente é o handle.

**[08:54]** No handle, eu vou colocar que nós vamos ter um método, não uma função, que vai retornar um observable. Como que eu crio um observable? Tem um método off do ReactVX, e aqui nós podemos jogar, vamos supor que o do controller lá retornou assim, um name.test. Beleza. Então, isso aqui vai retornar um observable. Vamos armazená-lo numa variável. Normalmente, a comunidade gosta de diferenciar um observable, porque a forma de lidar com ele é diferente, coloca-se um cifrão na frente da variável. Lembra o PHP, só que o contrário. Um observable não é como uma promessa, que eu posso chegar aqui e fazer assim, await observable, e ele vai executar.

**[09:42]** Ele é uma instância que é criada na memória e fica capturando novos fluxos. Aqui, claro, é um fluxo que vai emitir o evento, que é exatamente esse dado, uma vez só e pronto. Então, a gente vai usar aqui um operador, chamado de lastValueFrom, porque ele permite que a gente pegue esse observable e converta para uma promessa, quando a gente tem certeza que é só para pegar um valor só. Então, aqui eu posso colocar o await, colocando o async aqui na frente. Então, eu recebo o resultado. Qual é o resultado que eu recebo aqui? Exatamente o que eu coloquei dentro do meu observable.

**[10:29]** Então, agora, a gente faz lá o expect, para ver se ele acrescentou o data. Olha só. Aqui também já está ok. Aí, eu posso fazer um outro teste. Quando ele... should not operate when metaKey is present, por exemplo. Ele não pode fazer o operate se eu tiver... Vamos colocar assim. Deira vai ser igual... Eu vou ter um deira com um nametest e um mera com o total igual a 1.

**[11:19]** Então, quando esse observable for executado, ele vai cuspir esse dado. Então, aqui nós vamos ter que ter o mesmo dado ali de cima. Ele não pode ter acrescentado mais um deira envolvendo isso aqui. E a gente vê que deu certo, porque tem ali o toEqual. Se eu chegar aqui e colocar um outro dado qualquer, só para poder provar que ele deu erro, ele vai falar, opa, um objeto vazio é diferente do que você está fazendo a sua aferição. A gente deu sorte nesse caso desse interceptor, porque como ele é um fluxo que vai ser executado e vai morrer, é fácil de testar com o lastValueFrom.

**[12:04]** Mas podem ocorrer cenários, inclusive até mesmo com o próprio NET, que você vai ter esse observable e tem um fluxo de dados sendo executado. Então, você vai precisar lá do done. Aquela velha estratégia que você não tira o async daqui, aí tem o done. Você executa essa função quando terminar o teste para o Jest saber que terminou, porque você não vai conseguir lidar com o promise diretamente. Porque o promise executa uma vez só. Normalmente, o que a gente acaba fazendo com esses observables, eu faço ali um subscribe e me inscrevo. Isso aqui é executado ali na memória. Ele fica recebendo quantos dados estão sendo enviados. Então, o ReactVX serve para a gente poder lidar com esse fluxo de dados, mas por trás ali nós temos uma promessa, mas é uma promessa que está tunada.

**[12:56]** Então, testado. Isso aqui já é um detalhe que agora a gente consegue avaliar ali na nossa API, pessoal. Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Rodando API em dev e ativando env de dev](../m11-api-rest-de-categoria/f344-m11-a14-rodando-api-em-dev-e-ativando-env-de-dev.md) · [Sobre tratamento de erros na API](../m11-api-rest-de-categoria/f344-m11-a16-sobre-tratamento-de-erros-na-api.md) →
