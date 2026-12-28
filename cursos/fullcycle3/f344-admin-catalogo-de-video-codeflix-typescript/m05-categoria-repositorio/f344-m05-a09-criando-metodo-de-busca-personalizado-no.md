---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Repositório"
aula: 9
titulo: "Criando método de busca personalizado no repositório em memória"
duracao: "16:16"
status: transcrita
conteudo_id: 11506
video_id: "6e1d05df-1e9a-4011-ab2e-d54712e3a7d7"
temas: []
---

# Criando método de busca personalizado no repositório em memória

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Repositório](f344-m05-categoria-repositorio.md)

← [Testando abstração de entrada e saida de busca em repositórios](../m05-categoria-repositorio/f344-m05-a08-testando-abstracao-de-entrada-e-saida-de-busca-em.md) · [Testando buscas do repositório em memoria](../m05-categoria-repositorio/f344-m05-a10-testando-buscas-do-repositorio-em-memoria.md) →

## Transcrição

**[00:00]** Salve, Death, beleza? Continuando a nossa saga aqui no CodeFlix, nosso admin do catálogo. Agora aqui nós já temos uma interface, um contrato de repositórios para a busca personalizada, já temos aquele search params, que é um objeto de valor que vai entrar com os dados, e o search result, que vai sair também, que é um objeto de valor. Nós vamos voltar para o nosso repositório em memória e habilitar ali aquele método search para poder fazer essa busca em memória e vai servir para todos os repositórios, porque a gente criando ali um padrão, estende para categoria, estende para gênero, estende para vídeo e tudo vai servir. Então, bora lá para a gente poder desenvolver essa situação. O nosso repositório normal aqui, ele estende o repositório normal em memória, a gente não vai mexer mais, porque às vezes eu posso querer, não, quero esse repositório aqui da minha entidade, não tem busca, então deixa ele quietinho lá.

**[00:57]** Inclusive, eu tinha até consertado os imports, porque eu tinha criado essa pastinha no lugar errado, eu vi aqui e já consertei. Então, nós vamos ter aqui um outro carinha que eu vou chamar, também abstrato, que é o InMemorySearchableRepository. Ele vai estender do meu repositório em memória padrão, já vou usar, ele já vai incorporar todo o comportamento. E ele vai exigir ali, duas coisas, ele vai exigir que eu tenha a entidade e o EntID. A gente já não tem isso aqui, então vamos copiar essa partezinha para cá.

**[01:53]** Então, a gente passa o E e passa o EntID. Aqui como o generic, ele vai ficar satisfeito, certo? Mas esse repositório aqui, ele tem uma diferença, que ele vai implementar o ISearchableRepository. E o que essa interface vai exigir? Ela vai exigir ali que a gente passe a entidade, qual é o tipo do ID da entidade, o SearchInput e o SearchOutput. Então, vou ter que definir aqui mais algumas coisas. Na verdade, ele está falando até que a gente pode definir entre dois e quatro parâmetros, porque quando a gente coloca igual aqui no generic, não é obrigado que a gente defina.

**[02:45]** Então, basta que a gente defina ali o E e o EntID. Então, ele vai exigir aqui, pelo menos que a gente passe o E e o EntID. Os nossos dois parâmetros aqui de entrada e saída da busca, eles são padrões, então beleza. Agora, ele vai exigir aqui, o que é legal, ele vai exigir que a gente implemente isso e ele está exigindo mais alguma coisa. Na verdade, aqui eu coloquei errado. Aqui é E, não é EntID, por isso que ele estava dando E. Então, eu tenho que implementar aqui o meu SearchableFields. Nesse caso aqui, esse valor vai ser por padrão vazio, mas cada repositório que vai implementar ele.

**[03:39]** Como isso aqui vai ser estendido por cada repositório, veja que eu tenho uma String aqui. Essa String aqui como parâmetro de busca que nós vamos acabar buscando, ele é muito ruim. Então, eu quero habilitar mais um generic aqui para definir qual vai ser o meu parâmetro de busca. Eu vou colocar esse filter também. Aí ele vai chear aqui, que as propriedades são incompatíveis. Aí a gente pode fazer aqui até o seguinte, então eu posso habilitar um filter também que é igual a String. Aí a gente pode fazer aqui até o seguinte, também que é igual a String.

