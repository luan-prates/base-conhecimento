---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 4
titulo: "Refactoring no teste e no use case"
duracao: "05:44"
status: transcrita
conteudo_id: 8857
video_id: "c1d48b60-0334-426d-a0d6-9edc74d6d9da"
temas: []
---

# Refactoring no teste e no use case

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Implementando o use case CreateCastMember](../m12-use-cases-castmembers/f336-m12-a03-implementando-o-use-case-createcastmember.md) · [Testando o a validação de nome no CreateCastMember](../m12-use-cases-castmembers/f336-m12-a05-testando-o-a-validacao-de-nome-no-createcastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na tala 8, a gente vai dar para o segmento, né, e fazer um pequeno refactoring aí, né. A gente já fez o teste, a gente fez o use case, tá tudo passando bonitinho aqui. Porém, a gente vai fazer um pequeno refactoring, começando pelo nosso teste. Vamos vir aqui no teste. Cadê o nosso teste unitário? Opa! Teste unitário, pegar aqui o nosso Create Category, na verdade, né, perdão. Na verdade, perdão, né, é o nosso Create Cast Member, esse cara aqui. Foi o que a gente criou agora, né. Então, nesse carinha aqui, eu acabei pegando aqui o George Lucas, né, e o Cast Member Type Director. Porém, seria legal a gente trazer aquele método do Create Name, né, pra cá.

**[00:50]** E do Create Random Cast Member Type. Então, a gente vai fazer isso. A gente vai lá no nosso teste que a gente já fez ali de unidade, do domínio. Entidade, Cast Member, Cast Member Test Fixer, e eu vou trazer esses dois caras pra cá. Fechar esse carinha aqui, ok. E vou aqui na nossa fixer mesmo, e vou criar esses dois caras. Na verdade, eles podem ser até aqui, né, porque vai ser, vai ser meio geralzão. Esse cara aqui, né, vai ser genérico, então dá pra colocar eles aqui. Beleza? Fazer um Cast Member, fazer o Random também. Tudo belezinha aqui, então. Vamos voltar nesse cara, ok.

**[01:37]** Vamos voltar no nosso Create Cast Member Test, beleza. Então, aqui, em vez de ser George Lucas, a gente vai fazer fixer.getsValueName, ok. E aqui, vai ser fixer.getsRandomCastMemberType, beleza. Vai pegar o Member Type Randômico, belezinha. Então, aqui era pra isso, pra gente trazer os dados dinâmicos, né. E também, lá no nosso Use Case, vamos voltar lá no nosso Use Case. Aqui, Create Cast Member, ok, Create Cast Member. Esse cara, a gente pode aqui fazer, simplificar esse cara. Não simplificar, mas, na verdade, fazer uma extension, nem extension, né.

**[02:27]** Na verdade, fazer um método estático aqui, um método fábrica, um Factor Method aí, pra já criar esse Output, de acordo com um Cast Member, de acordo com a entidade de Cast Member. É o que a gente já fez em algum momento, mas vamos fazer aqui, só pra ficar mais claro. O que eu penso aqui é igual a gente fez nos outros, né. Eu venho aqui no Cast Member Model Output, ok. E aqui, eu crio um método, um public static, né. Esse método vai retornar o nosso próprio Cast Member Model Output. E ele vai ser um true, from, na verdade, né. From Cast Member, e aí ele recebe um Cast Member.

**[03:15]** Cast Member, opa, Cast Member, Cast Member. E o que ele retorna é esse cara aqui. Só que aqui, a gente vai ter que trazer, mas eu não sei se ele vai pegar, né. Ah, não vai. Eu vou, então, trazer o Domain Entity aqui, porque a gente está em uma Namespace Cast Member, né. Novamente, eu vou criar aqui um Domain Entity, e aqui vai ser o Entity. Ok, e aqui embaixo, o Domain Entity.CastMember. Agora, ele já conseguiu pegar, já conseguiu entender certinho. E aí, ele vai retornar um Cast Member aqui. Lembrando que aqui eu posso fazer assim também, né.

**[04:01]** Só dar um new, mas aqui só pra, na verdade, vamos assim. Só dar um new aqui e boa. E aí, ali no nosso useCase, createCastMember, a gente pode fazer apenas esse cara. Ponto, né, from. Ou, na verdade, não precisa do new aqui, né. É o método de status, então. From Cast Member, e aí eu passo o Cast Member. Cast Member. Ok. Vamos ver, então, vamos rodar os testes novamente pra ver se está tudo bonitinho. CreateCastMember, e também vou rodar novamente o teste do Cast Member, né, que ficou da última vez ali, ficou da gente verificar. Então, vamos lá, vamos dar um run nesses dois caras. E vamos ver, só esse refactoring aí, né, pra diminuir um pouco de código, facilitar a leitura ali no useCase.

**[04:47]** E lá nos testes pra dar uma segurança a mais, né, deixando os testes randômicos, né, cada vez com dados randômicos. Ok. Vamos lá, vai rodar. Passou tudo ali, passou tudo ali. Perfeito. É isso, então. Era só pra fazer esse refactoring aí, né, porque talvez vocês tenham visto lá, a gente colocou o fixture, mas nem usou o fixture, né, a gente ainda vai usar. Mas, enfim, facilitou aqui a leitura do nosso handle, né, esses métodos, factor methods, né, métodos fábricas, são bem legais pra facilitar a leitura, né, não precisa ficar escrevendo tudo aí em todos os lugares. E também, lá no nosso teste, né, do lado do nosso teste, a gente vier aqui, Cast Member, CreateCastMemberTest, né, a gente está passando dados randômicos a cada teste, então, vai dar uma segurança a mais, né, cada teste vai rodar um pouco diferente. Beleza?

**[05:32]** Bom, nessa aula aqui era isso, era fazer esse refactoring aí, nas próximas aulas a gente parte para os Corner Cases, ali do CreateCastMember, e já para o SessionSuiteCase. Beleza? Muito obrigado pela presença, até a próxima aula e abraçando. Valeu!

---

← [Implementando o use case CreateCastMember](../m12-use-cases-castmembers/f336-m12-a03-implementando-o-use-case-createcastmember.md) · [Testando o a validação de nome no CreateCastMember](../m12-use-cases-castmembers/f336-m12-a05-testando-o-a-validacao-de-nome-no-createcastmember.md) →
