---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Entidade e repositório de Categoria"
aula: 9
titulo: "Criando classe para converter agregado em documento e vice-versa"
duracao: "06:21"
status: transcrita
conteudo_id: 13779
video_id: "7e3fddae-72b2-4818-b2a1-50c02eba46c8"
temas: []
---

# Criando classe para converter agregado em documento e vice-versa

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Entidade e repositório de Categoria](f345-m04-entidade-e-repositorio-de-categoria.md)

← [Criando mapeamento dos dados de Categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a08-criando-mapeamento-dos-dados-de-categoria.md) · [Instalando lib de integração do Nest.js com ElasticSearch](../m04-entidade-e-repositorio-de-categoria/f345-m04-a10-instalando-lib-de-integracao-do-nest-js-com.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuando a nossa saga aqui, a nossa API do catálogo, agora vamos para o mapeamento de dados. Antes de criar o repositório, nós vamos trabalhar com o mesmo conceito que foi feito lá no microserviço anterior. Eu pego os dados ali com a minha lib e vou converter para o agregado. Então, a gente vai ter esse mesmo formato para o Elasticsearch também. Eu vou consultar lá o documento, só que o documento já está... vai vir em um formato bacana, que é um objeto já fácil para poder manipular, e eu converto para o agregado. Então, eu já trouxe esse código pronto aqui, que não tem sentido a gente fazer do zero, porque a gente já viu isso lá, exaustivamente, no microserviço anterior. não tem sentido a gente fazer do zero porque a gente já viu isso lá exaustivamente no microserviço anterior, só vou ponderar as questões relevantes aqui.

**[00:50]** Então, dentro aqui da parte de infra de categoria, eu criei a pasta DB, Elastic Search, tem a pasta de testes que eu vou mostrar daqui a pouco, e eu criei o arquivo aqui, Category Elastic Search. Então aqui eu tenho o mapeador, depois aqui embaixo eu viro o banco de dados também. Então eu tenho a classe categoria ElasticsearchMapper que vai fazer o mapeamento para transformar ali na entidade e para transformar em um documento para poder fazer alguma coisa lá no Elasticsearch. Então aqui na entidade eu recebo o id e o documento. Aqui no documento, melhor, toEntity, eu recebo o id e o documento para converter na entidade e toDocument para converter no documento recebendo ali o agregado.

**[01:37]** Por que eu estou separando o documento do id? Porque quando a gente consulta, recupera ele lá do Elasticsearch, vem separado então eu não quis colocar aqui no tipo do documento em si, separar o ID exatamente para ficar fácil, depois a gente vai ver no código que essa decisão acaba criando ali uma legibilidade melhor, apenas essa decisão, mas aqui em cima nós temos o tipo do documento. Então eu vou receber o Category Name. Vai ser exatamente como está aqui. Eu tenho o Category Name. Aqui vai ser o Category Description, que é uma coisa que eu tenho que mudar. Category Description provavelmente vai quebrar o teste.

**[02:24]** Vou ter que corrigir. O IsActive, ovelmente vai quebrar o teste. Vou ter que corrigir. O IsActiv, o CreatedAt e o Type. O Type vai ser compartilhado entre os outros tipos de dados. Então, eu posso ter um vídeo, posso ter uma categoria, posso ter um gênero. Mas aqui o que a gente está interessado é em categoria. Então, estou criando uma constante com esse valor que a gente vai usar, ele depois ali, para poder armazenar um documento que seja do tipo de categoria. Então, esse valor já está aqui em cima, não é uma constante, fica fácil. Mas e se eu usar o type off? Esse type aqui vai ser category. Então, logo de cara, quando eu quero transformar para uma entidade, recuperei os dados lá do Logic Search, se o document.type for diferente de categoria, tem alguma coisa errada. Documento aqui é inválido.

**[03:12]** Poderia também mostrar uma outra mensagem. Então, aqui vai ser apenas posicionar ali com o construtor os dados da categoria. Um detalhe que eu estou fazendo aqui para o CreateAt, porque ele é uma data, às vezes ele pode não vir uma data, o formato date do JavaScript, pela lib. Então eu estou verificando se ele é do tipo date, beleza. Melhor se ele não for do tipo date. Então a gente cria a data, caso contrário, eu só passo ela aqui para o campo. Então essa aqui é apenas uma análise para poder evitar problemas. Depois tem aquele validate lá para poder fazer a validação, e ele estoura um erro de load anti-error, que a gente já tinha feito lá.

**[03:58]** Quando eu quero fazer aqui a conversão, eu pego os dados da entidade e apenas gero o objeto correspondente aqui ao tipo do type o id, veja que o id eu não estou preocupado aqui em colocar ele no documento porque ele está separado a gente vai colocar ele sempre lá, quase sempre em um outro lugar, então eu não quis fazer essa inclusão aqui então na hora que eu estou criando esse documento de categoria, o type vai ser o valor daqui da constante. Então, ela está sendo usada como tipo e está sendo usada também como valor. Então, agora, aqui nos testes, esse aqui é o teste apenas para o mapeador. Inclusive, eu tenho que resolver esse problema aqui do category description.

**[04:48]** Aqui, na hora de criar o documento aqui também, que eu crio o documento, tenho o id e gero a entidade, aí na hora de fazer a conversão aqui eu passo o id do agregado separado, o valor string mesmo, depois passo o documento e verifico se ele é igual à categoria aqui de cima, porque eu converti aqui para o agregado e estou comparando agregado com agregado aqui. Esse outro teste que está aqui que é a mesma coisa, na verdade a gente vai acrescentar depois a questão de exclusão lógica eu vou explicar sobre isso. Eu já volto a deixar aqui, mas depois a gente vai acrescentar um delete adiato aqui. É só para... Porque o delete adiato não vai ser obrigatório. Então, tanto aqui quanto aqui, eu vou deixar aqui apenas como uma sinalização.

**[05:35]** Na hora de converter para o documento, eu pego ali a minha entidade, converto ela, comparo com o documento para ver se é igual Posso rodar de novo os meus testes aqui com a minha extensão Os meus testes estão passando Então isso aqui é simples demais Eu não quero criar isso aqui do zero Mas esses detalhes aqui com TypeScript são bem interessantes A gente criar constante, não ficar repetindo esse valor categórico Correr o risco de depois colocar um seminúsculo ou algo do tipo. Então, essa organização aqui ajuda a evitar problemas. Então, com o mapeador agora criado, pessoal, a gente vai partir para o que interessa mesmo, que vai ser o nosso repositório. Então, vamos continuar essa saga. É isso aí e até a próxima.

---

← [Criando mapeamento dos dados de Categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a08-criando-mapeamento-dos-dados-de-categoria.md) · [Instalando lib de integração do Nest.js com ElasticSearch](../m04-entidade-e-repositorio-de-categoria/f345-m04-a10-instalando-lib-de-integracao-do-nest-js-com.md) →
