---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 7
titulo: "Testando repositório sequelize de categoria"
duracao: "13:21"
status: transcrita
conteudo_id: 11541
video_id: "6c7f319f-f9d1-478e-8a22-6a42aaa64fab"
temas: []
---

# Testando repositório sequelize de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Criando repositório sequelize de categoria - parte 2](../m07-categoria-sequelize/f344-m07-a06-criando-repositorio-sequelize-de-categoria-parte-2.md) · [Criando mapeador para Categoria e o model do sequelize](../m07-categoria-sequelize/f344-m07-a08-criando-mapeador-para-categoria-e-o-model-do.md) →

## Transcrição

**[00:00]** Salve das beleza! Continuamos a nossa saga aqui no nosso CodeFlix, nosso admin do catálogo. Agora que a gente já tem o nosso repositório do C-Colize, nós precisamos testar. A gente não tem certeza, de fato, se ele está totalmente funcionando. Então, a gente vai trabalhar com testes integrados mais uma vez nessa aula. Então, bora lá para o nosso VS Code. Vamos começar criando o arquivo aqui, que vai ser o CategorySearching. Category, C-Colize, Repository.intspec. Até um detalhe que eu quero mencionar aqui nessa aula, que eu esqueci de falar nas outras. Esse intspec já está sendo contemplado aqui pelo SWC.

**[00:52]** Dessa forma aqui. Na verdade, eu nem coloquei, mas depois que a gente vai acabar colocando uma expressão regular, ele vai pegar aqui todos os arquivos, na verdade. Mas a gente vai depois colocar uma expressãozinha para ele poder pegar ali, se tem alguma coisa com o spec. Foi até bom que eu lembrei dessa parte. Então, vamos lá. A gente tem aqui o describe, com o nome do nosso repositório, e a teste de integração. Mais uma vez. A gente vai precisar de inicialização do C-Colize. Então, vamos copiar para cá, passando aqui o model.

**[01:39]** Porém, eu preciso criar a instância do repositório. Então, vamos pegar aqui o CategoryRepo. Aqui eu posso chamar ele de Repository. Vou colocar o tipo dele, então aqui vai ser a mesma história. Quando eu tiver o meu C-Colize lá tudo bonitinho, então eu gero a instância do meu repositório passando o meu model. E é aqui que eu posso justamente criar um mock, fazer alguma coisa, para poder fazer algum teste específico que eu queira. Então, vamos fazer aqui o nosso primeiro teste, que ele precisa inserir uma nova categoria. Então, o que eu tenho que fazer aqui?

**[02:25]** Gerar uma entidade primeiro. Vamos trabalhar sempre com a entidade aqui, para não ficar trabalhando com moda diretamente, não me interessa muito o model. Me interessa também aqui como ele está lidando com essa entidade. Então, eu pego aqui o meu Category.Fake. Hey, Category. Não tenho aqui nada específico para poder passar. Então, olha como o Test Data Builder me ajuda. Então, aqui eu vou inserir a minha categoria. Depois, o que eu preciso fazer para poder ver se está funcionando?

**[03:10]** Eu poderia usar o método Find, mas a gente não testou ele. Então, eu vou usar o meu Category.Model, para poder fazer um Find By PK, e a gente pode passar o Category.ID.ID. Aí, nós vamos ter aqui o Model como resultado, e a gente faz a aferição das informações. Então, a gente pode fazer ali um Expect Model. O que eu posso... Não, eu já quero fazer uma mais direta aqui, né? Então, a gente pode pegar, inclusive, fazer um 2JSON.

**[03:55]** Ele tem um 2JSON ali, fica fácil fazer, como a gente tem na nossa entidade também. Então, o Category.ID tem que ser igual a ID da entidade, o nome tem que ser o nome, a descrição. Tem o IsActive aqui também. Ele colocou errado. Ele está pensando que a gente está trabalhando sempre com objeto de valor, né? Pronto. E aqui faltou fechar. É sempre bom a gente conferir de uma forma ou de outra se, de fato, a nossa inserção aconteceu. Como que eu vou saber? Eu tenho que bater lá no banco de dados novamente. Então, eu não estava rodando aqui os testes, vamos rodar aqui o modo Watch. Pronto.

**[04:42]** Estou rodando somente esse aqui. Ah, tá, porque os outros não foram modificados. Eu sempre esqueço que o Jest faz essa verificação. Então, pronto. Então, a gente tem aqui os outros métodos, que é justamente fazer uma entrada de dados e fazer uma verificação. Eu vou passar aqui os testes que precisam ser feitos. Deixa eu pegar eles aqui na minha outra IDE. Eu vou jogar eles para cá e a gente discute.

**[05:27]** Eu vou sobrescrever, inclusive, esse que eu estou fazendo aqui. A diferença é que vai ter o FindById ali, né? Tá. Então, deixa eu fazer uma outra mudança aqui em relação a onde está agregado. Por enquanto, a gente vai chamar de Entidade. E aí vai ter um erro aqui em relação à categoria ID. Eu mudo para UUID. O que mais? Tenho Not Found Error. Esse Mapper aqui. Por enquanto, o caso do Search, eu vou deixar ele para depois. A gente vai ver os outros testes aqui.

