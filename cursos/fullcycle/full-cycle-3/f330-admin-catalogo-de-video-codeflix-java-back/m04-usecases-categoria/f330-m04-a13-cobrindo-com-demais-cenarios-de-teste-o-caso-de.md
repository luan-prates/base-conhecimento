---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 13
titulo: "Cobrindo com demais cenários de teste o caso de uso de atualização de categoria"
duracao: "10:17"
status: transcrita
conteudo_id: 8347
video_id: "05086a2f-c634-4336-9ba0-8f85e394fb3a"
temas: []
---

# Cobrindo com demais cenários de teste o caso de uso de atualização de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Corrigindo a comparação do updatedAt com clone](../m04-usecases-categoria/f330-m04-a12-corrigindo-a-comparacao-do-updatedat-com-clone.md) · [Dica rápida hooks do junit usando o beforeeach](../m04-usecases-categoria/f330-m04-a14-dica-rapida-hooks-do-junit-usando-o-beforeeach.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais um vídeo. E na aula passada a gente implementou o nosso caso de uso de atualizar a categoria e na aula de hoje a gente vai cobrir esse caso de uso com os outros cenários que a gente falou que deveria ter aqui em cima e a gente acabou não fazendo. Então, bora pôr a mão na massa. A gente vai começar com essa aqui, teste, teste passando a propriedade inválida. Então, vamos lá no do create mesmo e copiar na cara larga o nome do teste porque não vai fazer tanta diferença. Então, vamos vir aqui, vamos copiar o nosso testezinho, vamos trazer pra cá. Deixa que eu colapsar e a gente vai olhar. Então, given an invalid name when calls update category, then should return domain exception.

**[00:49]** Então, should return um erro de domínio. Então, expect a categoria mais assistida, ok. Aqui agora é o update category common, a gente vai fazer o mesmo comportamento mocado daqui, ó. Então, a gente tem aqui esse cara, o id também, cadê? expected id, então a gente pode deixar aqui juntinho, expected id, beleza. E aí a gente vai passar o expected id aqui, então a gente já tem um cara válido.getValue, ok. Já temos um cara válido aqui, um comando válido. A gente vai passar pra ele, ele vai retornar o erro e o erro é name should not be null.

**[01:39]** A gente só precisa mocar aqui o nosso get por id, beleza. E a gente vai verificar que ele não chamou o update nunca, né. Lembrando que aqui é um N, porque eu quero fazer um assert genérico mesmo. Eu quero ter certeza de que não foi passado com nenhum parâmetro. Aqui a gente tá mocando, beleza. Bom, vamos executar pra ver o nosso teste de se tá passando. E passou com sucesso. Então, retornou um notification com a mensagem, beleza, esse teste já foi. O próximo teste atualiza uma categoria para inativa. Então, vamos copiar esse aqui mesmo. Vamos criar mais um aqui embaixo. O nome given a valid command.

**[02:27]** Vamos utilizar o mesmo padrão aqui, ó. Given a valid command with inactive. Vamos só até mudar aqui o nome, ó. Given a valid inactivate command when calls update category should return inactive category id. Ok, então, sendo que a nossa categoria está ativa. A gente não tem um assert aqui, mas vamos fazer aqui, ó. Um assert logo aqui em cima. Assertions.assert2 e category.isActive e assertions.assertNull e category.deletedAt.

**[03:27]** Na verdade, vamos fazer um assert antes de chamar o nosso teste, tá. É bom isso porque a gente garante que em nenhum outro lugar a gente mudou depois do assert, né. Ele já vai direto para o nosso caso de uso. Então, a gente garante que ele estava no que a gente espera. E aí, aqui embaixo, a gente tem que corrigir. Então, aqui embaixo, a gente espera o isActive é igual a falso. Aqui ele era true. O resto, ok, ok. E a gente agora espera que é non-null. Então, agora o deletedAt tem que vir preenchido. Vamos ver se está correto. Beleza, o teste passou também. Agora, qual teste falta mais? Então, teste atualizando uma categoria para inativa.

