---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 3
titulo: "Criando as operações da Categoria"
duracao: "07:06"
status: transcrita
conteudo_id: 11477
video_id: "771b503f-ecbd-4da4-9d06-09549f4a3877"
temas: []
---

# Criando as operações da Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Criando a entidade Categoria](../m04-categoria-entidade/f344-m04-a02-criando-a-entidade-categoria.md) · [Sobre pirâmide de testes e tdd](../m04-categoria-entidade/f344-m04-a04-sobre-piramide-de-testes-e-tdd.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando essa saga aqui no nosso Admin do Catálogo, na última aula, nós criamos a nossa entidade categoria utilizando ali a base de orientação a objetos com o próprio TypeScript. E nós chegamos a criar a primeira operação de negócio, que é o criar, e a gente acabou vendo ali uma diferença clássica entre o criar e o construtor. A gente deixa o construtor para poder gerar a instância da entidade quando for necessário, em testes, em alguns momentos propícios, mas a operação de negócio de criar, que vai envolver depois validação de dados e etc., vai estar naquele Factory Method. Então, agora nós vamos terminar as outras operações ficando mais claro com que a gente tem que sempre ir pendendo para o lado de uma modelagem rica e não para uma modelagem anêmica.

**[00:50]** Então, voltando aqui para o nosso código, a gente já tem o nosso create aqui, que está fazendo a nossa criação, e nós estávamos falando no final da aula passada que o update é uma operação de negócio muito ruim, não significa que é proibido que você faça isso, mas o que vai atender que você faça aqui? Você vai colocar um monte de propriedades e vai se misturando, e quando você usa, você tem lá um category create. É isso que vai acabar fazendo. Um category, melhor, category update. Você passa aqui muitas informações e não está claro. Quando a gente quer definir essas operações, é importante a gente conversar com o doménio expert, é ali que está o segredo.

**[01:37]** Frases que vão normalmente ter os verbos vão tender a virar as operações que a gente tem que criar aqui, não que significa que seja uma religião, que seja necessariamente assim, mas é bom que a gente converse com os experts de domínio, que a gente tenha um entendimento melhor do que tem que ser feito nesse domínio. A categoria é um exemplo muito simples, que a gente está começando a trabalhar com o DDD aqui. O update poderia ser uma solução para que a gente pudesse passar, mas eu quero deixar aqui uma ruptura na mente de vocês. Em vez de a gente criar o update, nós vamos fazer um changeName, eu vou mudar o nome, e um changeDescription, vou mudar a descrição também.

**[02:29]** Aí você pode se perguntar assim, poxa, não, mas aí qual a diferença disso de fazer um setDescription ou um setName, que a gente já está bem acostumado, eu posso fazer dessa forma aqui no JavaScript, passando o valor. A diferença é que o setter é anêmico, ele representa apenas uma mudança de valor. O changeName está representando uma operação que eu vou alterar esse nome, que vai ter validação de dados, pode ter outras verificações e também eventos. Eu posso continuar tendo um setter na minha entidade? Sim? Ok, você pode ter esse setter, mas aí que está a mudança que normalmente a gente tende a fazer com o DDD, esse setter vai ser sempre privado, para que a gente não use fora.

**[03:23]** Você sempre vai fazer as mudanças sempre pelos comandos. Então, tudo isso aqui é comando, são as operações da minha entidade. Eu tenho também o activate, que eu quero mudar quando ela está ativa, e o deactivate quando ela está inativa, que é que eu não preciso receber nenhum parâmetro. A questão que você não deve se importar, justamente olhando que isso aqui está parecendo um setter, mas é porque a nossa entidade é muito simples. Mas isso aqui, quando você vai usar, principalmente nos testes e nos casos de uso, vai ficar muito claro das intenções do que a gente está fazendo. Quando eu quero fazer uma regra de negócio, eu não uso somente uma operação da entidade, eu posso usar várias.

**[04:12]** Espera aí, eu estou fazendo lá o update, então, eu recuperei a minha categoria. Então, se eu tiver que mudar o nome, eu vou fazer um change name. Vou fazer um change description também. Enfim, fica claro quais são as mudanças. Quanto mais você deixar expressivo, você está colocando a linguagem ubíqua no meio do seu código. O Evans fala muito que o projeto é o código e o código é o projeto. Não adianta nada você, na modelagem estratégica do DDD, decidir que vai chamar as coisas de determinada forma, vai lidar com as coisas de uma determinada forma, aí você chega no projeto, você muda os significados, as palavras, o dicionário de termos, e aí essa modelagem fica dispersa em relação ao código.

**[05:06]** Então, a gente deve transportar isso para cá. Então, essas operações que os domain experts te falam, deixem elas claras. Você vai sentir os benefícios ao longo do tempo. Outra coisa que eu quero fazer aqui também, não é nem uma operação, mas é algo que vai nos beneficiar em testes e depois também para poder se realizar, eu quero ter um método aqui para o JSON, para poder converter isso para JSON. Se você quiser fazer um console.log, vai ficar interessante. Então, a gente só pega as informações e devolve, inclusive várias libs. Às vezes você passa ali e vê que tem o JSON e já pega os dados dessa forma aqui no formato de um objeto puro do JavaScript.

**[05:51]** Olha só, pessoal, que interessante. Então, está aqui a nossa entidade. A de vídeo, que vai ser bem interessante, também é de gênero, com métodos mais complexos na hora de fazer as mudanças e a gente vai entendendo isso durante o curso. Mas aqui já está bom para a gente poder ter esse primeiro cenário. Então, essa modelagem aqui que eu gosto de utilizar, que eu tenho utilizado nos últimos tempos, deixar as variáveis bem claras aqui, quais elas são. O construtor cria ali algumas regrinhas em relação aos dados que eu posso receber, que não são obrigatórios, definir o valor padrão e etc. Aqui no Create também eu posso ter um pouco dessas verificações aqui de determinar os valores padrões que eu poderia passar se fosse necessário. Delimita-se os outros comandos.

**[06:39]** Quando tem mais propriedades no comando, a gente poderia criar aqui um type. Aqui para esses dois não tem necessidade, eu recebo o name e o description. O activate e o deactivate. O activate e o deactivate não tem necessidade de receber parâmetros. Está criada aqui a nossa entidade. Então, vamos continuar a nossa saga. É isso aí e até a próxima.

---

← [Criando a entidade Categoria](../m04-categoria-entidade/f344-m04-a02-criando-a-entidade-categoria.md) · [Sobre pirâmide de testes e tdd](../m04-categoria-entidade/f344-m04-a04-sobre-piramide-de-testes-e-tdd.md) →
