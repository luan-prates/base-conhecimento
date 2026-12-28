---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 17
titulo: "Tratamento erros de not found e validação de domínio"
duracao: "14:34"
status: transcrita
conteudo_id: 11757
video_id: "59a07cc2-3abc-4b9d-a78a-cfce82f2ba93"
temas: []
---

# Tratamento erros de not found e validação de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Sobre tratamento de erros na API](../m11-api-rest-de-categoria/f344-m11-a16-sobre-tratamento-de-erros-na-api.md) · [Iniciando configuração para testes end to end](../m11-api-rest-de-categoria/f344-m11-a18-iniciando-configuracao-para-testes-end-to-end.md) →

## Transcrição

**[00:00]** Salve, DAS, beleza? Continuando essa saga aqui no nosso CodeFlix, nós estamos vindo do catálogo. Na última aula, nós falamos sobre tratamento de erros ali na API. Vimos três casos que a gente precisa tratar erro. Um que é quando o registro não existe, que vai retornar um 404, e os dois casos de validação, validação de domínio e aquela validação inicial ali da request. Então, nós vamos trabalhar com esse tratamento aqui nessa aula. O NestJS já tem o comandinho lá, generate, para a gente poder gerar o que é necessário aqui. Então, a gente vai fazer um nest-generate-filter. Vou chamar o primeiro aqui de not-found. Na verdade, deixa eu ver se ele só criou certo aqui, porque o nome eu não gostei.

**[00:51]** Se bem que esse nome também não está ruim. Eu vou deixar esse nome mesmo. Então, um filter, na verdade, que vai ser um exception filter, vai capturar uma exceção. Ele vai ser esse decorator-cat, para que a gente coloque ou seja, a gente coloque o nome de um filtro, ou seja, o nome do filtro. Então, eu vou deixar esse nome mesmo. Então, um filtro, na verdade, que vai ser um exception-filter, vai capturar uma exceção. Para que a gente coloque ou não um erro. Se eu não colocar nenhum erro, tome cuidado que ele captura todas as exceções. Ele centraliza tudo num lugar só. E aí você pode fazer alguma coisa ali. Mas aqui eu vou passar o not-found-error, que é o nosso. Toma cuidado que existem outros aí para serem importados.

**[01:39]** E com a interface exception-filter, ele exige que a gente faça o cat. Então, aqui a gente recebe qual é o erro que foi lançado, que é do mesmo tipo ali de cima. E aqui em arguments-host, nós conseguimos acessar o contexto da execução. Se foi um controller, se foi alguma outra coisa. Então, aqui eu quero pegar o meu contexto, que vai ser um host-suite para HTTP, que a gente está executando com HTTP. E eu quero pegar a resposta, o objeto da resposta HTTP, que já existe também. Então, eu vou mudar ela. Inclusive, aqui, se você até quiser fazer uma tipagem, isso aqui é um response do próprio Express, porque ele está rodando com o Express por baixo. Então, se eu quiser fazer a mudança lá para o 404, coloca-se o status code.

**[02:28]** Eu vou deixar desse jeitinho aqui. Apesar que tem a mensagem, eu posso colocar um erro not-found só para poder formalizar aqui. Posso fazer o que eu quiser. Estou com o meu JSON, não precisa retornar. Mudando o objeto já vai ser mudado. Aqui eu não preciso desse generic. Agora, também esse conceito de filter, ele pode ser usado dentro de um controller especificamente, vamos supor que você quer capturar as exceções ali somente para um controller, mas nesse caso, é global também. Então, a gente vai fazer aqui um app e use global filters passando o new not-found filter. Pronto.

**[03:17]** Maravilha. Vamos avaliar aqui o teste dele. Na verdade, o teste dele, eu já vou até pegar, porque vai ser mais simples para a gente poder ganhar um pouquinho mais de tempo. Vou passar ele para cá. Inclusive, por enquanto, a gente não vai chamar isso de agregado, depois nós vamos ter essas mudanças. Onde está agregado, vou mudar para a entidade. E aqui chama-se entity. Então, tem entity aqui. Entity aqui. Então, eu criei um stub com o controller, tem uma rota. Para poder fazer, de fato, esse teste, eu tenho que ter um módulo do nest para poder jogar ali o global filter.

**[04:08]** Então, eu criei esse módulo de teste com o controller, especificamente. Isso aqui acaba sendo mais próximo de um teste end-to-end, mas a gente não está levantando a aplicação oficialmente. Estou levantando apenas uma aplicação fake para poder usar aqui o super teste que a gente vai usar daqui a pouco, que ela já está presente. Ela já é instalada quando a gente tem uma aplicação nest. Inclusive, aqui está errado o nome do filter. E passou. Porque quando ele fizer essa chamada aqui, o que está acontecendo dentro do método? Estou forçando a exceção. É um teste bem formalizado.

**[04:57]** Aí, eu estou verificando se o status code é 404. O super teste, aqui nesse caso, para você já entender o que está acontecendo, como tem um express por trás, ele vai levantar um express mesmo rodando e vai fazer uma chamada para ele, verificando ali. Então, nesse caso aqui, a gente tem que fazer um... Iniciar um módulo aqui com o nest no mínimo. A aplicação, na verdade, a gente não está só criando um módulo. Quando eu faço esse init aqui, eu estou iniciando uma aplicação nest para poder avaliar se isso tudo está correto. Agora, vamos pegar aqui o outro caso, que vai ser quando a gente tiver um erro.

**[05:44]** Porque aquele terceiro lá do 4.2.2 com a validação da request está pronto. A gente só precisa fazer o entity validation.filter.expect.ts. Esse aqui também, como a gente já viu, eu vou pegar o caso dele. Porém, aqui vai ser o entity validation error. Onde está agregado? Vamos mudar por enquanto para a entidade. Então, a gente vai receber aquele erro lá. Pega o contexto para poder depois capturar a resposta.

**[06:38]** A gente pode, inclusive, até pegar a resposta do Express assim. E aí, eu vou transformar, então, essa resposta no 4.2.2, que vai ter um processable entity. E aí, eu tenho que tomar o cuidado aqui em relação a esse camaradinha, porque ele vai ter uma coleção de erros, que pode ser uma string ou pode ter ainda ali o nome do campo que vai ter uma coleção de erros dentro. Então, eu estou utilizando o operador do load dashing, que é a biblioteca bem famosa aí na comunidade JavaScript, para poder pegar. Eu estou pegando todos os erros. Eu verifico se o erro é apenas uma string ou se ele vai ser uma coleção. Porque com o reduce, a gente vai reduzir as mensagens apenas num array comum, fazendo com que tenha lá a mensagem com o array descrevendo todos os erros que a gente tem.

**[07:42]** Aí, nesse caso, aqui também é a mesma história. A gente vai colocar aqui a vírgula. Não é um array que a gente passa. São múltiplos parâmetros, ele sabe lidar. Entity validation. Coloquei erro, né? Deixa eu mudo. Na verdade, não. Coloquei certo. Mas eu vou tirar esse erro de lá. Aqui, vou tirar esse erro fora. Apesar, pessoal, que eu estou em um dilema shakesperiano aqui. Acho que eu vou colocar erro, que é bom ter o mesmo nome.

**[08:28]** É o dilema que o Uncle Bob fala no livro do Clean Code. Vou fazer a mudança aqui. Traço o erro. E aqui também. Aqui já está o erro, né? Eu consertei. Aqui eu espero que esteja ok. Aí, na hora de testar, vai ser a mesma história. Deixa eu criar aqui o arquivo. Que vai ser o EntityValidationError.filter.spec.ts Peraí, já tem isso aqui? Deixa eu duplicar, que já estou com o nome.