**[04:12]** Teste simulando um erro genérico. Então, vamos vir aqui, ó. Vamos copiar este carinha aqui. Vamos lá, para baixo. Vamos colar aqui. Então, give a valid command when gateway throws random exception should return a exception. Aqui ele... Vamos fazer o mesmo esquema aqui de cima. Então, eu vou copiar este cara. Vou trazer para cá. Então, agora a gente tem uma categoria. GatewayError. Vamos trazer o nosso update command aqui. Ele não é mais um creation, ele é um update command. O expectedId aqui. Então, vamos pôr aqui, ó.

**[04:57]** Final var expectedId e category.getId. Aqui, ó, o update. Então, quando chamar o método update, ele vai lançar um IllegalStateException. Vamos mocar o comportamento aqui do findById também. Vamos trazer ele para cá. Beleza. E aí, aqui é o update. Ah, este do verify, a gente pode usar o verify deste aqui de cima também. Não tem problema. A gente só vai corrigir aqui embaixo. Então, aqui embaixo ele é isNull. Beleza. Tá bom, já estamos corrigindo. isNull, a data de atualização. Ok.

**[05:42]** E ele vai retornar um erro ao lançar o update. Vamos executar o teste para ver se está correto. Beleza, o teste passou. E agora falta o nosso último teste, que é o teste do notFound. Então, vamos fazer o seguinte. Eu vou copiar, ó. Given a validName when calls updateCategory. Vamos copiar um testezinho aqui mesmo. E agora a gente vai passar ele aqui para baixo. Então, given a invalidId when calls update should return notFoundExcept.

**[06:36]** Ok. Então, vamos simular aqui que eu nem criei uma categoria no banco. Então, o id aqui, ó. Nem existe, vai ser 123. A gente vai passar aqui o expect id. Quando vier um category id.from expect id 123, a gente vai retornar um empty. E aí aqui, a gente nem precisa ter esse cara. A gente nem precisa ter esse cara. A gente aqui, a gente precisa tratar, né. Então, agora ele vai retornar. Inclusive, vamos ver como é que tá o notFound. Ele tá lançando uma exception notFound, né. Tá bom, então, vamos lá. Cadê? Aqui.

**[07:21]** Vamos tratar. Esse cara vai ser um assertTruth. DomainException.class. E aí aqui, FinalVarExactualException. Quebrar uma linha. Beleza. E aí a gente vai comparar o seguinte. AssertEqualsExpectedErrorMessage com o que veio de mensagem. Esse cara a gente vai criar aqui em cima. FinalVar. A gente já preenche. Beleza.

**[08:07]** Então, ele foi chamado uma única vez aqui no findById. E o update, ele não foi chamado. Então, aqui ele foi chamado zero passando um N. Beleza. E a mensagem de erro, vamos ver lá como é que a gente colocou a mensagem de erro. Então, é isso aqui. Vou até copiar esse cara aqui. Domain.getException. Na verdade é .getErrors. .getErrors.get0.message. Ah, tá faltando o errorCount, né?

**[08:53]** expectedErrorCount que vai ser igual ao size. E ele precisa ser errorCount 1. Então, beleza. Já temos os dois aqui. A mensagem de erro vai ser isso aqui. NotFound 1, 2, 3. A gente nem precisa formatar, né? Porque a gente já sabe. Ok. Então, vamos lá. Vamos dar um run. Vamos ver se o nosso teste vai passar. E passou também. Então, é isso. A gente cobriu a nossa classe com os testes pertinentes. A gente criou mais quatro testes aqui.

**[09:38]** Que é, se o nome vier inválido, ele vai retornar o domain exception. Que no caso é uma notification com erro. Se o givenEvalidNextCommand, ou seja, se vier um comando para inativar, ele vai inativar. Se vier um erro aleatório do Gateway, ele vai tratar. E se vier um invalid, ele vai retornar um NotFoundException. Então, a gente já está bem coberto aqui de testes, né? E já está ficando bem interessante os nossos casos de uso, hein? Está curtindo? Bom, espero que esteja. E vejo vocês na próxima aula.

---

← [Corrigindo a comparação do updatedAt com clone](../m04-usecases-categoria/f330-m04-a12-corrigindo-a-comparacao-do-updatedat-com-clone.md) · [Dica rápida hooks do junit usando o beforeeach](../m04-usecases-categoria/f330-m04-a14-dica-rapida-hooks-do-junit-usando-o-beforeeach.md) →
