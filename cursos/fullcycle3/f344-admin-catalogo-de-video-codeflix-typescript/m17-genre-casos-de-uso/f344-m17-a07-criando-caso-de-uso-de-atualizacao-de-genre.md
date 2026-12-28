---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 7
titulo: "Criando caso de uso de atualização de genre"
duracao: "07:14"
status: transcrita
conteudo_id: 11900
video_id: "69893804-9b5e-4868-b3fd-2cd8b87fb2ca"
temas: []
---

# Criando caso de uso de atualização de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Consolidando testes da validação de ids da categoria e do use case de criação de genre](../m17-genre-casos-de-uso/f344-m17-a06-consolidando-testes-da-validacao-de-ids-da.md) · [Criando caso de uso de pegar um gênero](../m17-genre-casos-de-uso/f344-m17-a08-criando-caso-de-uso-de-pegar-um-genero.md) →

## Transcrição

**[00:00]** Salve Dez, beleza? Continuamos a saga aqui no nosso Code Fix, sejam bem-vindos ao catálogo. Agora que a gente já fez ali o caso de uso de criação, como eu falei no finalzinho da última aula, e também com a validação dos ideas de categoria, o desafio que a gente tem aqui é esse, nessa etapa de caso de uso. O restante agora é só a gente fazer uma revisão, que é muito idêntico que a gente fez de categoria. Então, nessa aula, vamos para o caso de uso de atualização de gênero. Aproveitando que a gente já fez o de categoria, então, o nome aqui que eu estou usando é diferente, agora vou ter que mudar, a interface também está no outro caminho. Então, vou fazer um import, aí aqui vai ser categories, idxs in storage, vou mudar o nome da variável também, in storage, então, aqui eu não tenho mais. Aí no update, eu recebo os dados, o nome, a categoria id e o executive, mas eles não são obrigatórios, então, aquela mesma ideia lá da categoria. Primeira coisa, pego e gero o objeto de valor do id do gênero, consulto ele, ah, não existe, not found here. Ah, tem o name, change name.

**[01:23]** O executive é true ou falso, aí a gente aplica ali a operação de domínio. Aí eu tenho aqui o meu notification, que eu já fiz a separação, e aí vou fazer a verificação, tem alguma coisa em categoria id, beleza, então, nós vamos usar o validator, passando a coleção de ids, uso o sarray para poder pegar bonitinho, ó, tem o not found na coleção, ou os vários ids, tá, então, se eu tiver alguma coisa aqui, eu vou acabar fazendo a minha sincronia, se eu tiver erros, que eu acabei colocando com e faz o set erro, como fiz lá na criação, tendo erro, ente not found erro, se passou tudo isso aqui, beleza, EOF, circulando o update para poder garantir consistência e depois pega-se as categorias e consolida o output. Então, nós temos aqui o teste de unidade, que o fake do EOF mudou de lugar, e o nome da classe também, tá bom, que a gente vai fazendo junto aqui. Então, importei ele aqui, e o validador, categorias ids, exists in storage, validator. Pronto, aí aqui, o que ele tá achando aqui comigo? Ah tá, eu não tenho, por enquanto eu não tenho

**[03:06]** nenhum argumento, depois eu vou ter. Aqui o nome da classe, pronto, ele deu erro aqui justamente, a mesma história da ideia de criação, que os ids, a gente já pega aqui e fica mais fácil. Então, pego aqui e passo pra cá. Pronto, aí tem o primeiro id aqui e o segundo id aqui. Passou, aí esse teste é igual o de, porque eu tô olhando passando, apenas gerando ele com objetos de valor sem necessidade também, inclusive até o nome do teste a gente pode fazer a mudança. Eu fiz a mudança pra poder ficar o nome um pouco melhor, então vamos pegar, mandar pra cá também. Ah, aqui no update a mesma história, porém ele vai ter o relacionamento, então a gente adiciona um gênero relacionado com duas categorias, faz o insert lá no repositório em memória e depois faz as mudanças. Agora eu tô passando somente um, então agora eu só posso ter

**[04:46]** uma categoria envolvida, então faço ali a avaliação. E aí tem o int aqui que tem que fazer a mudança também dos importes. Aqui também, então, importe aqui, importe aqui, importe aqui também. Aí tem os importes dos models e aqui a variável. Estão tudo alinhadinho ali e tal. Pronto. Tá aqui o nosso validador, então a gente inicia todas as dependências aí eu vou fazer ali o update, é a mesma questão, vou iniciar o gênero que eu iniciei com uma categoria mas eu tô passando outra, aí eu vejo se essa outra que tá presente ali no output, depois eu tô fazendo aquela lógica ali do arrange que eu posso fazer com o teste it que torna o teste mais performático aqui e por causa do find tem o assertion null e aqui vai ter outro assertion null também.

**[06:08]** Vamos ver se tá passando, ó, tudo passando porque aqui em cima tá verde, show de bola. Então, aqui está o nosso update que é a única diferença, é um pouco mais elaborado em questão dos erros mas é esse o segredo da gente ter uma boa aplicação utilizando o DDD e Clean Architecture que a gente consiga orquestrar, manipular as lógicas conforme for necessário, que essas coisas não fiquem enrijecidas ali que tem que ser exatamente de uma forma. Então, esse notification, o reader, tudo isso ajuda para que a gente consiga descrever a nossa lógica e a questão é que à medida que isso aqui for sendo mantido fica mais fácil que qualquer campo de gênero que tiver que ser acrescentado aqui, basicamente a gente vai acrescentar aqui, não vai se mexer no restante da lógica, se isso aqui for ficando um pouco maior aí nós podemos criar métodos, mas tem apenas aí 74 linhas.

**[07:10]** Então, pessoal, vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Consolidando testes da validação de ids da categoria e do use case de criação de genre](../m17-genre-casos-de-uso/f344-m17-a06-consolidando-testes-da-validacao-de-ids-da.md) · [Criando caso de uso de pegar um gênero](../m17-genre-casos-de-uso/f344-m17-a08-criando-caso-de-uso-de-pegar-um-genero.md) →
