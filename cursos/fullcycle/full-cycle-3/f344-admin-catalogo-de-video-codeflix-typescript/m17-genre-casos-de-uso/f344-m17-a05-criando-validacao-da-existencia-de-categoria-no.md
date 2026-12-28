---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 5
titulo: "Criando validação da existência de categoria no banco de dados"
duracao: "13:30"
status: transcrita
conteudo_id: 11898
video_id: "713f2c53-8fd2-4010-96ee-686efaa65eb1"
temas: []
---

# Criando validação da existência de categoria no banco de dados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Criando caso de uso de inserção de genre](../m17-genre-casos-de-uso/f344-m17-a04-criando-caso-de-uso-de-insercao-de-genre.md) · [Consolidando testes da validação de ids da categoria e do use case de criação de genre](../m17-genre-casos-de-uso/f344-m17-a06-consolidando-testes-da-validacao-de-ids-da.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continua na nossa saga aqui no CodeSix, assistindo o catálogo. Na última aula, nós criamos o caso de uso de criação de gênero. Acertamos tudo. Tinha ali, a gente já viu o Ionchaflure com o Duo, envolvendo a questão ali do repositório. Então, eu posso ter várias linhas ali, elas estão protegidas sobre o modo transacional, mas falta a questão de como a gente está lidando com a coleção de categorias ID que nós estamos recebendo. Então, vamos aqui para o VSCode para conversar sobre isso. Nós temos o input que recebe a coleção de IDs de categoria. A gente estava falando lá na aula desses inputs que é a mão da gente coça para poder criar um decorator aqui, fazer a validação já e já fazer a quebra.

**[00:51]** Mas eu não gosto de fazer isso porque, primeiro, isso aqui é um DTO e o DTO deve ter o mínimo de responsabilidade possível. A gente está colocando aqui uma validação como a responsabilidade dele para ele saber validar esses dados. Mas aí, banco de dados já vai envolver outras coisas aqui. DTO deve ser o objeto mais simples possível. Então, eu acho mais interessante colocar essa validação dentro do Execute. O que a gente tem que entender é que cada camada da nossa aplicação vai fazendo determinadas validações. Então, eu preciso pegar a coleção de IDs de categoria e verificar se algum deles não existe. Se algum deles não existe, a gente vai quebrar aqui o nosso comportamento.

**[01:42]** Então, a validação que vai envolver o repositório de categoria vai acabar sendo um serviço aqui porque, se a gente criar ele como serviço, depois lá para o vídeo também que se relaciona com categoria, a gente vai reusar. Então, eu posso ter validações também em nível de application. Então, nós vamos criar essa validação. Como ela vai ser usada em nível de aplicação, eu vou colocar aqui o Validations. E aí, eu vou chamar isso de CategoriesIDs.Validator.ts. Vai ser uma classe.

**[02:34]** Depois a gente pode até determinar um padrão, uma interface ou algo do tipo. Ela vai receber o repositório de categoria e nós vamos executar aqui um async, obviamente, porque vai envolver ali promessa. Receba aqui os IDs das categorias e nós vamos executar aqui a nossa lógica. Então, vamos fazendo aqui pouco a pouco. Primeira coisa, eu já vou pegar aqui CategoriesIDs. O nome da variável está igual, mas a ideia é justamente fazer aqui uma conversão.

**[03:23]** Para cada valor que eu tiver, nós vamos fazer um new CategoriesID, passando o V. Veja que isso aqui pode acabar acontecendo um erro de invalid UUID, mas lembra que a validação de sintaxe, a gente não está se preocupando aqui. Esse carinha vai ser para poder fazer a validação em database, para poder fazer essa consolidação. Inclusive, até a gente poderia mudar o nome dele, talvez. Eu vou colocar aqui um TUDO. Rever o nome do validador.

**[04:18]** Eu estou colocando TUDO, mas também exercitando o meu pensamento. Na verdade, dá para a gente poder. Vamos tentar criar um nome aqui agora. Eu estou da opinião do Uncle Bob. Exists em database. Eu prefiro um nome grande, depois a gente faz a transformação de um nome pequeno, do que um nome pequeno que não diz nada, está lá no clean code. Então, aqui a gente faz a transformação. Aí, eu posso usar aquele, lembra daquele Exists?

**[05:06]** Então, eu passo aqui, o Exists aceita o objeto de valor, então, o objeto de valor já construí ali. Aí, aqui nós vamos ter o ExistsResult. Lembrando que isso aqui vai ter um await. Aqui nós temos dois valores, porque ele é um array. Na verdade, não é um array, é um objeto. Eu tenho as categorias que existem e as que não existem. Então, agora está na hora de a gente fazer o nosso retorno. E aí, que é a questão, vou estourar um erro aqui? Não, não seria bom estourar um erro aqui, porque seria interessante deixar que o caso de uso decida.

