---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 9
titulo: "Criando mapeador para Categoria e o model do sequelize"
duracao: "12:14"
status: transcrita
conteudo_id: 11543
video_id: "731e56af-8c40-4a9b-9efe-6654e07c7a93"
temas: []
---

# Criando mapeador para Categoria e o model do sequelize

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Criando mapeador para Categoria e o model do sequelize](../m07-categoria-sequelize/f344-m07-a08-criando-mapeador-para-categoria-e-o-model-do.md) · [Criando servico de configuração para os testes](../m07-categoria-sequelize/f344-m07-a10-criando-servico-de-configuracao-para-os-testes.md) →

## Transcrição

**[00:00]** Salve das belezas! Continuamos acessando o nosso CodeFix, o admin do catálogo. Nesta aula nós vamos testar aquele método search. Nós temos muitas coisas para poder testar naquele método. A gente tem que avaliar todas as combinações. Eu posso testar não passando nenhum parâmetro, ele vai só paginar. E vai também fazer a ordenação pela data de criação. Eu crio a data de forma decrescente. Mas aí eu posso filtrar, fazer a ordenação. Posso fazer todos eles de forma separada, em conjunto. Enfim, a gente tem muitas possibilidades. Então nós temos que ter um cuidado, um esmero maior nesses testes. Para poder garantir que aquilo está funcionando. Porque senão a gente vai ter uma consulta. Ou que não funciona, ou que não retorna os dados esperados.

**[00:46]** Então bora lá aqui no nosso teste. Eu já trouxe ele aqui. E a gente vai discutindo aqui durante a aula. Tem uma coisa que eu já rodei esse teste. Alguns já passaram, mas ele tinha dado erro em todos. Por causa do book insert, que ele insere vários. A gente não estava fazendo a conversão do 2JSON. Porque aqui eu tinha o model mesmo do SQLite. Eu preciso aqui das propriedades. Inclusive, eu vou até fazer uma mudança aqui. Vou colocar model props. Models props. Acho que fica melhor. Aqui também é a mesma coisa. Model props. Com nome, como diria um cobobe. Se você encontrou um nome melhor, mude.

**[01:32]** Não tem por que não mudar. Ainda mais com IDE, fazendo essas alterações automáticas. Vamos começar aqui pelo nosso primeiro teste. Ele deve aplicar paginação. Quando os outros parâmetros são nulos. Então, olha como que o Tester Builder... Aqui, sim, a gente vê uma vantagem imensa. Porque a gente vai ter uma data de criação. Para depois fazer o controle aqui. De quando os registros foram criados. Então, estou criando 16 categorias. Com o nome move. Com a descrição nulo.

**[02:18]** E com a data. Eles vão ter os mesmos campos. Exceto o Category ID de cada um. Que vai ser gerado de forma aleatória. Lá pelo UUID. Então, insiro todo mundo aqui de uma vez só. Que a gente ganha tempo. E aí, nesse caso, é importante. Aqui pode ser um Spy. Só para ver se a gente está, de fato, chamando o ToEntity. Lá do nosso Category Model Mapper. E aqui já deu um problema. Inclusive, aqui também. A gente está esperando que se chame. Se eu estou buscando 15. Que é o PerPage por padrão. Ele deveria chamar 15 vezes. Por que não está acontecendo. A gente precisa chegar aqui.

**[03:04]** E fazer a nossa conversão. Então, para cada Model que a gente tem. Vai ficar menor que a gente faz a conversão para a entidade. Pronto. Então, agora o nosso teste deveria passar. Pronto. Então, na verdade, todos os testes passaram. Então, no momento que eu tiver o meu Search Output. Passando o Search Patterns de categoria vazio. Então, eu espero que ele seja CategorySearchResult. Chame lá o ToEntity 15 vezes. E aí, eu quero avaliar aqueles metodos que a gente tem ali. Que o total de registros é 16. Ele vai retornar 15. Página corrente é 1.

**[03:49]** Última página vai ser A2. Que a gente vai ter uma segunda página. Com apenas um registro. E aí, é importante avaliar os itens que eu tenho dentro do meu Search Output. Porque a gente tem exatamente esses campos aqui. A gente avaliou todos os campos. Exceto Items. Então, quero ver se cada campo é uma categoria. E se o Category ID está definido. Depois, a gente pode avaliar as informações. Já que eu tenho controle sobre elas. Então, eu tenho que ter todo mundo. Move no Name. No Description. True no Inactive. E a Data, como a gente controlou ela aqui. Então, eu posso fazer a avaliação dela também. ToMathObject.

**[04:34]** E aqui, eu estou fazendo um NewArray15Field. Aquela estratégia para poder gerar as posições. Com esses valores aqui. Sem muito código. E sem ficar rateando. Tenho também um teste para ordenar. Pela data de criação Desk. Quando eu não passo nada. É o mesmo escopo desse teste aqui. Porém, agora. A gente vai usar. Aqui o Create a Desk. Diferente entre as categorias. Então, olha que legal o Test Data Builder. Eu faço um IfCategoryCreatedAt. Aqui passando uma Factory. Para poder gerar novas datas. Então, aqui com o GetTime. A gente pega o Timestamp. E vai acrescentando ali o Index.

**[05:20]** Então, eu vou ter de 0 a 15. A gente está sempre trabalhando com mil segundos aqui. Então, o primeiro vai ser 0. Não vai somar nada. Vai ser a própria data gerada. O segundo já vai ter mais um. Mas aí, no final das contas. O que eu espero? Eu espero que a nossa busca. Seja os itens no modo reverso. Então, tem que ter lá. Ou da posição 15. Aqui a gente tem 16. A gente tem 16. Então, já estou pegando os 15. Fazendo o Reverse. Lembrando que o Reverse. Ele muda o ArrayCorrente. Que você tem ali. Então, por isso que eu estou fazendo o Spread Operator. Para poder gerar um novo Array.

