---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 10
titulo: "Testes unitários do caso de uso de atualização de categoria"
duracao: "11:21"
status: transcrita
conteudo_id: 8344
video_id: "e337d50a-1d2a-4575-8c62-c8c2ea596bfb"
temas: []
---

# Testes unitários do caso de uso de atualização de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Trabalhando com either e notification pattern no caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a09-trabalhando-com-either-e-notification-pattern-no.md) · [Implementando o caso de uso de atualizacao de categoria](../m04-usecases-categoria/f330-m04-a11-implementando-o-caso-de-uso-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E bom, na aula de hoje, a gente vai implementar agora o caso de uso de Updates. Aproveitar que a gente já tá com a mão na massa ali, com o Vavr, o Moquito. O melhor caso de uso que a gente pode implementar agora é justamente o do Updates pra gente reforçar esses conhecimentos apreendidos. Combinado? Bom, vamos começar então criando o nosso teste. Nessa primeira aula vai ser a dos testes. E aí na próxima aula, a implementação de fato. Então vamos criar aqui um packagezinho. Aqui ele tá sugerindo criar dentro de Category Creation, mas na verdade eu quero criar só dentro de Category. Um package chamado Updates. E aqui a gente vai criar o nosso carinha que vai ser o UpdatesCategoryUseCaseTest.

**[00:51]** Fechou. Assim como o do Creation, ele vai estar bem parecido, não tem muito segredo. E aqui a gente já até pode fazer a base que a gente fez no outro, mas seguindo o TDD. Então primeiro a gente sabe que a gente vai precisar do Moquito pra mocar. A gente sabe que em algum momento a gente vai injetar o default. Não vai ser o Create, vai ser o Update. A gente ainda não tem. E a gente sabe que quem vai injetar é o Moquito e o Gateway a gente já tem. Então a gente pode até já injetá-lo aqui com o Moq. E a gente vai criar quatro testes igual a gente fez aqui pro Create, que a gente deixou aqui.

**[01:40]** Vamos copiar esse cara aqui pra cá. Serão esses quatro testes. O teste do caminho feliz. O teste do passando uma propriedade inválida. O teste do atualizando uma categoria para inativa. E o teste do simulando um erro genérico vindo do Gateway. Bacana? Bom, vamos lá. Primeiro teste então. Vamos ver como é que tá aqui. Eu vou copiar esse mesmo nome. Eu vou colapsar o menu lateral pra gente focar aqui no centro, como sempre. Teste, vamos ver. Esse é o básico da mesma coisa que a gente vai fazer.

**[02:34]** Então, o que a gente vai declarar aqui como teste? Primeiro, final var expectedName. Então, o padrãozinho que vai ser filmes. Depois, expectedDescription. Vamos copiar do teste anterior. Acho que vai ficar mais fácil pra gente não ter que ficar toda hora replicando. Vou copiar esse cara aqui sem dó. Então, a gente tem os três caras. Agora a gente vai fazer o mesmo esquema. Vamos criar o updateCategoryCommand.with Então, aqui é o comando de atualizar.

**[03:22]** Aqui vai ter um parâmetro a mais, que é uma string, que é o id da categoria. Inclusive, tem um outro cara aqui. Então, teste atualizar categoria passando id inválido. Passando um id que a gente desconhece. Então, agora é o quinto teste aqui, importantíssimo. UpdateCategoryCommand.with Aqui a gente passaria uma categoria id. Vamos criar uma categoria. FinalVarACategory.newCategory Só que eu não vou usar os parâmetros.

**[04:09]** Eu vou criar uma categoria com alguns valores inválidos, que seria o que a gente quer atualizar. Então, vamos supor que aqui a gente quer como filme. Seria simulando um typo. É que a 10, ou melhor, sem descrição, nulo. E o isActive a gente pode deixar como true mesmo. Não é isso que a gente quer testar agora. Então, essa aqui é uma categoria já persistida. E aí a gente vai passar aqui pro nosso update, esses três caras. Então, o getId, passando só a string, getValue. A gente vai passar o expectedName, expectedDescription e expectedIsActive. Então, as três propriedades aqui.

**[04:56]** FinalVarACommand. Ok, temos o nosso comando aqui. Então, agora, o que a gente vai fazer? Pra facilitar, eu vou pegar esse id e vou colocar ele pra uma variável. Que ele ainda não existe ainda. FinalVarExpectedId. Vou jogar ele pra uma variável aqui. Esse cara é importante. E esse cara, eu vou jogá-lo aqui pra cima. Esse cara aqui a gente vai jogar aqui pra cima. Que é o mocado, uma informação meio mocada. A gente passa o id aqui. ExpectedId.getValue.