**[06:12]** Então, aqui no Insert, eu já usei o FindById. Eu posso usar também o FindByPk, como eu mostrei ali. Inclusive, o FindByPk, conceitualmente, seria até melhor, porque a gente não testou ainda a busca, né? Deixa eu testar a busca. A busca por ID que está sendo testada aqui abaixo. Então, a gente está criando aqui a entidade. Passo ali a busca e vejo se está ok, né? Então, essa forma de comparar aqui é legal, porque a gente está fazendo o toJSON da entidade que nós acabamos de consultar com a da categoria que foi criada antes.

**[07:05]** Então, aqui eu estou fazendo com o Create. Aqui eu não estou usando o nosso teste da Era Builder. Aqui, na verdade, não importa qual tipo de dado está sendo criado. Esse teste aqui, eu vou até subtrair ele, porque não tem. A gente já testou ali em cima. Ele vai ficar pequenininho dessa forma. Agora, quando a gente quer testar a busca de um ID, então eu vou pegar ali. Primeira coisa, se eu passar um ID não existente, ele tem que retornar nulo, não pode acontecer nenhum problema. Depois eu crio uma nova entidade também, que não me interessa os dados dela, aqui.

**[08:02]** Vou inserir e depois vou fazer a consulta. Então, aqui é só a consolidação mesmo do FindByID. Implicitamente, se eu uso o FindByID aqui, eu estou fazendo o teste dele. Na hora que eu quero buscar todas, então eu vou ali e crio ou uma ou mais de uma. Vamos mudar aqui para o teste da Era Builder. Fake A Category. Build. Aqui eu estou inserindo uma. Se eu fizer um FindAll, tem que ter uma posição no Array que ele vai retornar. E a gente faz a comparação aqui dos dois. Aqui eu preferi usar o Stringify, porque tem um Array ali que eu quero comparar com outro.

**[08:47]** Mas a gente poderia pegar a posição 0 do que retornado aqui e fazer o tipo JSON, comparando com a entidade que a gente tem aqui também. Seria uma outra opção. Vamos até ver se tem algumas zicas nos testes aqui. Se algum teste não passou. Inclusive, a gente tem o teste da exclusão. Mas vamos continuando aqui. Então, a gente vai chegar na exclusão. O próximo seria o caso da atualização. Então, aqui também. Eu não me preocupo. Não tem nada a me preocupar com dados. É algo muito simples. A gente insere. Faz uma chamada de qualquer regra de negócio para poder fazer uma modificação.

**[09:33]** Aqui também a gente pode ser mais específico. Eu posso mudar todos os dados e ver ali se ele fez... Eu posso fazer, por exemplo, um EntityChangedDescription. E o EntityActivated. Enfim, a gente poderia testar fazendo um ToJSON dos dois lados. A gente consegue avaliar também. Eu sempre estou utilizando o FindById. Tem um detalhe do update que eu tenho que testar. Porque se a minha entidade não existir. Se eu chegar aqui e fazer um... Um CategoryFake. Vamos sempre usar o TestDataBuilder. Se eu pegar um ID qualquer. Inclusive, aqui a gente gera a entidade. Passa para o Update com ID não existente.

**[10:20]** Porque a gente não fez um insete. Então, ele tem que lançar esse erro aqui. Esse teste aqui é essencial. Ele precisa lançar um erro quando a entidade não existe. Eu gosto de testar primeiro o erro. Para depois testar o sucesso. A mesma coisa vai para a exclusão. Mas na exclusão a gente só passa o ID... Da entidade. Ele tem que lançar um erro de NotFound também. Caso ela não exista. E aqui ele está lançando... Na verdade, acho que é um erro. Por algum motivo ele está lançando... Quando a entidade está tentando ler. CategoryId não existe. A gente inseriu.

**[11:07]** Aí passa o ID. E depois faz a consulta. Vamos fazer um console.log. Em category. Ou melhor, em entity.categoryId. Ele tem o ID ali. Então, está sendo passado para cá. FindById está funcionando porque já foi testado em cima. É um erro estranho. Está falando aqui que não pode ler. Depois que eu fiz a inserção.

**[11:56]** Ah, não sei, eu esqueci algo aqui. Eu faço a consulta com a weight. Se não existe NotFound. E aqui faço a consulta baseado no ID. Que é o valor string que eu estou pegando. Então, está ok. O valor continua aqui, está sendo passado para cá. E aqui a gente está fazendo resolves com a weight. Isso aqui vai ser exatamente uma promessa. Eu quero ver se ele vai ser NULL. Achei o problema. O FindById mesmo. Olha só como o teste é importante. Porque aqui, se eu não consigo consultar nada. Se o model é NULL. Deveria retornar NULL.

**[12:43]** O que está acontecendo é que. Está chegando aqui nessa linha. E está tentando pegar a categoria ID de NULL. E isso não vai acontecer. Pronto, então. Todos os testes passaram. E a gente tem um console.log aqui, solto. Então, esses são os testes mínimos. A gente vai avaliando quando tem erro. Ou alguma informação pertinente. Às vezes, pode ser necessário que a gente use um Spy. Para poder avaliar alguma coisa. Mas o nosso repositório está inteiramente testado. Exceto o nosso método search. Então, vamos seguindo a nossa saga. É isso aí. E até a próxima.

---

← [Criando repositório sequelize de categoria - parte 2](../m07-categoria-sequelize/f344-m07-a06-criando-repositorio-sequelize-de-categoria-parte-2.md) · [Criando mapeador para Categoria e o model do sequelize](../m07-categoria-sequelize/f344-m07-a08-criando-mapeador-para-categoria-e-o-model-do.md) →