**[09:16]** Eu tinha colocado o nome de teste nele. Não sei por que eu fiz isso. Então, aqui está corretamente. O erro sumiu. Então, aqui agora, no momento, tem que tomar cuidado, porque eu estou importando no lugar errado. Beleza. Aí, agora, aqui eu já tenho o teste. Então, vai ser a mesma história, porém, deixa eu mudar esse Aggregate aqui. Aqui está ok. Porém, peraí, aqui está errado ainda? Aqui tem um erro.

**[10:05]** Beleza. Aqui eu estou importando a exceção. Então, eu vou criar um teste aqui. Eu vou criar um teste. Aqui eu estou importando a exceção. Então, eu vou criar um Controller, que a gente lança um erro lá de dentro do método. Cria o módulo da mesma forma, passando esse ExceptionFilter. Então, se eu fizer uma chamada, passando ali o HTTP Server da minha aplicação, chamando um BarStub, que é a rota que a gente colocou no Controller, quero ver se é 4, 2, 2, e se vai ter exatamente esse formato aqui. Eu posso também até incluir um testezinho aqui, colocando assim, AnotherError.

**[10:53]** Então, aqui eu vou ter um AnotherError. Então, aquele Reduce está consolidando tudo isso aqui. Vamos ver se deu certo. E aqui ele acabou dando um erro. Vamos ver o porquê. Vamos voltar. Aqui para o teste. Vamos ver como ficou isso. Ele acabou descartando esse cara. Eu tenho um fio de... Esse fio de erro na verdade é uma coleção.

**[11:51]** Posso ter tanto um objeto, quanto uma String. E aqui, quando for uma String, ele vai pegar esse próprio valor, quando não, ele vai usar o Object Values. Então, tem alguma bola que eu comi aqui. O problema, na verdade, era porque estava faltando uma coisa aqui dentro do Exception Filter, que o erro não poderia ficar dessa forma, porque quando aplica o Union do LowDash, ele vai ter que ter esses dois Arrays aqui envolvendo. Se ele ficar somente da forma que está, ele vai descartar. Ele vai remover os dois Arrays e a gente vai ter ali a sequência.

**[12:41]** Para provar isso aqui, o que eu fiz? Então, tenho um Another Error, incluir mais um Error 2 aqui. Então, na hora que ele for renderizar, vai ser Another Error, fio de 1 isRequired, erro 2. Pronto, então, agora sim a gente consegue ter aqui os nossos testes passando e a gente fez o tratamento de erro. Agora está fácil, para você poder entender. Você cria lá sua classe, pega o contexto, usa a resposta. Não é somente a resposta, claramente, que a gente tem. Nós conseguimos acessar os próximos processamentos aqui, que é o sistema parecido que a gente tem lá com os interceptos, mas eu consigo pegar a request, acessar alguma informação dela também.

**[13:34]** Mas, quando eu estou trabalhando com HTTP, a gente vai acabar querendo transformar essa resposta, mas o Accept on Filter, ele vale para outros contextos. Aí você, numa situação mais complexa, você pode pegar o contexto desse HTTP, ver se é outra coisa, aí você escolhe como que você vai lidar com o erro. Então, já estamos com isso registrado aqui no main. Inclusive, vou até alinhar aqui para poder ficar bonitinho. Então, com esse tratamento pronto aqui, eu acho que não falta mais nada. A gente pode agora mandar a brasa. Aqui no Search, não tem validação. Tem? É, no Search a gente não tem validação, mas depois a gente vai criar também um tratamento de erro para validação, que outras entidades vão ter filtros lá mais específicos que vão exigir validação.

**[14:28]** Mas pronto. Então, agora vamos mandar ver no end-to-end. E até a próxima.

---

← [Sobre tratamento de erros na API](../m11-api-rest-de-categoria/f344-m11-a16-sobre-tratamento-de-erros-na-api.md) · [Iniciando configuração para testes end to end](../m11-api-rest-de-categoria/f344-m11-a18-iniciando-configuracao-para-testes-end-to-end.md) →
