---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases - Categoria"
aula: 28
titulo: "Asserts do teste do use case List Categories"
duracao: "11:50"
status: transcrita
conteudo_id: 7775
video_id: "516d6554-f82b-4f9d-99f5-c53f6b1bf411"
temas: []
---

# Asserts do teste do use case List Categories

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases - Categoria](f336-m04-use-cases-categoria.md)

← [Teste do use case ListCategories](../m04-use-cases-categoria/f336-m04-a27-teste-do-use-case-listcategories.md) · [Implementando o use case ListCategory](../m04-use-cases-categoria/f336-m04-a29-implementando-o-use-case-listcategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Bom, na última aula a gente fez o início do nosso teste, a gente fez o AAA, a gente fez o ARRANGE, a gente fez o ECT, e agora faremos os nossos asserts, né? Então, até aqui a gente mockou, né? E ali o nosso repository.get vai, na verdade, .search vai retornar um output.search mockado, né? Que vai retornar o nosso categorio example. E a gente tem que verificar se esse output.search mockado, ele realmente foi traduzido pelo use case em um list output correto, beleza? Então, esse cara aqui, na verdade, ele vai ser um list, vai ser igual a gente tem um list.categories.input, vai ser um list.categories.output.

**[00:50]** E a gente tem que verificar algumas coisinhas nesse output, beleza? Ele vai ser bem similar ao nosso, de fato, ao nosso output.search, mas a gente tem que confirmar se ele realmente está batendo certinho com o nosso output.search. Então, vamos lá. Inclusive, pensando agora aqui, o nosso output.search vai ter que sair aqui de dentro pra que a gente consiga fazer as assertions com o output.search mesmo, beleza? Então, vou pegar esse cara aqui, jogar ele aqui pra fora. Output.search vai ser igual, vou até colocar output.repository.search repository.search, porque o output.search vai ser repositório, só pra ficar bem claro.

**[01:38]** Ele vai retornar esse carinha daqui, né? new output.search, na verdade, e ok. E aqui no mock, a gente faz ele retornar esse cara, né? Ele retorna esse carinha. Beleza. Aqui é new list category, a gente já vai criar. E ok. Então, nas assertions, o que a gente precisa ver? A gente precisa ver se o output ali é diferente de novo. Output.should not be new, beleza? Até aqui tudo certo. A gente também precisa testar as questões do output, né? Se o output.grandpage, output.perpage, output.total, está batendo com o nosso output.repository.search, né? Ele tem que bater com o que sai do repositório de fato. Então, vamos lá. Output.page.should be, aqui, só em vez de input, né?

**[02:27]** O IntelliSense só errou porque ele encheu o output.search. Tem que bater certinho com a página do output.search. Que, na verdade, a gente chama ela de current page. Tem que bater com a current page do output.search. Também outra coisa vai ser o output.perpage.should be. Aqui o IntelliSense já fez pertinho. O output.search, né? O perpage do output aqui tem que ser igual ao nosso output.search perpage, beleza? Além do perpage, né? Page, perpage. Opa, na verdade é esse cara, né? Current page, perpage e total. O total também tem que bater com o que veio daqui. Então, vamos lá. Output.search should be. É, ele só errou porque ele foi search, né? O search não volta.

**[03:13]** Esse é o total. Total should be igual ao output.search total também. Ok? E a gente vai chegar nos items mesmo, né? Então, o nosso output.search. Perdão, né? Output items. Truth. HaveCount. E o haveCount dele, ele tem que ter a mesma contagem da nossa lista que saiu aqui no repositório, né? Então, vamos pegar esse cara, .items.left. .items.left. Na verdade é count, né?

**[04:02]** Esse cara é um lixo. Então, vai ser count. Ok. Tem que bater, né? HaveCount. Do mesmo do output.repositório.search, né? Items. Esse items aqui, ele não tá pegando. Apesar de a gente já ter um output, mas é porque a gente não tem esse cara declarado. Então, ele realmente não vai entender ainda. Mas, beleza. Então, o haveCount tem que bater com o mesmo, com o nosso count de items do nosso output.repositório.search. Até aí tudo bem? E agora, a gente entra nos items. A gente já verificou se os itens estão batendo. E realmente estão batendo. Então, o que a gente faz agora é verificar item a item se está certinho, né? Se o que veio no output, porque a gente vai ter que ter um output item aí, se o que veio, veio certinho.

**[04:53]** E aí, a gente vai acabar pegando ali até uma base em um carinha que a gente fez aí. O getCategory, ele já vai ter essa comparação do output. Porque, no fim, a gente vai utilizar aquele mesmo categoryModelOutput aqui. Só que o categoryModelOutput vai estar dentro dos itens. Cada item vai ser um categoryModelOutput. Então, o que a gente vai fazer aqui, na verdade, vai ser output.items. Já que a gente viu que eles estão batendo, o haveCount tá batendo, o que ele passou daqui é que o haveCount, os dois têm o mesmo número de itens. Então, a gente pode fazer um forEach e verificando o item a item. Beleza? Então, eu vou vir aqui, outputItems. Tem algumas maneiras de fazer isso, mas eu gosto de fazer dessa maneira que eu vou fazer aqui.

**[05:41]** E aí, no items, a gente põe o forEach. E aí, para cada item... Na verdade, eu vou colocar outputItem. Para cada outputItem, a gente executa um carinha aqui. Então, para cada outputItem, a gente vai passar verificando. Então, vai ter o outputItem, e aqui, na verdade, a gente pode puxar o que eu havia falado. Puxar o que a gente usou no getCategory para comparar a saída.

**[06:26]** Vamos ver aqui o getCategory.tests. Na hora que vem uma saída, a gente faz toda essa verificação. Se ele não é nulo, se ele tem names, se ele está description, se ele está active, se o id, se o createdAt está batendo com o que a gente colocou lá no mock do repositório. Então, vai ser exatamente igual, porque a gente vai estar retornando uma lista de categories, uma lista do agregado, e vai estar transformando em uma lista do nosso categoryOutputModel. E lá no getCategory, a gente fez o quê? A gente fez um item só. O retornoCategory que veio do repositório se transformou em um categoryOutputModel. E agora, a gente vai testar, na verdade, uma lista deles. Então, vamos voltar esse cara para cá. Então, para cada item que retornou, o que a gente precisa fazer aqui também...

**[07:15]** Primeiramente, vamos trocar aqui. OutputItemShouldBe... OutputItem... Beleza. E para cada item aqui, a gente vai precisar pegar esse exemploCategory... Na verdade, eu vou pôr RepositoryCategory aqui, para ficar melhor. RepositoryCategory... E aqui, a gente vai precisar achar RepositoryCategory. RepositoryCategory vai ser igual à nossa lista de itens aqui. Aqui no nosso OutputSearchItems. OutputSearch.Items...

**[08:05]** E aí, a gente vai dar um... PerceberDefault nesse carinha, né? Na verdade, a gente pode dar até um Find. Na verdade, um Find vai ser melhor. Find, porque é uma lista, então... Vamos usar um Find aqui. E aqui no Find, a gente vai... Pode ser o X aqui, porque ele é bem pequenininho esse cara. X.ID, né? Bater com o ID do nosso OutputItem aqui, para a gente saber que é o mesmo. Então, ele vai buscar esse carinha, né? Ele vai buscar a categoria, né? A agregação que, de fato, o ID bate. E aí, composto dessa agregação que o ID bate, ele vai passar. Name está batendo. System está batendo. Execution está batendo. ID está batendo. ID está batendo já fica redundante, né? Porque não precisa. E aqui, beleza.

**[08:52]** Porque, se ele não encontrar também, esse cara vai ser nulo. Então, logo aqui, ele já vai dar falha. E aí, a gente já sabe que alguma coisa quebrou. E se ele encontrar, ele vai passar verificando se realmente o Name foi traduzido para o Name correto, o Description foi traduzido para o Description correto, o Execution foi traduzido corretamente, se tudo foi traduzido corretamente. Então, aqui. O Assertion das informações gerais do Output está ok. O Assertion de cada item ali do Output está ok. E agora, a gente só vai verificar se, de fato, o nosso RepositorySearch foi chamado. Então, vem aqui, Repository. RepositorySearch. Repository.Verify. X.Search. E aí, esse Search aqui, a gente vai acabar precisando do que a gente usou aqui, né?

**[09:42]** X.Search, com todos esses carinhas daqui, inclusive com esse carinha. Eu peguei daqui, né? Isso. X.Search. Peguei todos esses carinhas. Esse último aqui é o do Verify. Beleza. Bom, aqui ele realmente vai estar verificando, né? Se chamou com o Page, aqui sendo o Page, com esse cara sendo esse cara, etc. E se chamou tudo certinho aqui. Na verdade, se chegou até aqui, entende que ele chamou, né? Porque esse cara só vai retornar um valor válido se for chamado exatamente como a gente está precisando aqui. Mas, ok. Legal a gente rodar de novo, porque esse Verify realmente é feito para fazer a assertão. E a gente verifica também se chamou apenas uma vez, né?

**[10:28]** Então, X.Once. Ok? Bom, então, feito isso, a gente já está verificando os dados gerais, por página total, os itens, se os itens veem a mesma contagem, o mesmo número de itens que a gente retornou do repositório. Item por item, a gente também está fazendo a assertion para ver se está batendo certinho, se o categório retorna certinho. E verificando se a gente chamou os search com os parâmetros corretos. Então, esse daqui é a assertion dos nossos testes da listagem, né? A gente vê aqui que tem bastante assertão aqui envolvida, mas isso é legal e é interessante a gente deixar assim. Depois, ao final do teste, a gente verifica se a gente consegue melhorar alguma coisinha.

**[11:14]** Mas, aqui, a gente está fazendo a assertão que tem que ser feita, está fazendo todo o preparativo que tem que ser feito aqui no nosso array e, de fato, executando o nosso carinha. Então, beleza. Na próxima aula, então, a gente parte para a implementação desse cara aí. Vai ser bem, bem legal. E, na verdade, a implementação, né, apesar do teste ter sido bastante complexo, a implementação desse cara vai ser tranquila. A implementação complexa mesmo desse search aí vai ser lá no repositório. Em breve, a gente vai estar chegando lá. Aí vai ser legal a gente fazer lá. Beleza? Bom, espero que vocês tenham gostado. Na próxima aula, a gente parte para a implementação. Obrigadão, abraço e até lá.

---

← [Teste do use case ListCategories](../m04-use-cases-categoria/f336-m04-a27-teste-do-use-case-listcategories.md) · [Implementando o use case ListCategory](../m04-use-cases-categoria/f336-m04-a29-implementando-o-use-case-listcategory.md) →
