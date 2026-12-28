---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 28
titulo: "Teste do List básico"
duracao: "10:41"
status: transcrita
conteudo_id: 8986
video_id: "aa75f623-1a3f-4ff8-9ae0-80dc4201e566"
temas: []
---

# Teste do List básico

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do NotFound no Update](../m13-infra-castmembers/f336-m13-a27-teste-do-notfound-no-update.md) · [Teste do List Vazio](../m13-infra-castmembers/f336-m13-a29-teste-do-list-vazio.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nesta aula aqui, a gente vai dar prosseguimento e parte aí da nossa listagem, né? Nosso ListCastMembers. Vamos criar aqui a nova pastinha. Já fizemos os testes do update, vamos lá. Nova pastinha, Add, New Folder, ListCastMembers, ok? Então, nesse ListCastMembers aqui, a gente vai fazer primeiro um teste da listagem simples, né? Esse aqui vai ser um pouquinho mais complexo aí dos testes que a gente vai fazer, mas também vai ser bem tranquilo. Vamos lá, ListCastMembersTeste, ok. Esse cara vai ser public.

**[00:46]** Vamos remover os usings que a gente não está usando. E aqui a gente vai falar qual collection que ele vai trazer, né? Vamos lá, Collection, NameOf, e aqui a gente traz o nosso CastMembersUseCaseBaseFixer. Opa! UseCaseBaseFixer. Esse cara aqui mesmo. Ok, CastMembersUseCaseBaseFixer, a gente pega esse cara, joga aqui, né? Private head only, private video only, ok, pega esse carinha, e vai ser um fixer aqui. Beleza, e aqui a gente vai ter um construtor, né, com esse cara, então, deixa eu só trazer pra cá.

**[01:40]** Na verdade, estranho que ele deixou assim, né? Mas vamos lá. Beleza. Esse cara aqui, ok. Então vamos lá pro nosso primeiro cara. Vai ser o fact, opa. Fact, né? E aí eu explanei esse fact aqui, vai ser SimpleList. SimpleList. Ele está bem simples, né? Aí, opa, na verdade aqui vai ser NameOf, NameOf, SimpleList. Beleza, SimpleList. E aqui, FactDisplayName, né? Eu vou também criar aqui um trade, pra manter ali como a gente fez. Primeiro cara aqui, vai ser Integration, barra, Application, ok.

**[02:30]** Segundo cara aqui vai ser ListCastMembers, traço, UseCase. Ok, até aqui. Vai ser um public, a gente sabe que vai ser async, task. E vai ser o SimpleList. Beleza. É isso aqui então. Eu vou só trazer o SimpleList aqui. Import, beleza. Importamos. E aí o que eu farei aqui vai ser. Bom, vou criar uma listagem, né? Vou criar uma lista de exemplos. E vou importar, na verdade vou salvar no meu repositório. Então vamos lá. Exemplos, igual, né? E aqui eu vou dar o Fixture. GetCastMemberExample, não.

**[03:18]** GetCastMemberExample, beleza. Aí eu vou adicionar esse cara, né? Vou usar um RangeDelayContext aqui. Vai ser um Fixture. CreateDelayContext. Beleza. Ok, então vou fazer esse RangeDelayContext aqui. Ponto, né? AddRangeAsync. E vou adicionar os exemplos ali. Vou dar um Await. E vou adicionar os exemplos ali. Beleza. Depois eu vou salvar esse cara, né? Await. Beleza.

**[04:06]** Bom, ok então, né? Já com os nossos exemplos salvos aqui no nosso banco. O que eu falei agora vai ser só criar o nosso UseCase. var useCase igual a new useCase.fish cast members Ele não vai achar porque eu ainda não tenho o UseCase aqui. Na verdade é useCase. Ok, eu não tenho esse cara, então eu vou trazer ele pra cá. using useCase igual a fullcycle.codeflix .catalogue application e aqui vai ser ListCacheMembers. Ok, então beleza. GetUsingCacheMembersList é o que eu precisava ter passado, né?

**[04:54]** Vou listar 10. Aqui agora ele deve estar reclamando, né? Porque falta o nosso repositório. Então eu vou criar um repositório aqui. Vai ser igual a new CacheMember Repositório Passando aqui um Isso mesmo, fixture renderContext e eu passo um true aqui só pra ele manter o estado da aplicação. True, beleza. Então aqui agora, né? Trago o nosso repositório. Que boa. Também eu vou criar um input Input igual a new useCase. ListCacheMembersInput Belezinha. E esse input aqui a gente vai passar a página, né?

**[05:46]** Eu quero a primeira página, quero os 10 itens não quero nenhum 10 itens não vou buscar por nada especifico também não vou dar um sort e ali a ordenação Posso deixar ascendente mesmo, é boa. Beleza. Então o que vai ser a minha action aqui? Vai ser var output, né? Ok, só esse carinha aqui que está meio errado CancellationToken 9, beleza. Eu vou deixar esse cara aqui CancellationToken Só ver aqui se a gente importou ele ImportMixingInference, ok. E aí ele vai me dar o output. Então o que eu preciso testar? Primeira coisa, pra ver se o output deu certo, eu vou verificar se o output realmente trouxe 10 itens, né?

**[06:38]** Então, OutputCacheMembersShouldHaveCount Na verdade Output.Items ShouldHaveCount 10 Ok, tem que ter uma contagem de 10 Também ele tem um total aqui Total, também tem que bater sendo 10 ShouldBe Aqui eu posso dar Examples Examples.Length .Count, na verdade, né? E aí ele fica dinâmico, né? O teste a gente já E aqui também poderia ser Além do Items aqui, o Page e o PerPage PageShouldBe Input.Page .Page Mas na verdade é um input minúsculo E o PerPage ShouldBe Input.PerPage Beleza E aqui eu posso dar um ForIt, né?

**[07:44]** Só pra ver se os itens estão certinhos Então Vamos aqui, né? Output .Items .ForIt Eu tenho que dar um ToList primeiro aqui, né? ToList Ok Então ForIt, né? Pra cada Output Item Eu vou Implementar a sorteção pra aquele Output Item Vamos ver se ele já vai saber que tem isso aqui Não Então, ok Pra cada Output Item eu vou pegar um ExampleItem Igual a Examples .Find, né?

**[08:40]** Example ExampleId Igual o nosso OutputItemId Primeiramente eu verifico ExampleItem ShouldBe Equivalente to OutputItem Daí ele já bate todas as propriedades ali Tem que ser equivalente a esse cara Beleza Então, ok Acho que é isso aqui Vamos ver se esse teste vai passar bonitinho TestExplorer Beleza Ali a gente tem um novo cara TestMembers Vamos olhar esse cara Run Vamos lá SimpleList E opa Quebrou, que ele quebrou aqui TestClass may only be defined as single public constructor Ixi, será que eu criei vários construtores?

**[09:44]** Vai Public DiscussMember Será que era a falta do public aqui? DiscussMember, a gente tem outro construtor aqui? Não, não temos, né? Esse cara chama DiscussMembersTest Vamos ver Será isso mesmo E belezinha E passou Então, tudo bateu aqui conforme a gente esperava Deu certinho E bom, essa aula aqui era a listagem simples Só desse batia Na próxima aula a gente faz a listagem vazia Só pra garantir que o vazio também está Não está dando nenhum erro E depois a gente parte para as listagens mais rebuscadas Com filtros e etc, beleza?

**[10:36]** Obrigado pela presença Valeu mesmo e até a próxima aula Valeu

---

← [Teste do NotFound no Update](../m13-infra-castmembers/f336-m13-a27-teste-do-notfound-no-update.md) · [Teste do List Vazio](../m13-infra-castmembers/f336-m13-a29-teste-do-list-vazio.md) →
