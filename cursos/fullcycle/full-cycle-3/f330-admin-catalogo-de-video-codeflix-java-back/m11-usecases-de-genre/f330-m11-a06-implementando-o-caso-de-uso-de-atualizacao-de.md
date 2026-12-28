---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 6
titulo: "Implementando o caso de uso de atualização de genre"
duracao: "11:02"
status: transcrita
conteudo_id: 8705
video_id: "1e294c32-52ee-42a0-a8e0-ce75ba6b38bd"
temas: []
---

# Implementando o caso de uso de atualização de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Testes unitários do caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a05-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a07-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →

## Transcrição

**[00:00]** Olá sejam bem-vindos a mais uma aula e na aula de hoje a gente vai implementar o nosso caso de uso de atualizar um gênero né então o nosso teste está quebrado a gente vai começar criando aqui o package novo de update mas vamos remover esse create, ele vai criar na raiz do gênero e aqui no update a gente vai criar então o nosso comando, o comandinho ele vai ser um record class ele vai receber aqui string name, ele vai receber um boolean isActive e ele vai receber uma lista de string que são as categórias beleza e além disso tem o ag também que ele recebe aqui, então a gente vai receber esse cara, foi de bola, ele tem um estático, um método estático que se chama o if e recebe todos esses parâmetros então vamos lá, vou copiar esse cara aqui para facilitar, vou quebrar uma linha, vou colar ele aqui, vou sair tacando final em tudo legal, simplesmente return new update general command passando os carinhas aqui e aí a gente tem que, esse cara a gente pode receber o boolean né, que pode ser nulo diferente de nulo, uso isActive e dois pontos padrão true, legal, então esse cara já está funcionando aqui, a gente vai precisar fazer aquele esquema do asList

**[01:44]** então igual a gente fez para o create, então é um método privado que retorna uma string, asString e ele recebe o list de categoria id ids e retorna ids.map.getValue.list legal, deixa eu quebrar aqui a linha, beleza e aí aqui a gente vai asString vamos agora criar então o nosso update general output, ele também é um record class, só que esse cara a gente vai só trabalhar com o id tendo uma string, beleza, agora por último, e esse cara também tem uns métodos estáticos para facilitar né, então update output from final general a general, return new update a general.getId.getValue show de bola, agora a gente vai criar a classe abstrata do nosso caso de uso né, que é a abstração update general use case, legal, esse nosso cara ele é uma classe

**[03:25]** abstrada, ele tende de use case, recebe um update general command e retorna um update general output, vou copiar esse nomezinho aqui só para ficar fácil da gente vir aqui agora e criar o default update general use case, e aí a gente já coloca o stands aqui, vou quebrar uma linha aqui em cima, vamos deixar a implementação aqui embaixo e a command, legal, o que a gente tem que fazer aqui que vocês já devem saber de core salteado, injetar as dependências né, então final category gateway, private final general gateway, vamos criar o nosso construtor com, opa, com os dois parâmetros legal, vamos colocar final no parâmetro aqui e vamos quebrar uma linha e colocar final aqui, e aqui a gente coloca objects.requiresNoneNull, objects.requiresNoneNull, bacana, então já estamos quase lá com a implementação né, agora a gente precisa de fato implementar o nosso update né então vamos lá, vamos começar fazendo o destructuring igual a gente fez para o create, então acommand.id, generalid.from, e aí finalvar an id, legal, temos o nosso id

**[05:10]** aqui, acommand.name, então a gente tem aqui, finalvar an name, legal, agora o isActive, isActive, show de bola, e por último o categories, que a gente vai fazer igualzinho fizemos no create, que é toGeneralId, toCategoryId, passando a listagem, a gente cria um métodozinho aqui, que retorna categories.mapCategoryId from list, legal, e a gente muda o tipo de retorno para lista de CategoryId, show de bola, já estamos meio caminho andado, agora a gente começa a implementação, então primeiro de tudo, a gente tem que recuperar o gênero do nosso banco de dados né, acommand.id, e aí se o gênero não existir, a gente vai lançar o or else throw, né, com o not found, então se existir ele vai ter um agenera, se não existir, ele vai lançar um not found, como no updateCategory, a gente já tem, já tem esse cara, vamos simplesmente copiar esse métodozinho not found aqui,

**[06:50]** pra gente reutilizar aqui embaixo né, ficar com a mesma assinatura, a diferença é que ele vai receber um gênero, um id de gênero, e ele é um agregado de gênero, então or else throw, not found, unid, esse cara inclusive, ele pode ser um identifier tá, a gente não precisa especificar aqui que ele vai ser um genrid, um identifier assim já fica fácil até da gente usar, por uma próxima vez né, então beleza. Temos aqui então o nosso gênero né, então nessa instrução a gente tem o gênero, se não ele teria lançado uma exception e não estaria caindo aqui, então o que a gente tem que fazer agora é criar o nosso notification né, vamos criar porque provavelmente a gente vai usar porque agora a gente vai começar as validações né, então notification.append, validate, categories, e aí vai ter aqui ó, cadê, categories, então assim como a gente fez com a criação, a gente vai fazer a mesma coisa aqui, então vamos lá, cadê, create category for, beleza, beleza, aqui, tô de bola, então vamos colocar esse cara aqui, e a gente vai mudar o nome pra Ids, legal, calma que a gente ainda vai passar por um

**[08:31]** refactor aqui, então por hora vamos deixar, é a mesma lógica, não tem muito segredo, mas a gente vai refatorar esse código, validamos o Id, agora a gente vai vir aqui notification.validate, então agenera.update, passando todos os parâmetrosinhos que temos aqui, e ele vai retornar, ele retorna um gênero atualizado, mas como é uma implementação mutável do agregado, a gente não precisa assinalar pra mais nenhuma variável, a gente pode usar simplesmente, continuar usando o gênero aqui, e aí basicamente a gente vai fazer agora notification.hasError, então if notification.hasError, vamos novamente no create gênero use case, e copiar isso aqui, então se tiver could not update aggregate gênero, a gente até pode colocar aqui, %s, pra colocar o acommand.id, legal, então temos aqui o nosso notification, a gente até pode quebrar uma linha aqui, beleza, agora restou chamar então o nosso category, updateGêneroOutput.from thisGêneroGated.updateAgenera, então a gente vai chamar o método de update, o resultado do método de update a gente vai passar pro

**[10:15]** GêneroOutput.from, pra gente devolver pra quem está chamando. Vamos executar o nosso teste aqui, show de bola, então o nosso teste caminho feliz, agora está passando também. Espero que vocês tenham gostado, vejo vocês na próxima aula pra gente cobrir de cenários de teste o nosso updateGêneroUseCase, opa até peguei um type aqui, vamos, faltou o teste aqui, updateTeste, não pode, não é, tem que ter o teste aqui, isso aqui é uma classe de teste, então é isso, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a05-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a07-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →
