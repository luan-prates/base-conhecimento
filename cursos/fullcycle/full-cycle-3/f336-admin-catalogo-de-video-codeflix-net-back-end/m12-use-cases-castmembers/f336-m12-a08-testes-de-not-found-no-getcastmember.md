---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 8
titulo: "Testes de not found no GetCastMember"
duracao: "04:27"
status: transcrita
conteudo_id: 8861
video_id: "a071cadd-8b19-412c-b46e-755b92f5d954"
temas: []
---

# Testes de not found no GetCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Implementando o GetCastMember](../m12-use-cases-castmembers/f336-m12-a07-implementando-o-getcastmember.md) · [Teste do DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a09-teste-do-deletecastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, na última aula a gente fez a implementação, né, do nosso GetCatchMember. Nessa aula aqui a gente vai partir, então, para fazer a tratativa do CornerCade de quando o Get aqui não encontrar, por padrão aí que a gente vem fazendo nas outras, nas outras, nos outros agregados, né, quando não encontra, o próprio repositório já lança a exception. Então, vai ser uma exception not found, que vai ser uma exception que a gente tem aqui, né, exceptions. De not found exception. Então, a gente manda esse cara aqui. Vamos lá no teste, GetCatchMemberTest, aqui no teste a gente testou, né, se deu tudo certo. Deixa eu fazer um novo teste, que vai ser o caso de dar essa exception.

**[00:45]** E esse teste, ele é bem simples, ele é só para garantir que a exception vai chegar aqui fora, que eu vou conseguir ver ela do lado de fora também, né, no meu UseCase, para garantir que futuramente, se alguém alterar, alguém não vai omitir essa exception e a gente acabar alterando o comportamento aí, e na verdade ter um efeito colateral de quebrar o comportamento esperado. Então, aqui vai ser o GetCatchMember, na verdade não vai ser, vai ser throw, na verdade throwIfNotFound. Found, throwIfNotFound, ok. ThrowIfNotFound, mas esse throwIfNotFound não é de fato um comportamento dele, então, a única coisa que eu vou realmente testar é se caiu uma exception, se eu soltei uma exception, se ela caiu por fora. Então, aqui na verdade eu nem preciso desse CatchMemberExample, esse setup aqui, o que eu vou fazer nele vai ser um throwsAsync em vez de em returns.

**[01:38]** Vou fazer aqui throwsAsync, aqui eu vou dar o tipo da exception, que vai ser uma, eu acho que ele vai conseguir pegar, se eu só passar ela aqui, e eu, é o NotFound, NotFoundException, exception, NotFoundException. Eu acho que eu preciso passar uma mensagem, e aqui vai ser uma mensagem só, NotFound. Eu nem vou testar essa mensagem, aqui vai ser só, só para estar aqui, eu vou testar só se realmente chegou a exception que eu esperava que chegasse.

**[02:24]** Então, ok, o input aqui também eu já vou criar um git qualquer, git new git, ok, e bom, use case, ok, e vou colocar ele para rodar. Aqui eu nem vou esperar o output, eu vou fazer apenas var action igual, assim, ok. Ah, vai ter que ser uma actionAsync, beleza. Então, eu só vou fazer aqui a verificação se vai chegar essa exception que eu esperava que chegasse. Eu venho aqui, coloco action.throwsAsync, e aqui eu passo a exception, não vou fazer muito, não vou verificar a mensagem, porque nesse caso aqui nem precisa.

**[03:11]** E eu verifico se chegou uma NotFoundException. Nesse momento do código, pode parecer que, poxa, esse código aqui é necessário, redundante talvez, mas na verdade eu estou garantindo que futuramente com a evolução do software, com a evolução do nosso use case, a adição de outras, enfim, mais linhas e etc, estou garantindo que o comportamento vai continuar igual. Quando der a NotFound lá no repositório, esse NotFound chega aqui, é isso que eu espero, ok. Bom, vamos ver então se esse teste vai passar. Run. Ok, vamos lá. E passando, ok, então, realmente a gente está recebendo aqui por fora o nosso erro, só que eu errei o nome, eu fiz NotFound, é NotFound agora sim.

**[04:05]** Mas perfeito, está passando também. Então o nosso teste aí do nosso GetCachedMember está fechado, né, a gente testou o Get quando tem, ele traz realmente, quando não tem, ele soltou uma exception que vai se traduzir em uma resposta de NotFound lá para o cliente final. Beleza? Bom, espero que vocês tenham gostado e até a próxima aula, hein. Valeu, abração.

---

← [Implementando o GetCastMember](../m12-use-cases-castmembers/f336-m12-a07-implementando-o-getcastmember.md) · [Teste do DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a09-teste-do-deletecastmember.md) →
