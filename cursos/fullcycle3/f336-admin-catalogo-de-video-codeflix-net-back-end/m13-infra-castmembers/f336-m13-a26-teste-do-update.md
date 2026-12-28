---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 26
titulo: "Teste do Update"
duracao: "10:38"
status: transcrita
conteudo_id: 8984
video_id: "9e06426b-0aa2-4448-a1ec-ea9cb88ec436"
temas: []
---

# Teste do Update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste de NotFound com Delete](../m13-infra-castmembers/f336-m13-a25-teste-de-notfound-com-delete.md) · [Teste do NotFound no Update](../m13-infra-castmembers/f336-m13-a27-teste-do-notfound-no-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai partir para o nosso próximo use case, o delete, a gente terminou os testes. Então agora o nosso próximo use case vai ser o update. A gente já tem o create, o delete, o get. E agora vamos criar aqui também o update. Update Cache Member, ok? Vamos lá. Update. Cache Member. Update Cache Member, belezinha. E vamos criar o Update Cache Member Test. Eu vou até copiar aqui para ficar mais fácil. Vou vir aqui. Add. New class. Update Cache Member. Test. Ok? Belezinha. Vamos lá. Eu vou ver aqui o que a gente não está usando. Esse carinha agora vai ser public. Já vou falar aqui o que ele vai usar.

**[00:46]** Vamos colocar aqui a collection. Collection ali com X unit. Name of. E aí vai ser Cache Member Use Cases Base Fixture. Esse cara aqui mesmo. Beleza. Aqui então a gente já sabe que ele vai ter um private, um region-only. Vamos lá. Private, region-only, um fixture. E aí a gente faz aqui o nosso construtor. Opa, na verdade construtor com parâmetro, né? Beleza. Transformar esse cara no expression. Dá aqui para baixo. E beleza. Bom, agora vamos fazer um fact.

**[01:32]** Vai ser simplesmente eu atualizar um item. Então vai ser bem tranquilo. Name of. Vou chamar de update mesmo. Update. Ok? Vamos colocar o trait aqui também já. Nosso trait. Na verdade aqui, novamente eu estou colocando errado. Display Name. Igual. Ok? E aqui vai ser integration. Integration barra application. Aqui, update Cache Member. Até aqui tudo certo. Update Cache Member. Trask Use Cases. E aqui a gente puxa. Public Async Task Update. Ok.

**[02:17]** Tudo certinho aqui então. A gente parte para os nossos próximos passos aí. Que vai ser o que? Para atualizar, primeiro eu vou precisar criar um item, né? Salvar ele no banco. Na verdade eu vou criar uma lista de itens. Salvar todos no banco. Atualizar um desses itens. E depois testar se esse um foi de fato atualizado. Então vamos lá. Primeiro criar uma lista de itens. Var examples. Vai ser igual a nossa fixture, né? Fixer.getCacheMembersList. GetExampleCacheMembersList. Ok? Com 10 itens. Eu vou pegar um específico. GetVarExample. Igual. O nosso examples. E na verdade o quinto item da nossa lista.

**[03:04]** Ok? Bom, vou salvar esses carinhas. Então eu vou criar um DBContext. Var. Na verdade. Vou criar um Arrange, né? ArrangeDBContext. Igual a nossa fixture. .createDBContext. Ok. CreateDBContext. Não vou passar nada, né? Para ele reconstruir o estado da aplicação. O Zerau sabe que é um novo. Então eu vou acabar salvando esses carinhas. Então nosso ArrangeDBContext. AddRangeAsync. E vou adicionar a torno da nossa lista. AddRangeAsync. E aqui eu vou adicionar ele depois. E vou dar um await nesse cara. Await. Ok. Bom, na sequência aqui. Eu vou salvar, né? SaveChanges. Vou dar um commit.

**[03:49]** E bom, agora a gente tem todos esses itens, né? Guardados ali. Então eu vou criar um novo aqui. Var. NewName. Igual, né? Na verdade eu vou gerar um novo nome. Então eu vou pegar nossa fixture aqui. Gerar um novo nome válido. GetValidName. Beleza. E também eu vou dar um var newType. Var newType. GetRandomCastMemberType. Ok. Então newName e newType. E são esses dois carinhas que eu vou atualizar, né? Então eu vou fazer aqui var, né? Agora. O nosso useCase.

**[04:36]** Var. Case. Igual a new. UseCase. UpdateCastMember, né? E aí eu passo. Na verdade eu vou criar aqui um DBContext já já. Mas aqui eu preciso trazer esse cara. Tá ali, né? Então vamos lá novamente. Using. UseCase. É igual a fullCycle. CodeFlix. Ponto. GetValid. Ponto. O nosso Application. UseCase. CastMember. Só que na verdade vai ser Update, né? UpdateCastMember. Beleza. Tá, agora. UseCase, né? A gente já tem aqui. Então ele deve estar reclamando porque tá faltando uns carinhas aqui, né?

