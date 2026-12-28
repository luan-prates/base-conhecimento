---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Categoria"
aula: 9
titulo: "Testes unitários do use case DeleteCategory"
duracao: "05:34"
status: transcrita
conteudo_id: 11395
video_id: "d711383c-81bd-4764-9f0d-a16ece4ffcba"
temas: []
---

# Testes unitários do use case DeleteCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Categoria](f337-m03-agregado-de-categoria.md)

← [Implementação do use case SaveCategory](../m03-agregado-de-categoria/f337-m03-a08-implementacao-do-use-case-savecategory.md) · [Implementação do use case DeleteCategory](../m03-agregado-de-categoria/f337-m03-a10-implementacao-do-use-case-deletecategory.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós iremos criar os testes unitários para o Use Case Delete Category. Esse Use Case, ele é um Use Case extremamente simples, bem mais simples do que aquele com qual nós trabalhamos na aula anterior. A única coisa que nós precisamos fazer é receber o ID da categoria e enviar esse ID para o repositório. Nem mesmo validações nós precisamos adicionar, uma vez que nós vamos definir o input com uma propriedade Guide que não é nullable, portanto, caso ao receber o request nós recebamos esse ID nulo, o próprio .NET no momento de serializar ele vai dar uma mensagem de erro, no momento na verdade de deserializar, que é transformar a String na nossa classe, numa instância da nossa classe.

**[00:49]** Caso o ID não seja informado, o próprio .NET já vai lançar uma exceção. Caso o ID seja vazio, ele seja um ID empty, não nos interessa muito, porque nós estamos criando esse Use Case simplesmente para a sincronização entre os bancos de dados. Então nós vamos ter ali ferramentas de monitoramento, nós vamos ter os logs, e não nos interessa muito enviar uma mensagem de erro bonitinha, até porque o usuário, ele não receberá essas mensagens de erro, isso é só para a sincronização entre os micro-serviços. Então vamos lá, vamos criar um novo diretório aqui dentro de Category, dentro do projeto Unit Test, e esse diretório ele será o diretório DeleteCategory, beleza, nós vamos criar uma única classe aqui dentro, será a classe DeleteCategoryTest, nós vamos colocar essa classe aqui como uma classe pública, nós vamos referenciar a nossa Feature através de uma Collection, e a Feature que nós vamos utilizar aqui é a Feature que está na pasta Common, nós não iremos criar uma Feature específica para esse método, para essa classe de teste, porque nós não temos necessidade.

**[01:59]** Então vamos lá, será o Category Use Case Feature, e agora nós conseguimos receber esse cara aqui através do construtor, então nós vamos simplesmente criar aqui uma propriedade privada, e nós vamos criar o construtor para nós recebermos essa instância. Ok, agora nós vamos partir para a implementação do método de teste, será um método assíncrono chamado DeleteCategory, nós vamos colocar os Facts, na verdade as annotations do XUnit, que é o Fact e o Trait, aqui no Fact nós vamos colocar um DisplayName, e vamos colocar o nome do método, Name of DeleteCategory, em Trait primeiro nós colocamos a camada com a qual nós estamos trabalhando, que é a camada de Application, e então o UseCase, que é o UseCase DeleteCategory, perfeito, aqui nós vamos criar uma variável chamada Repository, que nós iremos receber da nossa Feature, através do método GetNotRepository, que é o nome do nosso repositório, temos aqui um nome bem sugestivo, nós vamos agora criar uma instância no nosso UseCase, porém, como é de prática, como nós sempre fazemos, nós vamos criar um alias chamado UseCase, onde nós vamos referenciar FC, CodeFlix, Catalog, Application, UseCase, Category e DeleteCategory, ótimo, aqui nós vamos ter um erro, claro, porque nós não criamos ainda a implementação do UseCase, mas não tem problema, vamos referenciar aqui UseCase, vamos dar um new UseCase.DeleteCategory e

**[03:46]** vamos passar para dentro desse UseCase, Repository.Object, vamos criar um Input, então nós vamos lá, vamos criar um DeleteCategory Input e vamos passar um novo Guide, um Guide, New Guide, que é a única coisa que nós precisamos aqui dentro desse Input, agora nós já temos todo o Setup do nosso teste concluído, todo o Arrange concluído, vamos para o Ect, o Ect é um Await do nosso UseCase, vamos chamar o método Handle, passando o Input e um CancelationToken None, não nos interessa o retorno desse UseCase, na verdade, nós não precisamos retornar nada, porque o repositório não nos retornará nada, então nós teremos aí um retorno vazio, ótimo, o que nós precisamos testar aqui então, verificar, é se o repositório foi chamado corretamente, então vamos lá, Repository, Verify e aí o método que nós esperamos que seja chamado é o método DeleteAsync, nós esperamos que esse método seja chamado com o ID que nós enviamos aqui no Input, então nós vamos colocar Input ID e com um CancelationToken qualquer, vamos lá, isAny, CancelationToken, CancelationToken, ótimo, e agora nós vamos colocar aqui que esse método, ele deve ter sido chamado exatamente uma vez, sem mais nem menos, e é isso, o comportamento do UseCase DeleteCategory é exatamente esse, ele recebe o Input com o ID da categoria e repassa para o repositório sem fazer nada além disso, bom, na aula, na próxima aula nós iremos fazer

**[05:29]** a implementação do UseCase e verificar se esse teste estará passando, vejo você lá.

---

← [Implementação do use case SaveCategory](../m03-agregado-de-categoria/f337-m03-a08-implementacao-do-use-case-savecategory.md) · [Implementação do use case DeleteCategory](../m03-agregado-de-categoria/f337-m03-a10-implementacao-do-use-case-deletecategory.md) →
