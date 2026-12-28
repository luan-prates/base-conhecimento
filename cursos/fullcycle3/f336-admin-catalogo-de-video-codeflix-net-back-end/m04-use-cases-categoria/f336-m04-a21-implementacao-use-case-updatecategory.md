---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases - Categoria"
aula: 21
titulo: "Implementação use case UpdateCategory"
duracao: "14:14"
status: transcrita
conteudo_id: 7768
video_id: "5dfe2a84-e599-4698-b1d4-8b07a3603ea6"
temas: []
---

# Implementação use case UpdateCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases - Categoria](f336-m04-use-cases-categoria.md)

← [Teste do UpdateCategory](../m04-use-cases-categoria/f336-m04-a20-teste-do-updatecategory.md) · [DataGenerator do teste do UpdateCategory](../m04-use-cases-categoria/f336-m04-a22-datagenerator-do-teste-do-updatecategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, beleza? Bom, sejam muito bem-vindos, muito bem-vindas a mais uma aula. A gente vai continuar, agora a gente vai implementar o nosso Use Case do Update Category, que a gente começou na última aula, a gente fez os testes, o primeiro teste, o teste que dá certo. Agora a gente vai partir então para a implementação desse teste que dá certo. Vamos lá então, aqui está o nosso teste que a gente fez, aqui no Update Category, está belezinha. Está quebrando, na verdade não está nem buildando, porque não existem os carinhas ainda, nem o Update, nem o Input e assim por diante. O Update lá no nosso repositório, no contrato do repositório, e esses carinhas aqui, Update Category, Update Category Input.

**[00:47]** Então vamos lá implementar esses caras na nossa camada de Application. Aqui no Use Case, Category, vamos criar um novo carinha aqui que vai ser o Update Category. Add new Update Category. A gente vai começar criando o Input. Nosso Input vai ser o Update Category Input. Perfeito. Public, removo todo esse carinha aqui. E aqui a gente sabe que esse carinha vai ter algumas propriedades.

**[01:33]** Ele vai ter um id, que vai ser build. Opa, aqui não, volta. Vamos lá, ele vai ter aqui que é um id. Ah, perfeito, ele já trouxe aqui o id, então ok, vai ser um id. Ok, também vamos ter o name, um novo name que vai ser um string, string name. Também vamos ter uma string que vai ser a description, string. Description. Também vamos ter um booleano aí que vai ser o nosso isActive. isActive.

**[02:20]** Essas serão as propriedades que teremos. Ele está reclamando aqui, está verdinho, porque está falando que não é nullable. Então a gente vai precisar colocar no construtor. Então faremos isso, vamos colocar aqui no construtor. Belezinha, criou um construtor. Vamos só quebrar esse carinha para baixo, para que as propriedades fiquem antes. Ok, quebramos. Aqui também eu vou quebrar aqui para ficar mais vertical. Ok, então aqui beleza, veio o id, a gente colocou, a name, description. Tudo belezinha, bonitinho aqui. Vamos só colocar aqui esse carinha, as we request. E o return, conforme a gente falou, vai ser o output, o output comum.

**[03:06]** O category, model, output. Porque ele vai retornar o estado dessa categoria após essas alterações que a gente fez. We request data mediator, ok. Beleza então, esse aqui é o nosso carinha. Vamos para o nosso interface, a nossa interface aí. Então vamos aqui, new item. Vamos criar uma interface. Essa interface vai ser o iUpdateCategory. Ok, temos aí o iUpdateCategory. Vou colocar esse carinha no public. Vamos remover todo esse carinha daqui. Ok. Bom, esse carinha ele vai ser, vai ser somente para a gente utilizar aqui e implementar o iRequestHandler.

**[04:03]** RequestHandler. Que vai receber o nosso category, update, na verdade é update categoria, né. UpdateCategoryInput. E vai retornar o nosso category, model, output. Output. Vou só trazer ele e também dar use no mediator aqui. Perfeito então. A gente já tem aí a nossa interface também. Vamos criar o nosso UseCase de fato. Add class. Vai ser o nosso UseCaseUpdateCategory. UpdateCategory. Beleza. Vamos criar aqui a nossa classe.

**[04:51]** Esse carinha é public, beleza. Esse carinha aqui não tem. Ok. Aqui a gente fala que vai implementar de fato o nosso UpdateCategory. Precisa só marcar aqui para implementar. Implementamos. Beleza. Por enquanto a gente deixa aí com o NotImplemented mesmo. Vamos já colocar as dependências aqui, né. Que a gente vai ter um private read-only. CategoryRepository. Repository. Que vai ser o nosso repositório. Repositório. Na verdade é CategoryRepository, né. Fica mais expressivo. CategoryRepository. Ok.

**[05:37]** O nosso CategoryRepository. Vou dar use aqui. Também vamos ter o UnitOfWork. UnitOfWork. Vai ser o nosso UnitOfWork. Ok. Também traz. Colocamos aí o UnitOfWork e o ICategory. Vamos gerar um construtor que já injete esse carinha. Ok. Criamos aí o nosso construtor. Que já vai receber os dois carinhas e injetá-los. Daria para a gente fazer igual a gente fez da outra vez também? Daria. Inclusive vamos fazer, né. Acho que fica melhor. Fica numa linha só.

**[06:22]** Fica legal. A gente vai primeiro receber o Repository. E depois o nosso UnitOfWork. E aqui a mesma coisa. Repository. E depois o nosso UnitOfWork. Ok. Aqui a gente já recebe e já seta esses carinhas. O nosso UnitOfWork e o nosso Repository. Ok. Agora que temos eles. Eles, né. Vamos implementar o nosso carinha aqui. O nosso Handle. Ok. Bom, a primeira coisa que a gente vai fazer é de fato ver se a Category existe. E se existir precisa ver ela.

**[07:07]** Então vai ser um var Category igual ao H. E para isso a gente... Ah, ele já até mudou ali para Async. E aqui a gente vai guardar o Repository. Prazer, né. CategoryRepository.get. E aí para o get a gente vai passar o nosso Request.id. E também o nosso CancellationToken que está aqui. CancellationToken. Vamos passar esses dois carinhas. Beleza. E bom. O próximo passo. Aqui ele até coloca, né. Um if Category igual a NULL para dar um exception. Mas a gente já tomou a decisão de que o nosso Repository quem vai cuidar de dar o exception aí.

**[07:56]** Nesses momentos em que não encontraram a categoria. Então aqui a gente assume que a categoria já vai estar com a gente. Então já estando de posse da categoria. A gente vai dar um Update. Vou fazer Category.update. Porque a gente criou o método do Update, né. Vocês lembram lá da nossa agregação. Que recebe o nome e recebe o opcional description. Então vamos lá. Vai ser o Request.name. E Request.description. Request.description. Ok. E aqui tem um outro passo que é alterar se está ativo ou não. E a gente não tem um Update. E a gente não consegue setar diretamente o Exactive, né.

**[08:43]** Para ativo ou para falso. A gente tem que usar os comportamentos da classe ali, né. E os comportamentos da classe são Ative e Deactive. Activate, na verdade, e Deactivate. Então como a gente vai saber se a gente chamou o Activate ou o Deactivate? A gente vai primeiro verificar se o que veio no Request. O Request.exactive. Se é diferente do que a gente tem na nossa agregação. Category.exactive. E se for diferente, significa que eu preciso alterar, né. Então se for diferente, eu verifico novamente. If. Se o que veio foi para eu ativar e é diferente do que está, significa que está desativado.

**[09:29]** Então se o que veio for true, na verdade nem precisa, né. Se o que veio for true, vai ser Category.activate. E se o que veio for falso, na verdade é alto, né. Aí eu vou fazer o Deactivate. Category.deactivate. Ok? Então o primeiro if aqui, ele verifica, né. Se o Exactive que veio, né, do nosso input aí, for diferente do que a categoria tem hoje, é porque tem que alterar. Então se tem que alterar para Exactive, é porque eu tenho que ativar. Do contrário, eu tenho que desativar. Perfeito até aqui. Então agora o que eu preciso é chamar o nosso Repository. Eu já alterei, já alterei as informações, já alterei o status do ativo inativo ali, né, o ativo a falso.

**[10:17]** Então agora eu preciso chamar o Update desse carinha. Update. E vou passar a nossa Category, que agora já está com os novos dados. E o nosso Cancellation Token. Cancellation Token. Perfeito. E aqui, o urnofwork.commit. Para comitar de fato. Logo após comitar, o return vai ser o nosso Category Model Output. Então eu vou fazer return Category Model Output.from, que a gente já tem categoria, e eu pego a categoria que a gente tem, né. Ah, é verdade, né. No meu commit eu também tenho que passar o meu Cancellation Token. E bom, aqui eu percebi que o Update está vermelhinho, porque a gente ainda não implementou.

**[11:05]** Na verdade tem até alguns pontos aqui, né, que esse cara tem que ser aguardado, esse cara tem que ser aguardado, e esse cara tem que ser aguardado. Já estão todos com a Wait. Esse Update ainda não existe, a gente ainda não criou lá no nosso contrato, né. Vamos criar agora então. Então a gente vem aqui no nosso Domain. Vamos lá no nosso repositório genérico, né. O Igeneric Repository. A gente tem o Delete, tem o Guest, tem o Insert, e agora vamos ter o Update também. Então o Update vai ser bem parecido com esse carinha aqui, né. Vai ser um Task. Update. Essa Task, ela vai receber o agregado, que eu quero atualizar de fato, e um Cancellation Token, e aí vai de fato proceder com a atualização.

**[11:50]** Ok? Então se eu volto aqui no Update Category, é o que a gente fez. O Update vai passar o agregado de fato, que é para atualizar, e o Cancellation Token aí para apagar o nosso Cancellation Token. Perfeito. Então, em tese, isso aqui é o que a gente precisava e é o que a gente fez. Vamos ver se o teste vai passar agora. Na verdade, vamos rodar todos os testes para garantir. Bom, erro de Build, vamos ver. Não invocou igual Member. Update Category Output. Cancellation Note. Viewer used like a method. Use case. Ah, na verdade aqui é um nil, né. Eu acabei vacilando no meu teste. Ok. Aqui deu um nil. E aqui ele está reclamando, né, porque eu tomei um erro de Build. Então, vamos ver se o teste vai passar agora. Não. E aqui ele está reclamando, né, porque eu também não passei o Cancellation Token.

**[12:43]** Vamos passar o Cancellation Token. Cancellation Token. .9 Ok. Agora está certinho. Vamos lá. Rodar novamente o teste. Beleza. Passou, de fato. O que a gente esperava que ele fizesse, ele fez. Aqui, né, o nosso Display Name também ficou vazio. Vamos voltar aqui. Name of. E colocar aqui. Perfeito. O que a gente esperava que ele fizesse, ele fez. Que foi trazer o Output igual o que a gente passou no Input para ele alterar os dados. De fato, alterou. Chamou o Get. Chamou o Update. Chamou o Commit.

**[13:28]** E tudo certo. E retornou. Beleza? E bom, por essa aula aqui a gente vai, para não estender muita aula, a gente vai lá finalizar. Mas a próxima aula a gente vai fazer esse mesmo carinha. Só que aí eu vou trazer novamente aquele conceito do Data Generator. Para a gente gerar, na verdade, não só uma aqui. Gerar pelo menos umas 10 atualizações de categorias diferentes. Para ele ir atualizando. E nessa ir atualizando, a gente testar um range maior aí de situações. Beleza? Para a gente já garantir. E depois que a gente fizer esse Data Generator, a próxima parte que a gente vai fazer vai ser o caso de dar ruim. De receber aquele exception de que a categoria não foi encontrada também. Mas aí a gente fica para as próximas aulas e a gente implementa esses carinhas. Beleza? Espero que você tenha gostado. Até a próxima aula.

**[14:13]** Abração. Obrigado.

---

← [Teste do UpdateCategory](../m04-use-cases-categoria/f336-m04-a20-teste-do-updatecategory.md) · [DataGenerator do teste do UpdateCategory](../m04-use-cases-categoria/f336-m04-a22-datagenerator-do-teste-do-updatecategory.md) →