**[05:21]** Falta Impositor e UnitOfWork. A gente vai criar aqui. Var. Impositor. Igual a. New. CastMemberRepository. E aí aqui dentro eu vou criar um novo, na verdade, né? Vou fazer o Fixer. Fixer. CreateDBContext. Passando True aqui pra ele manter o estado da aplicação. Ok? CastMemberRepository. Import. Ok? Também agora vamos trazer o UnitOfWork aqui. Var. Tá. UnitOfWork. Igual a New. UnitOfWork. Não é o repositório aqui, né? Ah, na verdade eu vou precisar do DBContext sim. Vamos lá. Var. Act. DBContext. Que vai ser igual ao nosso carinha aqui debaixo.

**[06:09]** Esse carinha aqui. Belezinha. E aí aqui eu vou dar um ActDBContext. E aqui também. ActDBContext. Ok. Só importar aqui o nosso UnitOfWork. Beleza. E aqui. Update. Use. UpdateCastMember, na verdade, né? Ele vai receber. Testado aqui o repositório, que é o nosso repositório. Belezinha. E aqui é o nosso UnitOfWork. Uou. Beleza. Então agora temos o UseCase e vamos também ter o Input, né? Var. Input. Igual a New. UseCase. Na verdade, tem o CastMember Input aqui. E eu recebo um Id, um Name e um Type. Então o Id, a gente sabe que é o nosso Example. Ig. O New Name e o New Type.

**[06:56]** Esse aqui vai ser o nosso Input. É isso. Então aqui eu vou fazer um Var. Output, né? Igual o Handle. Input. Então. Cancelation token, não é? Belezinha. E agora o que eu preciso ver? Se a saída, né? Tá certinha. Então eu vou fazer aqui um Output. ShouldNotBeNull. Acho que não tem um ShouldNotBeNull, né? É Should. NotBeNull. ShouldNotBeNull. Ok. Também preciso verificar se o Name alterou de fato. Output. Opa. Output. Ele vai me indicar se ele alterou pelo menos o Output, né?

**[08:00]** E agora vamos lá no banco de dados para ver se ele alterou no banco também. Então var item vai ser igual. E agora a gente vai acabar tendo que criar um novo... Ah, eu nem preciso, né? Eu posso vir aqui em Fixture. Na verdade, Fixture. CreateDBContext. Vou dar um True aqui para ele manter o estado. Ponto. E aqui eu pego o SketchMembers. Isso. Vou dar um Find aqui. E o Example ID. E aí ele vai me trazer o item, né? Que é o Example ID. Então primeiramente eu falo que o item... Ponto. Should not be null. Beleza. Também item... Ponto. O nome... Item...

**[08:45]** Ponto. Será que esse carinha aqui... É um item mesmo, né? É um SketchMember. Engraçado, ele não pegou o nome aqui. Name. Ah, é verdade. Acho que eu estava servindo. Name. Ponto. Should... Ah, acho que ele vai completar. Vamos ver. Should be new name. Ok. E também o type. Should be new type. Type. Should be new type. Ok. Vamos ver então se ele alterou. Isso aqui já vai nos falar se ele alterou também no banco de dados. Vamos quebrar esse carinha só para ele ficar um pouquinho mais vertical. Ok. Aqui ele está reclamando que pode ser nul esse cara.

**[09:34]** The entity found are null. Method has async overload. Ah, ele tem um async. Então find async. E aí a gente manda um await aqui. Wait. Beleza. Vamos ver se esse carinha está passando. Vem aqui agora então o nosso teste. Esse carinha que a gente criou ele vai ser o update, né? Então esse cara aqui. Update cache member. Vamos rodar esse cara para ver. Rodando. E beleza. Passou.

**[10:19]** Beleza. As instruções aqui todas passaram. Então beleza. Funcionou o nosso update conforme a gente esperava mesmo. E na próxima aula a gente parte então para o caso de também um corner case aqui, né? Que é o not found. Testar o not found aqui também. Só para fechar. E aí a gente fecha também o update. Beleza? Obrigado por estar comigo mais uma aula e até a próxima. Valeu, hein?

---

← [Teste de NotFound com Delete](../m13-infra-castmembers/f336-m13-a25-teste-de-notfound-com-delete.md) · [Teste do NotFound no Update](../m13-infra-castmembers/f336-m13-a27-teste-do-notfound-no-update.md) →
