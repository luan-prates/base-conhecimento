---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Categoria"
aula: 15
titulo: "Domain Validation: NotNullOrEmpty"
duracao: "10:06"
status: transcrita
conteudo_id: 7670
video_id: "0ea90463-02c0-4b0e-bf46-8e5173e708ff"
temas: []
---

# Domain Validation: NotNullOrEmpty

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Categoria](f336-m03-dominio-categoria.md)

← [Domain Validation: NotNull](../m03-dominio-categoria/f336-m03-a14-domain-validation-notnull.md) · [Domain Validation: MinLength](../m03-dominio-categoria/f336-m03-a16-domain-validation-minlength.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. Nesta aula, a gente vai continuar a criação da nossa Domain Validation, que é uma clássica que a gente vai estar utilizando para facilitar a nossa validação de agregações, entidades... É uma validadora de domínio que vai ser bem útil. Beleza? E, bom, na última aula, a gente criou aqui a questão do NotNull, né, para validar quando não for Null. Quando for Null, jogar exception. Então, eu vou remover já esse NãoSerNull aqui, porque já fizemos. Só que vocês veem que ele está avisando aqui, né, reclamando que, poxa, esse string aqui não está falando que pode ser Null e está recebendo Null. Então, eu vou só colocar aqui o ?, realmente, para avisar aqui, né, para fazer Nullable, né, a string ser Nullable. E aqui também o NotNull aqui, o Value, também está reclamando. Então, como a gente vai escrever o teste, a gente vai nessa carinha aqui e só avisar que esse object é Nullable também.

**[00:52]** Ok, perfeito. Bom, como a gente fez uma pequena repaturação lá, sempre é bom a gente rodar o teste novamente. Vamos ver se continua tudo ok. Bom, tudo certinho. Beleza? E a nossa próxima validação é a questão de NãoSerNull ou Vazio. Então, a gente até já tem um teste que a gente fez algo parecido, né, lá testando a categoria. Mas, bom, vamos escrever aqui novamente. Eu vou começar escrevendo... Primeiro, eu vou escrever o teste que barra a validação, o teste que tem que lançar exception. Beleza? Porque aí fica mais fácil, né? Na última aula a gente fez invertido, só para mostrar uma outra maneira. Mas vamos começar pelo que dá o erro mesmo, pelo caminho que não é o caminho feliz. Beleza? Então, aqui o public void vai ser o NotNullOrEmpty, true and empty.

**[01:47]** Se for vazio, tem que dar exception, né? Então, vamos lá. Bom, ok. Então, esse carinha a gente já sabe que vai ter um theory, né, porque é NotNullOrEmpty. Então, em tese a gente vai ter três testes. Um teste é a string vazia, sem nada, a string com espaço sem brancos e nulo. Então, eu vou colocar, já que ele recebe nulo aqui. A verdade é que ele recebe uma string nulo, que vai ser o target. E o nosso domenio validation vai executar em cima dele. Ok? Então, a gente vai colocar aqui também. Validation.NotNullOrEmpty. Executando em cima do nosso target.

**[02:34]** E também vai passar o valor aqui, né? A gente pode passar, vamos fazer um inline com os dois campos também. A gente pode passar aqui o valor também. Então, aqui vai ser tanto o target. Ah, na verdade, não precisa. Vamos por aqui. FieldName. Bom, FieldName, ok. E, bom, o target aqui, como a gente vai... Esse é o que vai dar ruim, esse carinha vai dar ruim. Então, eu vou fazer isso aqui ser uma action. Action, ok. Vou quebrar aqui só para ficar mais fácil de ver. Esse aqui vai ficar grandinho de qualquer jeito, mas vamos lá. E eu preciso ver se a action joga um exception. Então, should throw exception.

**[03:24]** Should throw. E aqui eu passo qual é a exception. Ah, ele não está pegando. Ah, tá. É que o action aqui, eu coloquei o action como direto, né? Na validação. Mas, na verdade, eu tenho que colocar o action como sendo uma lambda. Então, agora sim. Action, should throw. E qual o tipo de exception? Vai ser exatamente igual. EntityValidationException. Então, a gente coloca o withMessage. Vai ser qual a mensagem. A mensagem vai ser exatamente o que está aqui. FieldName. FieldName should not be null or empty.

**[04:12]** Então, o FieldName não pode ser nulo nem vazio, ok? Então, certinho. O teste aqui já vai fazer essa validação. Só dar uma quebra de linha aqui para separar, né? O StripAway, o ArrangeActionAssert. Ok. Então, o FieldName should not be null or empty. Certinho. É o que a gente precisa validar. Precisa dar essa exception. E certinho. Vamos só, então, fazer aqui o teste também. Fazer o cabeçalho aqui, né? Que é um Fetch. Ah, na verdade, esse aqui vai ser um Theory, né? Theory. Esse Theory vai ser o DisplayName. Exatamente o nome dele.

**[04:59]** NameOf. Vai ser o nome dele. E também o Trait. Bom, o Trait eu vou copiar aqui de cima, que vai ser exatamente igual. Que é um Domain, DomainValidation, Validation. Esse carinha está dando erro aqui, porque não existe esse carinha, né? NotNullOrEmpty. Então, bom, nosso teste não vai rodar, como já sabemos. Vai dar erro de não existir ali. DomainValidation.ResultContainer. E TheoryMatchesMustHave.TesteData. Ah, é verdade. A gente tem que colocar os dados aqui. Então, essa parte a gente já consegue fazer. InlineData. O que vai ser o primeiro teste? Vai ser String vazia. O segundo teste vai ser um String com alguns espaços em branco.

**[05:47]** E o terceiro teste vai ser Null. Ok. Então, perfeito. Bom, o teste está vermelho, não está rodando, né? A gente já sabe porque isso está com problema. Então, vamos lá implementar esse carinha. Eu vou acabar fazendo nos mesmos molds deste outro que fizemos. Que vai ser NotNullOrEmpty, né? NotNullOrEmpty. Bom, agora eu já sei que vai vir um String, né? Porque o vazio é somente para String. Pelo menos o objetivo deste teste aqui é para String, realmente. Então, vamos colocar a String aqui. Ela pode vir Null também. StringFieldName. Beleza. Então, na verdade, para esse Target, a gente vai utilizar o próprio carinha do String.

**[06:36]** IsNullOrEmpty. IsNullOrWhiteSpace, na verdade. E a gente passa aqui o nosso Target. Então, se for Null ou Espaço em Branco, a gente vai falar, o FieldName, ShouldNotBeNullOrEmpty. ShouldNotBeNullOrEmpty. Porque é vazio o Espaço em Branco, pelo menos para mim, né? Quando eu falo com outros devs também, o Espaço em Branco também é vazio se tiver só o Espaço em Branco. Ok? Então, ShouldNotBeNullOrEmpty. Vamos ver se o nosso teste vai passar. Agora tem aqui a OnTree, tem os três dados que a gente quer testar. Vamos ver. E passando. Passou tudo bonitinho. Ali quem esperava que desse exception, deu exception de fato.

**[07:23]** Ok. Vamos voltar lá então agora e fazer um carinha que vai passar, né? Que vai dar certo. Então, eu vou aproveitar esse cara até aqui. Colar ele aqui. E esse domenio aqui, ele vai receber, na verdade, o nosso... Vamos colocar uma String aqui. var target vai ser igual a... Vamos pegar o faker mesmo, vai ser o faker commerce... Fazer exatamente igual. Commerce... Commerce.productName ProductName. Vamos pegar o nome de produto aqui. Bom, o nome de produto, ele não é vazio e nem espaço em branco. Isso com certeza não será. Bom, ele está reclamando o target aqui apenas porque a gente recebe um target aqui.

**[08:11]** Então, eu vou tirar. E esse target vai ser o que eu vou passar aqui. Target. Ok, if you name. E neste caso aqui, eu tenho algum conteúdo aqui. Então, é para ele não dar a exception. NotTrue. Eu nem preciso passar. Só falar que ele não deve dar a exception já vai ser o suficiente. Então, é isso. E bom, perfeito. Ah, a gente tem que salvar o nome. NotNameOrEmpty. Ok. Só para avisar que esse aqui é o que passa. E vamos colocar aqui o cabeçalho. É um fact este. Então, fact. E o nosso display name vai ser o nome dele. NameOf. E vamos pegar ele aqui. NotNameOrEmpty. Ok.

**[08:56]** Vamos colocar também os nossos traits. Traits. Que é? Domain. A gente continua testando coisas do domaim, do domínio. E aqui vai ser o nosso carinha. DomainValidation. E Validations. Validations. Que é o que a gente colocou de cima. Ah, na verdade, Validation é no singular. Validation. Ok. Bom, então temos aí NotNameOrEmpty. Ele vai pegar, gerar o nome do produto. Vai colocar esse nome de produto no NotNameOrEmpty na hora que ele for executar. E não tem que dar exception a essa execução. Beleza. Vamos ver se passa. Este aqui é o carinha novo que a gente colocou. Mas vamos rodar todos.

**[09:41]** Só para garantir. E bom, todo mundo passou. O que deveria passar ok, passou ok. Os que deveriam dar exception, deram exception. Beleza. E bom, por essa aula a gente fez o NotNameOrEmpty. E é isso por essa aula. Na próxima aula a gente vai para aquelas questões de máximo de caracteres e mínimo de caracteres. Beleza. Espero que vocês tenham gostado. E até a próxima aula. Abração.

---

← [Domain Validation: NotNull](../m03-dominio-categoria/f336-m03-a14-domain-validation-notnull.md) · [Domain Validation: MinLength](../m03-dominio-categoria/f336-m03-a16-domain-validation-minlength.md) →