**[05:54]** Então, aí que vai entrar o either. Então, eu vou fazer assim. Eu vou consultar o número de categorias que não existem. Ah, o .length lá, que aí vai ser um array, ele é maior que zero? Se ele for maior que zero, então, eu posso criar um either de falha, em que eu vou pegar as minhas falhas, que eu até ia postar para ver se o Copilot ia ajudar, ele não ia matar a ideia. Agora, ele matou, depois que eu coloquei. Eu vou mapear cada um deles aqui, cada um que não existe. Cada id de categoria. E nós vamos fazer um not found error, em que a gente tem que passar o CID e a nossa entidade de categoria.

**[06:55]** Aí que está faltando dois pontos. Então, deixa eu terminar isso aqui que nós vamos avaliar. Caso contrário, a gente passa um either com ok. Então, olha só. Se eu tiver objetos de valores de id de categoria que não existem, nós vamos mapear, transformando todos em uma coleção de erros. E se deu tudo certo, nós retornamos os id de categoria. Então, aqui eu posso colocar que o tipo do retorno, o que esclarece muito o que vai ser retornado, vou ter um either, em que o sucesso vai ser uma coleção de id de categoria ou uma coleção de erros.

**[07:52]** Quando a gente olha para cá, fica fácil perceber. E que eu espero de erro, posso tratá-los, posso fazer o que eu quiser. Então, a gente vai agora fazer o seguinte. Aqui, no caso de uso, nós vamos receber esse carinha. Então, vou colocar aqui, categories, id, existe em db, que eu vou abrir aqui. Em db, que eu vou abreviar, é do tipo do nosso validator. Então, logo de cara, no caso de uso, agora fica muito fácil.

**[08:40]** A primeira coisa que eu vou fazer aqui é, lembra lá do either? Eu colocar o h mais o meu validador, passando o input, categories, id. E aqui eu coloco um as array para ele poder consertar aquela tipagem que a gente já conversou sobre isso. Então, aqui eu recebo a minha coleção de id ou os erros. Erros, categories, id. Pronto. O que ele está achando? É que eu não usei. Mas quando a gente coloca o mouse, eu tenho uma coleção de not found ou eu tenho os meus id. Então, agora, na hora que eu for criar o meu gênero, eu posso fazer assim.

**[09:31]** Se eu tiver erros, eu passo um array vazio. Caso contrário, eu passo as minhas entidades. Porque aqui eu quero usar aquela mesma ideia, inclusive o que está faltando aqui, o executivo. Eu quero consolidar todos os erros e estourar. Então, o que eu posso fazer aqui? Porque eu tenho esses erros separados, depois de fazer a criação da entidade, eu tenho o notification. Eu posso fazer um if. Se eu tiver erros em errors, categorias, id, então, eu chamo notification.addError.

**[10:20]** Na verdade, eu tenho aqui dentro do notification. Deixa eu só olhar se eu tenho um método aqui. Eu tenho setError, que às vezes pode ter, depois o campo categorias, id, lá dentro de gênero, pode ter alguma validação, alguma coisa assim. Mas a gente já validou aqui e já viu que tem... Então, a ideia é sobrescrever o erro. Então, aqui eu pego... É... Pegar todos os notifounds, que a gente sabe que vai vir notifound aqui, converto apenas para string e coloco no campo categorias, id, concatenado aqui no notification.

**[11:07]** Pronto. Então, está formado aqui o nosso caso de uso. Eu dou aqui, que executa somente uma linha, se eu tivesse mais coisas, estaria protegido com modo transação. Maravilha, pessoal. Eu tenho aqui a validação para esse camaradinha aqui, vamos criar o arquivo. Categories, id, existem em database.validator.spec.es. Aí, aqui, eu tenho que importar... E aqui eu acabei fazendo um teste de unidade, vou aproveitar para poder colocar isso aqui, a gente acrescenta aqui um novo conceito.

**[12:06]** Às vezes eu quero trabalhar com... Às vezes eu não quero trabalhar com notifork, então, posso ter uma versão dele em memória, também, como eu tenho dos meus repositórios. Então, vamos pegar aqui a classe. Agora, toda vez que eu tiver isso aqui, vai ser isso aqui. Aí, eu faço o import dela, o categoryRepo. Eu estou passando... Nesse caso aqui, o meu teste já estava testando com o notifork em memória. Eu estava passando esse padrão para a categoria. Vou fazer o seguinte, pessoal. Na próxima aula, a gente termina esse teste aqui, e a gente vai fazer o seguinte, Na próxima aula, a gente termina esse teste aqui, vê também o teste da criação do caso de uso, e consolida, mata essa criação como um todo.

**[13:08]** Aí, vai ficar mais fácil também, e a gente tem que acrescentar o InitialFlowwork lá na categoria. Inclusive, que vai ser um detalhe que eu vou trabalhar também nos repositórios em memória, que é o acrescentar esse InitialFlowwork em memória nos repositórios. Então, vamos seguir a nossa saga. É isso aí. Até a próxima.

---

← [Criando caso de uso de inserção de genre](../m17-genre-casos-de-uso/f344-m17-a04-criando-caso-de-uso-de-insercao-de-genre.md) · [Consolidando testes da validação de ids da categoria e do use case de criação de genre](../m17-genre-casos-de-uso/f344-m17-a06-consolidando-testes-da-validacao-de-ids-da.md) →
