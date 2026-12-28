---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 6
titulo: "Criando repositório sequelize de categoria - parte 2"
duracao: "14:47"
status: transcrita
conteudo_id: 11540
video_id: "c2353f5e-66b5-4ca3-a1ff-2d2eeb32e296"
temas: []
---

# Criando repositório sequelize de categoria - parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Criando repositório sequelize de categoria - parte 1](../m07-categoria-sequelize/f344-m07-a05-criando-repositorio-sequelize-de-categoria-parte-1.md) · [Testando repositório sequelize de categoria](../m07-categoria-sequelize/f344-m07-a07-testando-repositorio-sequelize-de-categoria.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando a nossa saga aqui no nosso CodeFlix, assistindo o catálogo, na última aula, nós vimos o início, a construção do repositório de categoria com o R.A.M.C. Colise, e a gente vai terminar nessa aula. Então, bora lá fazer o restante dos métodos. Restou três métodos para a gente poder fazer, que é o update, o delete e o search. O search aqui é que vai ter mais código. Para fazer o update e a exclusão, nós vamos verificar se a entidade existe lá dentro do banco de dados. Se caso ela não existir, a gente já vai lançar um erro. A gente fez isso lá no nosso repositório em memória.

**[00:45]** Então, é esse comportamento aqui, porém, agora com o banco de dados. É a mesma coisa na exclusão. Então, pensando aqui no nível do update, da exclusão até do findById, sempre a gente vai acabar utilizando o findByPK. Então, eu quero criar, na verdade, uma abstração. Vamos colocar aqui um método privado, que eu quero chamar esse método, ele vai ser um async, vou chamar ele de get. Então, ele vai receber aqui já um id, e a gente abstrai aquela parte ali do findByPK. Então, aqui no findById, eu posso abstrair essa parte também aqui, vai ficar menor.

**[01:39]** Beleza. Então, agora, aqui no update, a primeira coisa que a gente vai fazer é a consulta do módulo. Então, vamos ver aqui se a gente consegue pegar o módulo. Se eu tiver o módulo, vou até copiar aqui, se eu não tiver, que muda, né? Se eu não tiver o módulo, vou lançar o erro. O notFoundError precisa ser importado, aqui precisa ser um async, e aqui eu preciso passar o id. Vamos colocar um id aqui, aí eu posso passar ele para cá, e para cá.

**[02:35]** Beleza. Passou aqui, eu não preciso gerar o módulo em si para poder fazer o pickUp. Ou o módulo em si para poder fazer o update. Na verdade, eu venho falando disso aqui nessas aulas do repositório do SQLite, tem várias formas de a gente fazer isso. Se eu não me engano, acho que tem um método aqui que dá para poder colocar os dados também. Por exemplo, esse update aqui você consegue fazer, mas eu prefiro usar o categoryModuleUpdate. Aí a gente vai passar aqui os dados. Então, vamos pegar os dados daqui.

**[03:26]** São exatamente esses dados. E aí, como segundo parâmetro, vai ser o nosso UAR passando. UAR correspondente. Pronto. Então, aqui eu só não posso esquecer do await. A gente está retornando o void aqui, eu não quero fazer o return, porque aqui a gente retorna alguma coisa. Então, aqui tem o await, tudo bonitinho. Agora, a exclusão ficou fácil. Então, vamos copiar esse mesmo trecho de código aqui. Cadê a exclusão? Aí eu recebo aqui o meu UUID. Então, vai ser apenas o meu EntityID.

**[04:12]** A gente pode até mudar o nome para a categoriaID para poder ficar mais personalizado aqui no repositório. Então, aqui vem o async. Se eu não tiver nada, beleza. Agora, caso contrário, a gente faz o destroy. Eu posso pegar o model também, se eu quiser, e fazer o destroy. Como eu falei, tem várias formas de fazer. O objetivo aqui é fazer com o mínimo de carries possíveis. Pelo menos consultar para lançar um erro, porque eu não poderia excluir algo que não existe. Eu tenho que saber se excluiu ou não. A mesma coisa funciona para o update. Agora, vamos para a parte do search. A gente está recebendo aqui o searchParams, que é a nossa abstração, o nosso objeto de valor genérico.

**[05:06]** Na verdade, é bom que a gente tanto tenha um searchParams específico para a categoria e também um resultado específico para a categoria, porque aí a gente pode até usar esses dois como referência para a categoria, a gente pode até usar esses dois como referência, mas aqui seria bom já saber as necessidades tanto de entrada quanto de saída. Então, a gente vai voltar lá no nosso repositório aqui de categoria. Vamos criar aqui. Então, eu vou ter um export type. Vou chamar de category filter, que vai ser uma string. A gente sempre vai consultar diretamente ele pelo nome mesmo.

**[05:56]** Nós vamos ter uma classe, que é o category searchParams, que vai estender do searchParams padrão. E aqui a gente passa o category filter. Ele não precisa de um generic. Na verdade, ele não exige, porque já tem o valor padrão, mas eu posso passar aqui. Então, beleza. E aí eu tenho o searchResult, que eu tenho que importar aqui também. Então, eu não tenho nada para poder fazer aqui e ele recebe também qual é a entidade. Inclusive, aqui eu já estou trabalhando com o conceito de agregado. Depois a gente muda. É bom que eu corrija essa parte aqui, porque eu quero trabalhar com o E em vez do A.

**[06:46]** Então, alinhando tudo, aqui no meu search, eu recebo o filter, o meu novo filter, e está em ordem a entrada de busca. Então, o category searchParams e o category searchResult. Beleza. Maravilha. O nosso repositório em memória, que está aqui, ele pode agora, na verdade, uma coisa que...

