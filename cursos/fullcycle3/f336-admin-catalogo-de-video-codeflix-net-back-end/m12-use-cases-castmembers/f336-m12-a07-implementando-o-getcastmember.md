---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 7
titulo: "Implementando o GetCastMember"
duracao: "06:43"
status: transcrita
conteudo_id: 8860
video_id: "9c30f0b9-aab3-49ff-982a-d6c8d316f723"
temas: []
---

# Implementando o GetCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Teste do GetCastMember](../m12-use-cases-castmembers/f336-m12-a06-teste-do-getcastmember.md) · [Testes de not found no GetCastMember](../m12-use-cases-castmembers/f336-m12-a08-testes-de-not-found-no-getcastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai dar prosseguimento, a gente criou um teste ali do nosso getCastMember e agora a gente vai fazer de fato a implementação desse cara, né? Então, vamos aqui aqui na nossa camada de application, né? Criar o getCastMember Aqui a gente vai criar uma nova uma nova class que vai ser... a gente começa pelo input, né? Como sempre. GetCastMemberInput Ok, esse cara aqui, ele vai... na verdade, ele vai ser uma implementação de Request Request, que vai ter como output o CastMemberModuleOutput Ok, e Request vem do Mediator, né? Então, vamos lá, use o Mediator Esse carinha aqui, opa! Output Ok, esse carinha vem do nosso column, beleza. A gente pode remover tudo aqui que não usa Vamos colocar esse carinha público também, né? Porque as outras camadas vão precisar usar ele Então, public Bom, até aqui é ok, então Nosso getCastMemberInput aí, Request, belezinha Vamos, então, fazer... na verdade, a gente precisa aqui colocar, né? Uma propriedade dele Nossa, é o próximo gênero mesmo, que vai ser Guide, né?

**[01:25]** Que vai ser o nosso ID É esse, ok. Vou colocar no Constructor, só pra facilitar a nossa vida na hora de substanciar esse cara Constructor aqui eu posso fazer com Expression, mas vou passar pra baixo, né? Ok Bom, belezinha, até aqui. Vamos, então, lá para o nosso nosso Output também. Nós vamos criar a interface, então Add class. Na verdade, class não, né? Interface, ok Vai ser o eGetCastMember eGetCastMember, ok. Vai ser um cara public public. Eu posso remover todas as galera aqui Ok, o nosso eGetCastMember ele vai, na verdade, herdar, não, né? Implementar a interface e RequestHandler RequestHandler, que vai ter o Input, né? Que vai ser o GetCastMember Input, que já está aqui no próprio namespace E também vai ser o CastMemberOutput CastMemberOutput, na verdade, CastMemberModelOutput ModelOutput, beleza?

**[02:50]** E aqui também, UseImmediate Ok, então, bom, é isso, né? Vai receber um GetCastMemberInput e soltar um Get Na verdade, CastMemberModelOutput, belezinha, até aqui Então, vamos implementar de fato o nosso cara agora Vai ser uma classe Vai implementar o GetCastMember GetCastMember, ok. Esse cara vai ser public Public. Esse cara aqui a gente vai tirar Ok. Bom, e aqui, a gente vai falar que ele implementa, né? o eGetCastMember Implementando aqui, ele vai ter que ter a nossa implementação do handle E o handle vai receber esses dois caras, belezinha?

**[03:44]** Belezinha? E aqui não vai dar exception não Na verdade, eu vou ter aqui um Private, withOnlyCastMember Repository, na verdade, a interface desse cara, Repository Vai ser o meu Repository Beleza. Vou botar ele pra cá E aqui no meu handle, o que eu farei, né? Vai ser var CastMember Igual a meu Repository.get Aqui, eu posso passar o Request mesmo, Request.id E o meu CancelationToken Aqui eu não preciso me preocupar ainda com qualquer regra Algo assim, né? Porque também a regra de não encontrar A gente sabe que vai estar lá dentro do Get Então, aqui eu só preciso retornar esse cara Então, eu vou dar o return Vai ser o CastMember OutputCastMemberModule Output.

**[04:57]** E aí eu tenho o FromCastMember E aí eu venho aqui e passo pro CastMember Esse cara, ele vai precisar de um await aqui Await, por isso que ele está dando erro ali Ok. E esse carinha aqui também precisa de um async Agora está tudo certinho. Perfeito, então é isso Vou pegar o CastMember lá pro repositório E vou retornar ele mapeado pra Nosso DetailedOutput, né? O nosso CastMemberModuleOutput Que é o DetailedOutput dos UseCases Referentes a CastMember Ok. Aqui está falando que a gente não instanciou Então vamos criar aí o nosso construtor Opa! Retorna E aqui eu vou receber um carinha chamado Repository Por injeção E vou fazer o Repository ser igual ao Repository Belezinha Isso aqui eu posso fazer uma linha só Bom Perfeito. É isso, né?

**[06:04]** Acho que o nosso GetCastMember realmente é isso aí Vamos ver se vai passar o teste Vamos ver se está realmente como a gente pensou Está lá. Passando bonitinho Realmente se trouxe, mapeou Então é isso Essa aula aqui era a implementação do nosso GetCastMember Na próxima aula a gente faz o CornerCase Só pra verificar se realmente A exception de NotFound está chegando Lá pra fora, né? E aí fechou. E aí a gente parte Pro nosso próximo UseCase, beleza? Bom, obrigado por estar comigo mais uma aula E até a próxima, hein? Abração. Valeu!

---

← [Teste do GetCastMember](../m12-use-cases-castmembers/f336-m12-a06-teste-do-getcastmember.md) · [Testes de not found no GetCastMember](../m12-use-cases-castmembers/f336-m12-a08-testes-de-not-found-no-getcastmember.md) →