**[04:33]** Aí a gente pode passar esse filter para esse carinha aqui, porque ele aceita um filter. Então, também a gente pode passar um filter para cá, que agora ele vai aceitar. Beleza. Então, vamos pensar o que a gente precisaria aqui para poder desenvolver essa nossa busca em memória. Eu tenho três coisas para poder fazer. Eu tenho filtro, paginação e ordenação. A gente vai fazer tudo via programação. Qual que eu tenho que fazer primeiro? Na verdade, seria exatamente nessa ordem aqui.

**[05:18]** Eu tenho que filtrar os dados baseados nos parâmetros. Depois eu vou fazer a paginação, calcular tudo certinho ali, e ordenar esses dados. Então, aqui dentro, isso aqui vai servir também como referência para cada repositório que eu implementar. Eu quero criar um método protegido, ele vai ser usado somente aqui pelo Search. Vou criar um Apply Filter. Vou criar um Apply. Pode ser Apply Imaginate. E Apply Search.

**[06:14]** Ou seja, eu quero aplicar, porque aí cada repositório em memória que a gente implementar, ele vai poder sobrescrever esse comportamento. Vai ter o próprio filtro dele, vai ter a sua própria forma de paginação, e vai ter a sua própria forma de ordenação também. Vamos pensar aqui como que seria a lógica disso. Então, eu chamo aqui o Apply Filter, passando o quê? Eu quero filtrar baseado nos itens que eu tenho. Eu não tenho os itens, que é o meu storage em memória. Então, eu quero passar os itens e quero passar também a minha propriedade de filtro, que ela pode ser um objeto complexo, mas no momento ela é o quê? Uma string, né? Então, aqui eu recebo os meus itens filtrados.

**[07:03]** Depois, a gente vai querer paginar. Então, eu vou colocar aqui... Melhor, eu falei errado, né? Primeiro, a gente precisa filtrar, depois ordenar e depois fazer a paginação. Então, vai ser o item sorted. Se a gente inverter, vai dar errado, né? Preciso filtrar depois que eu vou fazer a ordenação. A paginação fica por último. Para poder fazer isso, eu vou passar os itens filtrados para poder ordenar. Qual é o meu campo de ordem? Qual é o meu campo de ordenação? E qual é a direção CESC ou CDESC? Então, sorte de ir aqui.

**[07:50]** E, por último, a gente faz o items paginated. Aqui, eu vou passar, dado aqui os itens que eu ordenei, a paginação e o número de registros por página. Então, eu faço um new search result. E a gente vai ter que passar aqui os itens que são os itens paginados. O total que vai ser o total que a gente filtrou aqui, baseado no filtro, né? Dado aquele filtro que eu tenho ali, eu tenho um universo grandão.

**[08:36]** Qual é o total que eu tenho? Qual é a minha página corrente? E o quanto por página, para a gente poder consolidar. Aqui ele está dando esse verniz porque a gente não criou. Então, o importante, na verdade, não é nem a lógica de como que isso vai ser feito. É esse algoritmo que a gente criou. Então, primeiro eu filtro, ordeno, pagino, e retorno aqui o meu resultado, que é justamente isso aqui aí, né? Isso aqui aí. Beleza. Nesse caso, pessoal, eu também não vou... implementar isso aqui do zero. Vamos pensar aqui no caso do apply filter.

**[09:24]** O apply filter vai ser definido por cada repositório. Então, esse carinha aqui, eu vou colocar ele como abstrato. E aqui a gente vai precisar receber o quê? Eu recebo itens, que é uma coleção de iê, que a gente não sabe o que é, e recebo o filter, que vai ser o nosso parâmetro. O filter, que é o string ou o nu. Tem que considerar que isso aqui pode ser nu também. Então, isso aqui vai ser abstrato, né? O que ele está achando aqui comigo? Ah, tá. Meta-abstrato aqui tem uma... uma vírgula não tem implementação.

**[10:12]** A gente vai devolver aqui. É importante que esse filtro, às vezes, pode ser alguma coisa assíncrona. Eu vou colocar assíncrono, e a gente coloca aqui, então, uma... promise. De ê. Então, aqui, requer que a gente coloque um async, e aqui vai ter um await. Na verdade, nem precisa colocar async aqui no caso do abstrato. Pro caso da paginação, é muito simples. Porque nós vamos receber aqui os itens, também uma coleção de ê.

