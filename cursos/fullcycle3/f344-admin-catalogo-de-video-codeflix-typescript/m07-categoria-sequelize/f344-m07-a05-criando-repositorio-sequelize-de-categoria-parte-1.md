---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 5
titulo: "Criando repositório sequelize de categoria - parte 1"
duracao: "09:41"
status: transcrita
conteudo_id: 11539
video_id: "1c8c93ea-0bb4-47e5-8054-1fad89746874"
temas: []
---

# Criando repositório sequelize de categoria - parte 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Sobre testes de integração e sqlite em memória](../m07-categoria-sequelize/f344-m07-a04-sobre-testes-de-integracao-e-sqlite-em-memoria.md) · [Criando repositório sequelize de categoria - parte 2](../m07-categoria-sequelize/f344-m07-a06-criando-repositorio-sequelize-de-categoria-parte-2.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando a nossa saga aqui no nosso CodeFlix, nosso gemido do catálogo, chegou a hora, então, de a gente criar o nosso repositório de categoria com o SQLite, habilitar o SQLite ali para poder pegar o nosso modelo rico, a nossa entidade, traduzir para o módulo do SQLite e persistir no banco de dados. Então, bora lá. A gente vai criar aqui... Vou colocar o nome assim, categorie.sqlite.repository.ts. Acho que ficou um bom nome para a gente poder trabalhar. Então, vou criar uma classe que vai... transcrever esse mesmo nome e ela vai implementar aquele nosso contrato que está lá no domínio.

**[00:47]** Então, o nosso category repository. Na verdade, ele está com um i na frente, porque ele é uma interface. Ele vai implementar aqui, então. Vamos recapitular que o nosso contrato está aqui do iRepository. E tem uma coisa que a gente tem que mudar aqui, na verdade, agora, porque a gente quer que esse cara seja buscável. Então, ele tem que agora vir do iSearchableRepository. A princípio, a gente não vai passar aqui esses parâmetros. Vamos nos concentrar com os métodos básicos e depois a gente vai para o search.

**[01:35]** Mas eu preciso definir o filtro da categoria. A gente não fez essas definições. Qual o parâmetro de entrada de busca, o de saída também. Depois a gente conversa disso. Aí ele vai exigir aqui que eu implemente todos os métodos. Então, tem aqui um monte de métodos para a gente poder trabalhar. E tem o SortableFields aqui, que a gente vai fazer a ordenação por name e createdAt, que era o padrão que a gente já estava esperando.

**[02:24]** O search, eu quero jogar ele lá para baixo. Ele colocou em primeiro lugar aqui. Vamos jogar ele aqui para o finalzinho, que é o método que vai ter mais coisas. Então, uma vez que eu tenho aquele CategoryModel importado, a partir dessa classe, eu já consigo fazer qualquer coisa. Eu posso criar, posso atualizar, posso buscar. Então, eu poderia já ir usando ele diretamente aqui. Eu quero fazer a criação, então, eu vou fazer um CategoryModel.create. Mas isso aqui é muito ruim na hora que a gente for trabalhar com testes, porque às vezes eu quero fazer um mock. Então, quanto mais eu passar isso via dependência aqui no construtor, vai ser melhor.

**[03:10]** Então, eu vou colocar que eu quero um PrivateCategoryModel, que vai ser não do tipo CategoryModel. Ele vai ser a referência da classe. Então, eu uso o type Off. Então, aqui eu posso passar alguma coisa já com o mock e fica muito mais fácil para poder lidar. Então, aqui vai ser um ThisCategoryModel.create. E a gente vai passar aqui a nossa entidade. Então, vamos lá. Eu vou passar aqui o id. A gente pega do objeto de valor, passa o nome, passa o createdAt, tem que passar... Aqui ele pegou apenas... Pegou com um valor, então, tem a descrição.

**[04:02]** E tem o isActive também. São esses campos aqui, né? Bem simples. Vocês viram que a gente não tem uma tipagem aqui? Isso é muito ruim para poder trabalhar. Vamos voltar lá no nosso módulo. Aqui, isso não é obrigatório, né? Eu estou voltando aqui para alertar esse comportamento para vocês. Eu posso criar um type, que vai ser um CategoryModelProps. A gente coloca aqui apenas a tipagem dos campos. Então, eu vou ter um CategoryMod, um Category de KeyString, o nome, KeyString, o description KeyString ou NULL, o isActive que é um boolean. E aí, eu posso passar aqui como um Generic esse camaradinha.

