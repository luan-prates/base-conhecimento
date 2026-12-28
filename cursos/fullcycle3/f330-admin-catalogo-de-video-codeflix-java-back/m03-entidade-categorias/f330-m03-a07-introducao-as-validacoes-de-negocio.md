---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade categorias"
aula: 7
titulo: "Introdução as validações de negócio"
duracao: "07:51"
status: transcrita
conteudo_id: 8272
video_id: "f470b764-e74e-4023-9c55-7925c94d4875"
temas: []
---

# Introdução as validações de negócio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade categorias](f330-m03-entidade-categorias.md)

← [Tornando a classe category um AggregateRoot](../m03-entidade-categorias/f330-m03-a06-tornando-a-classe-category-um-aggregateroot.md) · [Implementando o category validator](../m03-entidade-categorias/f330-m03-a08-implementando-o-category-validator.md) →

## Transcrição

**[00:00]** Fala pessoal, sejam muito bem-vindos a mais uma aula e na aula passada a gente conseguiu converter com sucesso a nossa categoria em um agregado e começamos a implementar o comportamento e as especificações, a modelagem estratégica do DDD aqui no nosso modelo de categoria. Agora a gente pode começar a avançar no tema, então o primeiro de tudo é que, voltando ao código, a gente ainda não está validando as informações, a gente só fez um teste dummy criando uma instância no cenário feliz, mas aqui na regra de negócio a gente tem algumas boas validações a serem feitas e como que essas validações vão ser feitas dentro do nosso DDD.

**[00:52]** Vamos aqui para o nosso diagrama de classes para eu explicar para vocês a forma que será validado, então basicamente o DDD ele dá várias abordagens para que você possa fazer validação de regra de negócio na sua entidade, a ideia é que a entidade contenha um método dentro dela, pode ser chamado de validate por exemplo, o qual ela vai dizer as pessoas que estão manipulando ela se ela está válida ou não, porque a validação de uma entidade não depende exclusivamente se um atributo está válido ou não, se um atributo é nulo ou não, a validação ela pode depender de uma combinação de atributos, ela pode depender de várias coisas, então normalmente validações não é algo tão simples, não é algo tão trivial, além de que as validações elas mudam constantemente no decorrer da vida do projeto e é por isso que no microserviço aqui do administrador do catálogo a gente vai implementar a validação separada da entidade, no mesmo pacote, mas numa classe separada, então a gente vai ter um CategoryValidator focado na validação da categoria, dentro da entidade Validator obviamente a gente vai ter um método validate que vai chamar o CategoryValidator, então sabendo como validar e ainda assim acoplado a nosso modelo, perfeito, e como é que vai ser esse CategoryValidator, então a grosso modo a gente vai ter uma classe abstrata chamada Validator que todos os validadores vão estender dela, e essa classe abstrata

**[02:37]** é justamente para que a gente possa dar um comportamento em comum pra ela, então primeiro ela vai receber como parâmetro um ValidationHandler, esse ValidationHandler ele é uma interface que contém alguns métodos desses descritos aqui, então apende, ele vai adicionar um erro, apende a ValidationHandler, então ele vai adicionar todos os erros de um outro handler, Validation, então ele vai receber uma implementação, uma Validation é uma interface, ele vai receber então uma lambda e fazer um catch de uma possível exceção, e ele vai ter outros métodos como por exemplo um GetErrors da vida, então esse cara ele vai ser uma interface que vai ligar as implementações, como a implementação do Notification, então aqui a gente vai incluir um outro padrão, que é o padrão do NotificationPattern, que é uma forma da gente ir incluindo todos os erros e armazenando em uma lista, para que a gente devolva todos os erros de uma vez para o usuário e não lance uma exceção a cada erro, então a gente vai dar uma informação mais completa do que uma informação quebrada, só que é claro, esse ValidationHandler por ser uma interface, ela vai ser dinâmica, então para os testes a gente pode colocar uma implementação aonde ele lance uma excepção, ou então uma implementação do Notification mesmo, então essa interface, esse jogo de interfaces e classes nos permite esse dinamismo, combinado?

**[04:02]** Então bora pôr a mão na massa e vamos começar primeiro com os TDD dos testes, antes de sair implementando tudo isso que foi passado, então nós vamos criar aqui um método Given, Uninvalid, NullName, when called newCategory and validate, then shouldReceiveError, como é que vai ser isso então? Se a gente passar aqui NULL, a gente viu lá nas regras de negócio que não pode ser NULL, então se a gente passar NULL aqui e criar uma categoria com NULL e logo depois chamar o Validate, que a gente ainda não tem, a gente deveria observar uma excepção, então vamos colocar aqui Assert, AssertTrolls, e aí vamos colocar Illegal, ou melhor, a gente vai criar uma exceção específica, DomainException.class, ao chamar o Validate, então a gente vai receber esse cara, e ainda o AssertTrolls retorna a exceção, então a gente vai receber FinalVar here, actualException, e a gente vai fazer um Assert, um AssertEquals,

**[05:52]** FinalVar, actualException.getErrors.get o primeiro, ele deve ser igual a um descritivo, então que será NameShouldNotBeNull, inclusive a gente pode colocar isso aqui para uma ExpectedErrorMessage, para que fique mais semântico o que a gente está esperando aqui de ErrorMessage, inclusive também a gente pode colocar AssertEquals, ExpectErrorCount igual a 1, a gente espera que só tenha um único erro aqui na nossa getErrors.size, então aqui a gente já tem um primeiro TDD simulando a chamada para o método Validate do ActualCategory, que ainda não existe, mas quando ele existir, a gente espera que a gente receba uma DomainException com uma lista de erros, com o tamanho de um erro, que vai ser o único erro que a gente tem aqui, e que a mensagem do erro, aqui faltou um .getMessage, que a mensagem do erro contenha essa descrição aqui, combinado? Vamos rodar o teste para ver que o TDD vai falhar, e ele

**[07:35]** falhou, é claro, porque a gente não tem essas implementações, e na próxima aula a gente vai começar a implementar para corrigir, para o próximo Lifecycle desse TDD, que é a correção do teste, e depois ver o que tudo está passando, combinado? Vejo vocês na próxima aula.

---

← [Tornando a classe category um AggregateRoot](../m03-entidade-categorias/f330-m03-a06-tornando-a-classe-category-um-aggregateroot.md) · [Implementando o category validator](../m03-entidade-categorias/f330-m03-a08-implementando-o-category-validator.md) →