**[11:01]** Qual é o nosso parâmetro de... da página, e o pairPage. Aí nós podemos até usar aqui, que vai ser... A gente não sabe aqui exatamente que é o searchParams que está sendo passado ali. Então, vai ser searchParams. Page. A gente pode pegar, em vez de colocar number, eu posso pegar direto, dessa forma, o tipo da variável. Então, aqui também, pairPage. Beleza. Na hora que eu recebo isso aqui, eu quero pegar somente aquele trecho baseado na minha página. Então, eu pego a página, corrente menos um, vezes o número por página.

**[11:52]** Então, eu quero a primeira página, que são 15, então, eu quero pegar 15. Então, eu vou iniciar de 15 até o limite, que vai ser o start mais o pairPage. Quando isso aqui for zero, vai ser zero. Então, aqui vai ser zero mais 15, que vai ser igual a 15. E a gente pega de zero até 15. Beleza. No caso da ordenação, a gente tem aqui itens na posição ê. Então, a gente vai receber. No sort, eu recebo uma string onNull. No sortdir, eu recebo um só direction.

**[12:40]** É bom trabalhar com esse tipo aqui para não ficar trabalhando diretamente, para deixar claro qual tipo. A gente tem um formato de dados ali, o ESC, o EDESC. Então, nesse caso aqui, nós vamos fazer essa lógica usando o próprio JavaScript para poder fazer a filtragem. Eu quero ver se o sort é Null e se o campo que eu estou querendo filtrar está dentro dos campos que eu espero. Não está, não? Então, retorno os próprios itens. Eu não tenho que fazer ordenação nenhuma. Caso a gente tenha que fazer ordenação, nós podemos usar o sort. O problema é que o sort afeta o array corrente. Então, a gente faz o REST operator para poder gerar um novo array com os itens.

**[13:27]** E aí, aquele método sort, a gente tem a análise sempre de um item com o outro. A gente tem três valores possíveis para retornar. Zero, menos um, e um. A gente faz uma comparação e o próprio JavaScript faz a ordenação. Se eu retornar zero, ele não move de lugar. Se retornar um, se eu não me engano, ele move... eu coloco o B na posição do A e se for menos um, ele faz o contrário. E é isso que a gente está fazendo aqui. Esse custom getter, ele vai ser mais um parâmetro que não vai ser obrigatório. Porque às vezes a gente pode ter uma forma específica aqui de querer avaliar essa ordenação.

**[14:22]** Vamos pegar aqui esse erro que está acontecendo. A gente tem exatamente o... Esses erros daqui, eu vou colocar um testignore, depois a gente vai olhar, olhando... ali, configurações. Mas o que vai acontecer aqui? Eu quero pegar o valor que eu quero comparar. Às vezes eu estou olhando ali para a entidade, eu tenho a minha entidade e tenho lá as propriedades. Tenho o nome, tenho o exactive, como lá da categoria. Às vezes eu posso ter uma forma personalizada para poder capturar aquela informação. Às vezes a data, eu estou querendo transformá-la no outro valor.

**[15:07]** Então, esse custom getter, a gente recebe qual é o campo que eu estou querendo ordenar e a entidade. Então, eu retorno ali, se eu tiver um custom getter, eu retorno esse valor, vai ser esse valor que vai ser olhado. Caso contrário, vai ser a entidade na posição do campo. E aí a gente faz a avaliação. Ah, se o valor A for menor que o valor B, e eu tiver um ASCII, então retorno menos um, caso contrário, um. Se for o valor A maior que o valor B, e for ASCII, vai ser um, senão eu inverto, caso contrário, é zero. Então, pronto. A gente tem aqui a nossa implementação de busca.

**[15:55]** A gente vai ter também o teste em relação a isso para poder fazer essa avaliação, mas já está prontinho. Com o teste, a gente vai ver se está tudo ok. E aí cada um vai implementar no final das contas o apply filter. Então, pessoal, vamos continuar aqui na nossa saga. É isso aí. E até a próxima.

---

← [Testando abstração de entrada e saida de busca em repositórios](../m05-categoria-repositorio/f344-m05-a08-testando-abstracao-de-entrada-e-saida-de-busca-em.md) · [Testando buscas do repositório em memoria](../m05-categoria-repositorio/f344-m05-a10-testando-buscas-do-repositorio-em-memoria.md) →