**[06:05]** E não perder o que eu tenho. Aí, a gente faz a verificação ali. Se eu verificar. Que tem ali a... Nosso Item.Name. Vai ser igual? Na verdade, esse teste aqui. Ele está avaliando. A mesma coisa, né? Eu nem tinha percebido. Como esse teste aqui está errado. Porque ele está pegando o nome da categoria. Aqui seria interessante também. Que a gente tenha. Um Move. Que é uma informação que dá para a gente. Poder avaliar com o Index.

**[06:52]** E aqui. Eu vou esperar então. Que para cada linha que eu tiver. Eu vou passar aqui o Move. Index. E aqui vai ter que ser igual ao nome. Pronto. Vamos ver se o teste vai dar certo. Deu certo. Então, isso aqui estava errado. A gente estava apenas avaliando se Move é igual a Move. Aqui eu estou avaliando. Com o Reverse eu inverti. Então, eu estou vendo lá se o último. Ele está na primeira posição. Isso aqui. Imagina ficar criando isso aqui na mão. Fazer um For. Ah, eu posso fazer um For.

**[07:37]** Mas isso não fica reusável. Então, com essa estrutura aqui. A gente tem muito poder para poder gerar essas categorias. Já no próximo teste. A gente vai aplicar a paginação com filtro. Então, tem um cenário. Aqui eu tenho um teste. Na categoria tudo minúsculo. Um com maiúsculo. E aí eu coloco ali também. As datas de criação. Até para ver a ordenação. Porque eu não vou passar nada. Aqui a gente não está passando nada. Já aqui embaixo. A gente vai passar. Só para poder consolidar. Ah, tem uma página 1. Quero 2 por página. E quero filtrar por teste. Então, nesse caso. Eu tenho uma coleção de categorias.

**[08:23]** Que vão ser inseridas. A gente vai fazer essa busca. E aí eu vou fazer a avaliação. Aqui também a gente tem um outro cenário. Que eu acrescentei. Dentro do Search Output. Que é o Force Ent. Se eu passar Through. Ele vai forçar a entidade a ser. Um objeto puro que fica fácil. Para a gente poder fazer comparação. A gente pode fazer essa comparação aqui. Eu forço também. Então ele vai ser totalmente um objeto. E a gente não vai ter problema. Para poder fazer a comparação. De referências e objetos. Então eu espero. Se eu estou passando esse teste aqui. Ele vai ter que consultar. Ele vai acabar consultando a posição 0.

**[09:11]** E a 2. Então ele vai consultar esse primeiro. E esse aqui. Justamente. Por conta da ordenação. Ele vai consultar por conta do Name. Mas a ordenação esse aqui vai vir primeiro. Porque a gente não passou. Nenhuma ordenação. Agora eu quero a página 2. Na página 2 vai pegar o restante que é. A posição 3. Que é essa aqui. Mas eu tenho 3 sempre no total. Página corrente. Número de registros por página. Agora eu quero aplicar a paginação. Com o Sort. Então. Peço ali também. Se a gente tem os dois campos. Que são esperados para poder fazer a ordenação. Que é o NomeCreatedAt.

**[09:57]** Aí é a mesma história. Gera uma leva aqui de categorias. E aqui eu estou utilizando. Aquele formato de Arrange. Com uma coleção. De entrada de dados. Para a gente poder fazer a avaliação. Então eu tenho o primeiro caso. Que eu vou pegar a página 1. Com o Name. Então se ele vai ordenar aqui. Ele vai ter que pegar esse aqui primeiro. E esse aqui. Então a posição 1 e 0. Mas eu tenho o total de 5. Aqui eu não estou filtrando. Então ele vai incluir todo mundo. E aí a gente vai avaliando as posições. Mais abaixo tem a combinação. Do filtro. Com o Sort. Eu estou usando aquela mesma estratégia. Mas agora a gente vai ter ordenação.

**[10:43]** Então no caso de teste. Ordenando por nome. Nós vamos ter a posição. 2. E 4. Primeiro. Quando a gente vai fazer a ordenação. Vamos pegar. A parte. Tanto lá no nosso. Repositório de memória. Quanto no banco de dados ali. A ordenação vai ser com ESC. Então a gente tem lá os caracteres. Todos os caracteres tem. O seu devido índice. A letrinha T. Ela vem. Antes da letra T minúsculo. Então como a gente está querendo. Ordenar aqui de forma ascendente. Então está certo isso.

**[11:31]** Esse aqui vai ser o último carinha. Que vai ser a posição 0. A gente está pegando a página 2. Ordenado aqui por Name. Como tem. Que fazer essas. Várias opções aqui. É bom que a gente use o teste It. Porque aí roda de forma paralelo. Mas fechou aqui então. O nosso repositório pessoal. Nós temos aí todos os nossos testes. Passando né. Eu não preciso nem testar todos. Porque o Jest está avaliando testes que mudaram. Então ele só vai rodar exatamente. Inclusive. Esse agora é o SQLite Repository. Então vamos continuar nossa saga. É isso aí. E até a próxima.

---

← [Criando mapeador para Categoria e o model do sequelize](../m07-categoria-sequelize/f344-m07-a08-criando-mapeador-para-categoria-e-o-model-do.md) · [Criando servico de configuração para os testes](../m07-categoria-sequelize/f344-m07-a10-criando-servico-de-configuracao-para-os-testes.md) →