**[05:41]** Ok. Vamos dar prosseguimento. Então, o que a gente precisa agora? A gente meio que precisa mocar o comportamento do nosso teste. Por quê? Porque a gente tem chamada pra dois gateways, se a gente for lá pensar. O primeiro gateway é o find. Então, a gente vai encontrar por id essa categoria. Aí a gente vai atualizar, vai chamar o método update. E depois vai chamar o método update do gateway. Que é pra atualizar na camada de persistência. Então, a gente precisa mocar esses dois comportamentos. E como a gente já conhece a ferramenta pra isso. A gente vai simplesmente utilizar ela aqui. Então, moquito.when.categoryGateway.findById.

**[06:26]** E aí, que id vai ser? Vai ser moquito.eq. Então, vai ser... A gente tá passando um assert equals. Esse cara só vai retornar se for igual esse id que a gente tá falando aqui. E a gente vai retornar o quê? thenReturn optional.of aCategory. A gente vai retornar aquela nossa categoria. E aí a gente vai pôr um... Vamos importar estaticamente aqui. Vamos importar estaticamente aqui, porque a gente já conhece o moquitos. E aí ficou bastante claro, né? Então, quando chamar findById passando esse id. A gente vai retornar essa categoria aqui em cima. Depois disso, qual outro método a gente tem que mocar?

**[07:12]** O do próprio update. Então, a gente vai usar o n. Quando fizer o update, passando qualquer valor. A gente não tá se preocupando com isso agora. A gente vai depois ver no verify. A gente vai usar aquele outro cara que a gente já conhece, que é o returnsFirstArg. Beleza. Então, quando vier aqui o método update, a gente simplesmente retorna o que ele vier na entrada. Beleza. Depois disso, a gente pode chamar o nosso useCase.execute. Execute passando o nosso comando. E a gente vai chamar o get direto. Lembra que o nosso caso de uso, ele também vai retornar um either de notification ou de sucesso.

**[08:01]** Então, nesse caso, o caminho feliz, eu já vou retornar aqui o .get e actualOutput. Beleza. Depois disso, a gente pode já ir para os asserts. Então, assertions, assertNotNull, actualOutput e .id. Igual o do create, a gente vai retornar só o id. Então, também não vai ser nulo. E agora a gente vai chamar o verify do moquito. Então, moquito.verify. CategoryGateway times 1. Verifica para mim que só foi invocado uma única vez o findById com o eq e expectedId.

**[08:46]** Verifica que só chamou uma única vez esse cara. E verifica para mim que só chamou uma única vez o update. Passando aqueles caras que a gente já conhece, o arg.dat e updatedCategory. Então, eu vou colocar essa variável como updatedCategory. Vou até quebrar uma linha aqui para ficar um pouco mais fácil de enxergar. E aí a gente vai colocar aqueles nossos matchers igual a gente fez aqui. Vou até copiar ele aqui e a gente corrige agora. Então, vamos lá. O que a gente vai verificar aqui? Objects.equals, expectedName e o updatedCategory.

**[09:33]** Então, aqui a gente vai sempre comparar com a categoria atualizada, que é o que foi passado para o nosso gateway. Então, a gente espera que o nome seja esse. A gente espera que o nome seja igual ao que a gente está falando que deveria ser. E o executive também a mesma coisa. Além disso, aqui a gente pode mudar para um equals também. Então, expectedId igual ao getId que foi passado. Aqui, o nosso createdAt vai ser igual ao aCategory.createdAt. O nosso createdAt aqui da categoria que a gente persistiu previamente tem que ser isBefore aUpdatedCategory.getUpdatedAt.

**[10:32]** A gente está falando que essa categoria que a gente persistiu nesse momento tem o updatedAt de 0.1. Depois que a gente chamar o useCase de atualização, esse atributo updatedAt tem que ser alterado para a data mais recente. Então, a gente está falando que o nosso tem que ser antes do novo. Justo. E o deletedAt continua sendo nulo, porque a gente não desativou essa feature em momento algum. Bacana. Vamos rodar aqui o nosso teste. Ele vai quebrar, porque a gente ainda não tem as implementações. E a gente vai fazer a implementação agora na próxima aula.

**[11:18]** Combinado? Beijo em vocês. Até lá.

---

← [Trabalhando com either e notification pattern no caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a09-trabalhando-com-either-e-notification-pattern-no.md) · [Implementando o caso de uso de atualizacao de categoria](../m04-usecases-categoria/f330-m04-a11-implementando-o-caso-de-uso-de-atualizacao-de.md) →
