---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio - CastMembers"
aula: 4
titulo: "Implementando a validação do Name"
duracao: "08:01"
status: transcrita
conteudo_id: 8850
video_id: "961d467b-44cb-4fcd-bb5b-2eae209364ab"
temas: []
---

# Implementando a validação do Name

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio - CastMembers](f336-m11-dominio-castmembers.md)

← [Iniciando a implementação da entidade CastMember](../m11-dominio-castmembers/f336-m11-a03-iniciando-a-implementacao-da-entidade-castmember.md) · [Escrevendo o teste do update](../m11-dominio-castmembers/f336-m11-a05-escrevendo-o-teste-do-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, sejam muito bem-vindos e muito bem-vindas a mais uma aula. E, bom, nessa aula aqui a gente vai partir, então, né? A gente fez aqui a implementação básica do nosso Cache Member. E, agora, a gente pensando nas regras. A gente tem cada regra de que o nome não pode ser vazio, né? Bom, aqui já não é Nullable, então, em tese já não vai ser nulo. Mas vamos começar com Nulo também. Então, bom, o nome não pode ser vazio nem nulo. E eu tenho que dar um exception, né? Um ValidationError. Validation... Na verdade, a nossa validação de domínio, eu acho que é um DomainException. Deixa eu pegar aqui. Então, EntityValidationException. Esse carinha que a gente precisa dar ali, né? Então, vamos lá no nosso Cache Member. Perdão, né? No Cache MemberTest. Vamos lá no Cache MemberTest. Cache MemberTest. Vamos fazer um segundo teste aqui.

**[00:46]** Eu vou aproveitar isso primeiro. Ah, na verdade, esse primeiro aqui, né? A gente acabou refaturando a fixture e não usou aqui. Vou só pegar aqui fixture. GetValidName. E fixture.getRandomCacheMemberType. Ok. Então, aqui já está pegando esses dois caras. Vamos só ver se continua passando, né? Se nada deu errado aí. Vou fazer esse refactoring. Boa, boa. Agora a gente... Vou copiar aqui mesmo, só pra ser mais rápido. Esse carinha aqui, ao invés de estar enchente agora, né?

**[01:33]** Eu vou falar o que eu espero, né? Eu espero que eu receba erro, né? ShowErrorWhenNameIsInvalid. Ok. Jogar erro quando o nome for inválido. É isso que eu espero que esse carinha faça. Então, vou pôr aqui. Agora, esse carinha já não vai ser um fact check. Eu penso em usar um theory. Theory. Ok. E aqui eu vou ter dois inlineDatas, né? InlineData. Opa, na verdade é attribute. Então, um inlineData vai ser vazio. Outro inlineData vai ser espaço em branco.

**[02:19]** Outro inlineData será nulo. Aqui ele está reclamando, né? Porque eu ainda não coloquei o que eu recebo. Então, vai ser string. Nullable. E vai ser aqui o name. Ok. Então, aqui, em vez de name, eu já não preciso gerar o name. E eu vou colocar o name aqui. CacheMemberName. É, já está aqui, né? Mas ele está reclamando aqui, né? Porque ele está falando que não pode ser nulo, né? Não é nullable. E eu vou dar uma exclamação só pra falar. Ó, esse cara vai ser sempre ok. Pode deixar passar. Mas na verdade não, né? Vai realmente ter um nulo aqui. Só que eu vou fazer isso só porque faz parte do nosso teste. Pra ele não ficar dando warning. Ok? Então, ok. Nesse cara aqui, eu vou criar uma action, né? Porque ele vai me jogar uma exception. Então, eu vou fazer var action igual a...

**[03:08]** Esse cara aqui. E eu vou esperar que essa action jogue uma exception. Então, eu vou fazer aqui... action.true Vai precisar, né? Jogar a exception. E qual exception que é mesmo? É a domainValidationException. DomainValidationException. Na verdade... Vamos ver lá só pra confirmar. EntityValidation, né? EntityValidationException. Deixa eu trazer aqui. Ok, usando a EntityValidationException. Action should true. Tem que jogar essa exception.

**[03:54]** E eu posso dar um withMessage aqui. WithMessage. E qual vai ser a mensagem que eu espero que ele traga, né? Vou fazer aqui o interpolation. E a mensagem que eu espero que ele traga é o nome, né? Que vai ser o nameof desse cara aqui. Eu posso até usar o nameof aqui também. Então, eu vou colocar aqui. Nameof. E aqui, esse nameof... Será o nosso... nameof do name, né? Então, vai ser nameof domainEdit. Na verdade, vai ser o nosso... Ah, eu pensei ali aqui. Mas não preciso colocar o nameof não, na verdade. Vou fazer assim. O name...

**[04:43]** Should be... Should not be, na verdade, né? Should not be... Empty or Null. Não pode ser vazio, né? Nem nulo. E é isso que eu espero. Que ele traga de mensagem. Ok. Vou tirar toda essa ultravalidação. E vou rolar esse carinha, então. Vamos rolar esse teste? Já. Vamos mostrar aqui o... Nossos três casos aí, do Theory. E ele... Todos aquele, né? Deu erro porque, pô... Falou que esperava que o exception fosse jogado. E nenhum exception foi jogado. Então, ele passou bonitão. Vamos lá no nosso... Nosso cacheMember. CacheMember. Então, aqui a gente vai validar, né?

**[05:30]** Vai acabar chamando o validate. Validate. E a gente cria esse carinha aqui. GenerateMethod.Validate. Ok. Vai ser private mesmo. Só que eu vou jogar ele lá pra baixo. Na verdade, eu vou jogar o construtor também aqui pra baixo. Deixar as propriedades em cima do construtor. Assim. Ok. E esse validate, o que ele vai fazer? Ele vai usar o domain. Validation, né? Domain. Validation. Vamos tentar desvazer aqui. Ponto. NotNull. NotNullEnt.

**[06:20]** E o nosso carinha. Que vai ser o nosso... Name. Name, vírgula, né? NameOfName. Opa. NameOfName. Então, ok. É isso que a gente precisa. Vamos ver se isso aqui vai... Opa. Se isso aqui realmente vai dar certinho. Como a gente precisa. Posso usar o expression aqui por enquanto, né? Tá somente um. E vai ser somente um mesmo. Então, o expression já resolve pra gente. E vamos rodar o teste novamente. Vou vir aqui e rodar esse carinha. Vamos ver. E bom. Ele quebrou. Ah, ele esperava que a mensagem fosse Name should not be empty or null.

**[07:07]** E a mensagem foi Name should not be empty or null. Does not. Bom. Ah, tá. O name não teve aspas, né? Vamos voltar aqui no nosso Cache Member Test. Acabei colocando aspa aqui, mas não. Não precisa. E agora já vou rodar os dois testes, né? Tanto esse quanto o último que a gente fez. Tá aí. Belezinha. Então, tudo passando, né? Tudo certinho. Tá validando o name também. Beleza? Bom, nessa aula aqui é isso. Na próxima aula a gente parte ali pra fazer também o update, né? Desse nosso... A raiz de agregação e identidade aí, né? Que ela também vai ter que atualizar os dados internos dela.

**[07:53]** Às vezes. Então a gente vai fazer um update pra ela na próxima aula. Beleza? Espero que vocês tenham gostado dessa aula. E até a próxima. Abração. Valeu!

---

← [Iniciando a implementação da entidade CastMember](../m11-dominio-castmembers/f336-m11-a03-iniciando-a-implementacao-da-entidade-castmember.md) · [Escrevendo o teste do update](../m11-dominio-castmembers/f336-m11-a05-escrevendo-o-teste-do-update.md) →