**[04:51]** Agora, vai fazer a total diferença aqui. Se eu tirar... E eu tinha passado errado, porque ele aceita, na verdade, um CategoryId, né? Então, agora, eu tenho autocomplete. Voltando para cá, ok. Então, aqui eu vou colocar um await aí sim, porque eu não quero retornar nadinha. Tá? Show de bola. Para o caso do BookInsert, a gente vai fazer um ThisCategoryModel. Lembrando que a gente sempre está pegando a referência da classe aqui, para não confundir que a gente fez um NULL nela. Aqui, eu posso passar um BookCreate. Ele já tem para poder criar vários, né?

**[05:37]** Então, na verdade, a gente pode pegar cada uma das entidades e fazer ali o mapeamento com o map, passando as informações. Então, aqui, a única diferença aqui de cima é que a gente tem o map. Então, para cada posição, ele vai fazer a transformação. Então, aqui eu coloco async e aqui eu coloco await também. Beleza. No caso do... Vamos fazer o update depois, porque a exclusão vai ser mais fácil. Ou a gente poderia fazer um FindById. O FindById... A gente retorna aqui uma categoria. Tem uma coisa que eu tenho que verificar aqui no nosso contrato de busca, porque aqui a gente pode retornar NULL, né?

**[06:30]** Então, vamos colocar aqui para deixar bem claro que eu não sou obrigado a pegar a categoria. Posso receber aqui NULL. Então, na hora de fazer a minha consulta aqui, eu vou fazer um find, categoria find, ou melhor, thisCategoryModelFindByPK, e a gente passa... o id aqui, o nosso categoria id. A gente está recebendo o id como parâmetro. Veja que ele vai falar aqui que a gente está retornando um category model, mas tem que ser a entidade, né?

**[07:15]** Então, eu posso colocar aqui o model é igual. E aí a gente retorna aqui um newCategory. A gente não usa o create aqui, porque não é operação de negócio. Então, eu passo todas as informações pertinentes. E aqui eu tenho que passar também. o async e a await. Então, vamos lá. O categoryId vai ser o próprio id que eu estou pegando lá. As outras informações a gente passa direto. A data, ele já pega ela no tipo date, não precisa fazer nada. Então, eu fiz aqui a minha transformação. Então, vamos dar uma separação aqui. Beleza.

**[08:01]** O findAll também é bem simples, né? A gente pode pegar todos os models. Fazendo um thisCategoryModel.findAll. Então, aqui, async. Await. E fazemos a conversão de cada model e a gente converte para a entidade, né? Então, faço ali um map. Converteu. Ficou de bola. Aqui embaixo já temos o getEnt também, que a gente tem que colocar ali, category, né? E agora restou aqui o update, o delete e o search. Eu vou deixar esses dois aqui para poder fazer na próxima aula que a gente faz junto aqui e discute também outras coisas porque tem um pouco mais de tempo.

**[08:49]** Então, sempre quando eu vou persistir, a gente está passando a entidade, convertendo para o model. Eu não preciso converter necessariamente para o model, tá? A gente pode fazer assim, um build. O método build, você passa os dados, ele cria a instância do model. Da instância do model, como ActiveRecord, eu posso fazer um save também, que seria uma outra opção, mas eu estou fazendo em duas linhas. Ele permite também que você faça um newCategoryModel, passa as informações, ele vai gerar o model e depois você faz o save também. Mas fazer aqui direto, você passa ali somente com o objeto puro, com as informações, ele já vai fazer a criação também, né? Já temos aqui basicamente o nosso repositório pronto. Então, bora lá continuar desenvolvimento, é isso aí.

**[09:36]** E até a próxima.

---

← [Sobre testes de integração e sqlite em memória](../m07-categoria-sequelize/f344-m07-a04-sobre-testes-de-integracao-e-sqlite-em-memoria.md) · [Criando repositório sequelize de categoria - parte 2](../m07-categoria-sequelize/f344-m07-a06-criando-repositorio-sequelize-de-categoria-parte-2.md) →