**[07:31]** Como eu tenho esse repositório totalmente definitivo, a gente pode, na verdade, estender aqui, o que seria mais correto. Estender ele. Na verdade, aqui a gente está estendendo a da abstração, mas eu poderia forçar aqui uma implementação do meu ICategory também. Então, a gente passa os mesmos. Aqui não precisa passar o generic. Ou ele vai exigir. Vou importar ele aqui. Não, ele vai exigir porque eu já passei lá. Então, isso aqui força depois, quando a gente tiver transformações, e a gente sempre trabalha com os parâmetros certinhos. Aqui eu posso colocar o categoryFilter. Não vai mandar nada porque ele é uma string.

**[08:22]** Acho que de resto aqui não tem outra coisa. Então, voltando para cá, a gente tem o nosso método de busca agora, que é o que a gente tem que implementar. Vamos começar a fazer essa busca. Calculando aqui, na verdade, vamos entender o que a gente precisa para poder fazer a busca compaginação. O WHERE e o OTHER BY já conseguem satisfazer a questão do filtro e da ordenação. O SQLite tem o método findAndCountAll, que a gente precisa fazer uma carry lá no banco para poder contar.

**[09:09]** Os registros. E uma vez que eu sei, baseado no filtro que eu tenho, a gente faz outra carry para poder retornar esses registros. Então, isso aqui vai fazer exatamente isso. Então, vamos lá. A gente vai abrir esse cara. A primeira coisa que eu quero fazer, em relação ao WHERE, que eu vou fazer uma busca com o WHERE Lite, eu não sei se eu tenho o filtro ou não. E aqui, inclusive, a gente está puxando aqui. Aqui está errado. Vai ser o CategorySearchPatterns. Eu não sei se eu tenho.

**[09:55]** Então, eu posso usar aquela expressão do próprio JavaScript para poder fazer um line aqui, para não ficar fazendo if. E complicando a nossa vida. Então, se eu tiver o filtro, a gente vai acabar tendo aqui um WHERE, em que eu tenho um name. E aí, para fazer um WHERE Lite, eu posso fazer aqui, colocar um objeto. Aí tem um OP, que é do próprio SQLite. Eu coloco um OP.like. E a expressão que eu quero, que vai ser exatamente abre e fecha porcentagem com o props.filter, que ele é uma string.

**[10:44]** Pronto. Então, aqui eu coloquei o meu WHERE. A mesma coisa a gente vai fazer para o sort. Então, um, dois, três. Aí eu vou colocar aqui, abre e fecha parênteses, props.sort. Se eu tiver o sort, e se this sortable field, eu tenho que ver se esse cara está incluso. Está. Aí, beleza. Se eu tiver esse comportamento aqui, então, vamos colocar aqui. Isso aqui, na verdade, vai ser a operação ternária. Aí, a gente vai fazer aqui um other by, passando o sort com o sortdir.

**[11:34]** O co-pilot já me ajudou aqui. Ele entendeu exatamente o que eu preciso, porque se eu tenho uma ordenação, e ela está incluso aqui no meu campo do sortable field, então, vou fazer a ordenação, a gente vai fazer o outro. Então, vou fazer a ordenação, a gente passa esse array com subarray, passando as duas posições, que eu posso acrescentar subcampos para poder fazer a ordenação. Caso contrário, eu quero ordenar com created yet, de forma decrescente. Então, a gente transcreveu esse comportamento aqui. O que está faltando para poder terminar? O offset e o limite da nossa carry. Então, a gente tem que calcular eles aqui em cima. Então, offset vai ser igual ao props, é exatamente isso que o co-pilot já me deu aqui.

**[12:23]** A gente já fez esse cálculo no curso. Eu quero pegar a página menos um, vezes o número de registros por páginas, para saber de qual registro que eu vou pegar. E, obviamente, o limite vai ser igual ao per page. Então, a gente passa essas duas informações aqui. Pronto, acabou. Agora, tem o async, e eu quero pegar... Isso aqui me devolve não diretamente os models. Ele vai me devolver aqui as rows, que vão ser os models, e o total que ele conseguiu identificar. Agora, com a weight, a gente vai ver que aqui tem o number, e que vai ser uma coleção de models.

**[13:14]** Então, agora, eu vou retornar em o categorySearchResult, por isso que é bom trabalhar exatamente com o específico. Vou passar os itens, fazendo a conversão com cada um deles. Igual a gente fez lá no findAll. Então, eu pego todo mundo e converto do model para a entidade. A gente vai passar qual é a página corrente, o número de registros por página, e o total para a gente poder consolidar esse resultado aqui. Então, todo mundo agora que faz a busca sabe qual foi a página, apesar que a gente está entrando com ela ali, mas apenas para poder fazer a consolidação. Ele está chiando comigo por causa de...

**[14:03]** Se eu tiver comido alguma bola aqui, eu coloquei a weight. E aqui, na verdade, aqui é a category. Aqui não é nem isso. É apenas searchResult. Pronto. Aqui nessa linha aqui, onde eu estou passando o mouse, a gente nem tem nenhum erro. Então, acabou o nosso repositório, sem as algumas linhas que a gente fez. E eu posso retirar isso aqui, retiro aqui e retiro aqui também. Então, agora ficou menor. Falta agora a gente testar esse repositório. Então, pessoal, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Criando repositório sequelize de categoria - parte 1](../m07-categoria-sequelize/f344-m07-a05-criando-repositorio-sequelize-de-categoria-parte-1.md) · [Testando repositório sequelize de categoria](../m07-categoria-sequelize/f344-m07-a07-testando-repositorio-sequelize-de-categoria.md) →
