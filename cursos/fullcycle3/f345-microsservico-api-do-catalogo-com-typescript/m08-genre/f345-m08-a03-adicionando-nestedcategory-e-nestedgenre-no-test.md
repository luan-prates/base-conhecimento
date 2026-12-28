---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Genre"
aula: 3
titulo: "Adicionando nestedCategory e nestedGenre no test data builder"
duracao: "12:00"
status: transcrita
conteudo_id: 14815
video_id: "86453091-29d9-4351-ae65-0663f66940ce"
temas: []
---

# Adicionando nestedCategory e nestedGenre no test data builder

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Genre](f345-m08-genre.md)

← [Criando subentidade de Category](../m08-genre/f345-m08-a02-criando-subentidade-de-category.md) · [Criando repositório para Genre](../m08-genre/f345-m08-a04-criando-repositorio-para-genre.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Vamos continuar a nossa saga, que é a nossa API do catálogo. Agora nós precisamos mudar o test data builder da categoria, porque eu preciso não só criar o agregado, mas em algumas oportunidades eu vou precisar criar aquela versão minimalista do agregado, que vai ser aquele nested category. Então, bora aqui para o código. Em vários testes a gente vai acabar precisando, inclusive lá para o vídeo também. Então, nós vamos alterar aqui o nosso test data builder. Poderia criar um builder separado para essa entidade, não tem exatamente uma forma de fazer isso. exatamente uma forma de fazer isso. Inclusive, o Stephen Freeman lá no livro que eu já apontei, lá no curso anterior, nesse curso aqui, também não diz nada sobre isso.

**[00:55]** Ele fala que você tem que ter um padrão ali para poder criar as suas entidades para os testes ou as suas classes, não só as entidades, para poder facilitar a vida. Então, vamos pensar aqui o que vai ser necessário em relação a essa categoria e a sua versão minimalista. Alguns momentos, às vezes, eu vou precisar criar só a versão minimalista. Em outros momentos, somente o agregado. Ou, às vezes, os dois ao mesmo tempo, porque eu estou querendo criar o agregado, persistir ele lá no banco de dados, no Elasticsearch, e a versão minimalista para poder relacionar com a categoria e fazer outras coisas, enfim. Então, eu vou precisar, às vezes, de ambos ao mesmo tempo. Então, vamos fazer aqui o seguinte, aqui em cima, nós vamos criar um enum para poder ficar fácil de saber qual é o modo que nós vamos estabelecer. Então, eu vou ter esse Category Fake Mode. Então, eu posso tentar criar, posso querer criar somente o agregado, apenas o Nested ou os dois ao mesmo tempo.

**[01:50]** Então agora aqui no construtor, nós vamos receber aqui um Private Mode, porque ele já fica sendo da classe, né? Como a gente está fazendo da forma aqui, eu vou colocar o mode aqui que vai ser exatamente o meu enum ali de cima. Então aqui eu recebo o meu mode somente. E vou falar que por padrão, se eu não fizer nada aqui, eu vou passar somente o agregado, eu vou querer criar somente o agregado para que a gente não perca o comportamento padrão. Então, pronto, armazeno ele aqui. Tá, então eu vou ter que ter métodos estáticos para poder fazer a geração desses caras. Eu já tenho aqui esses métodos, então, por exemplo, se eu quiser criar uma categoria e um nested, eu vou chamar aqui o meu construtor, agora está vendo como vai ficar aqui o meu array de retorno, né?

**[03:03]** Então, aqui eu importo o meu nested category. Ah, eu quero criar vários, então tenho the categories and nested, então aqui both para os dois. Ah, eu quero criar somente o nested. Então eu passo ele aqui. Agora fica bem fácil. E eu quero criar às vezes uma leva de nested também. Você pode ir criando quantos métodos estáticos forem necessários. Porque a gente vai aproveitar para poder fazer a nossa junção aqui embaixo agora. Então, o que vai acontecer, que agora ficou um pouco mais complexo, não é tão simples gerar aqui a categoria.

**[03:51]** A gente vai ter que olhar o modo, mas vai ser apenas alguns ifs que nós vamos ter que implementar. Então, vamos adiantar essa parte aqui. Deixa eu pegar o código que eu já tenho pronto. Eu vou copiar ele pra gente poder entender juntos aqui o que vai acontecer então deixa eu copiar essa parte deixa eu ver onde que ele tá fechando aqui o map tá fechando aqui então vou copiar essa parte aqui e tiro aqui. Pronto. Então, logo quando eu vou varrer o número de objetos que eu quero criar, eu vou olhar o modo. Se vai ser apenas o nested, então eu vou gerar o meu agregado, aí faço ali a validação dele e retorno ele.

**[04:43]** Se for apenas o agregado, na verdade o nested, né, se for apenas o agregado, então eu gero ele valido, pronto. Se for os dois, então eu vou gerar a duplinha, vou fazer o validate, e aí eu retorno os dois aqui. E aí no final das contas, né, se eu estou criando apenas um objeto que eu pego a posição 0 e o categories de qualquer forma aí aqui eu tenho o retorno se caso ele acabar retornando ambos aqui que ele vai retornar essa posição que eu estou fazendo dessa forma, eu vou ter sempre, a primeira posição, eu vou ter um array dessa forma aqui, vou ter, por exemplo, category e nested, tá? Estou colocando ali a posição 0, mas ele pegaria ainda um array, tá? Beleza. Então vamos ajustar tudo bonitinho aqui.

**[05:48]** Show de bola. Eu não preciso fazer nenhuma mudança, mas agora vamos ver como que fica aqui no teste. Na hora que eu pego aqui o faker, se eu faço um build, qual é o tipo que eu tenho? Category. Se eu pego o meu test data builder, fake builder, ponto... Quero criar o agregado e o nested. Aí eu faço o build, ele vai devolver justamente, isso aqui é chamado de tupla, né? Tá vendo? Ele devolve as duas posições aqui se caso eu quiser criar apenas o nested ele vai devolver apenas o nested category e se eu quiser criar vários nested category ele vai devolver ali um array então, pronto aí eu já tenho os testes ajustados aqui, não tem porque também a gente fazer do zero.

**[06:52]** Então eu já fiz aqui os ajustes criando uma categoria Unested e tudo mais. Então aqui eu não preciso nem de dock para poder rodar, é só fazer a execução direta. Por exemplo, vamos pegar esse método aqui, pronto, e aí eu vou executar todos aqui só pra poder validar, está tudo ok. Então temos todos os métodos passando, tem ali o campo que a gente já tinha criado do deleted at. Enfim, tá? E a gente tem que pensar o seguinte, que nós vamos ter o mesmo cenário, o mesmíssimo cenário exatamente para o gênero. Porque lá no vídeo, o vídeo está relacionado com o gênero e nós vamos ter um subdocumento do gênero lá no vídeo. Então aqui no fake builder temos também a referência pro nested genre. Então isso aqui também, vamos pegar aqui para que isso fique devidamente feito.

**[08:13]** Então eu vou ter aqui o nestedGenre.entity.ts Então aqui tem o validator também, que eu tenho que criar o subvalidator. Também esses validators aqui validam pouquíssimos dados então gênero.validator.ts aqui eu vou, só tem o nome também para poder fazer a validação mas tem que ser colocado aqui então eu vou estabelecer que eu tenho o gênero o nome, se ele está ativo ou não, se ele está excluído ou não tem aqui a criação dele e aqueles outros métodos lá que já são batidos o nome, se ele está ativo ou não, se ele está excluído ou não. E aqui a criação dele e aqueles outros métodos lá que já são batidos. Para o test data builder do gênero também eu vou ter as mudanças. Então eu vou até copiar aqui as mudanças e ver se ele está com o import certinho. Então, nós temos o mesmo formato aqui, também eu poderia criar um tipo mais abstrato para ele, né?

**[09:17]** Então, nós temos aqui os mesmos métodos, é a mesma lógica, a única diferença é que tem um relacionamento, que aí, no caso, está se criando ali com o map, né? Então, está aqui. Deixa eu ver se eu tenho os testes deles aqui também. Então, de testes, eu já tinha criado com o nested, vou jogar eles para cá, já tá certinho aqui tem o teste, eu tenho o teste aqui também do nestedgenre, não custa nada né então nestedgenre.entity.spec.ts vou colar pra cá, deixa ver se deu erro no import né posso fazer aqui o vou fazer um...

**[10:08]** parte do domínio aqui da categoria importante tá tudo rodando... Na verdade eu tenho que colocar apóstrofe aqui. Era melhor ter colocado o domínio, né, porque ele vai exigir que eu laje que search vai dar erro. Ó, então, aqui vem a parte de gênero também, pra gente poder fechar essa parte. Então já fica pronto lá pro vídeo, eu já consigo criar então o meu nested genre que eu vou precisar lá então vai ser essa abordagem que nós vamos utilizar vai ficar bem mais simples depois pra poder fazer toda essa manipulação então veja que é interessante essa questão do test data builder que eu consigo ir fazendo as adaptações conforme for necessário a gente tem um modelo mais de leitura que está usando essa subentidade aí e faz a criação dos dois ao mesmo tempo. Inclusive eu acho que dá pra ver aqui na criação do nested aqui, que é o que eu já tinha copiado olha só que interessante, eu faço aqui, aqui eu só preciso criar o nested na verdade, eu preciso criar a categoria porque eu não vou colocar ela lá no Elasticsearch, então fica simples para poder fazer captura disso, eu prefiro trabalhar focado ali no agregado porque eu sei que as coisas vão vir de lá se quiser separar, como eu falei, não tem nenhum problema, vai ter situações que a gente vai lá e eu não quero

**[11:49]** criar, quero criar o agregado e o nested, show de bola pessoal, então vamos continuar nossa saga, é isso aí e até a próxima

---

← [Criando subentidade de Category](../m08-genre/f345-m08-a02-criando-subentidade-de-category.md) · [Criando repositório para Genre](../m08-genre/f345-m08-a04-criando-repositorio-para-genre.md) →
