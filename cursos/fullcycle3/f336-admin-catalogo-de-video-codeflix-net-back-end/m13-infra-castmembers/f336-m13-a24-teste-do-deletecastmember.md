---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 24
titulo: "Teste do DeleteCastMember"
duracao: "11:15"
status: transcrita
conteudo_id: 8982
video_id: "0ea10a37-f2f9-4d49-83f9-e557dd3f3bdd"
temas: []
---

# Teste do DeleteCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do NotFound com GetCastMember](../m13-infra-castmembers/f336-m13-a23-teste-do-notfound-com-getcastmember.md) · [Teste de NotFound com Delete](../m13-infra-castmembers/f336-m13-a25-teste-de-notfound-com-delete.md) →

## Transcrição

**[00:00]** Fala pessoal, beleza? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E nessa aula a gente vai dar para o segmento, então. A gente fez aqui o GetCastMember Agora a gente vai partir então para o DeleteCastMember. É o UseCaseDeleteCastMember. Então vamos lá. A gente já está aqui no teste de integração, né? Só compactar essas carinhas. E criar aqui um novo... Uma nova pastinha que vai ser o DeleteCastMember. Então vou adicionar a pastinha, ok. DeleteCastMember. DeleteCastMember, ok. E a gente queria aqui a classe DeleteCastMemberTest. Vou adicionar a classe. DeleteCastMemberTest, ok. Belezinha. Essas carinhas vão ser public.

**[00:46]** Essas carinhas aqui a gente remove. Ok. E bom, vamos lá então. Nosso teste aqui a gente faz igual a gente fez da outra vez, né? Eu falo aqui que ele vai usar uma collection. Essa collection vai ser NameOf. E aí vai ser CastMemberUseCasesBaseFixer. UseCases. Vamos ver se ele traz aqui. UseCasesBaseFixer. Isso mesmo, ok. Então aqui eu já sei que tem um desse carinha aqui. Vai ser PrivateReadOnly. Esse carinha que vai ser o fixer. E a gente já gera aqui também o nosso construtor.

**[01:33]** Ok. Deixar ele na expression aqui. Belezinha. Bom, feito isso aí então vamos criar o nosso primeiro teste, né? Vai ser um fact e vai ser simplesmente o delete. NameOf. E aí eu vou postar um delete aqui mesmo. Esse cara aqui vai ser public. Vai ser assíncrono também, então eu já sei. Vamos ver, ele tentou criar uma aqui. Vamos ver se vai dar certo, se ele criou. Mas ok, deixa eu só chamar de delete. Aqui. Belezinha. Fact, né? NameOf. Delete. Ele não tá achando o delete, mas eu acabei de criar aqui embaixo. Mas talvez por causa desses outros erros. Mas aqui eu vou criar já o trait também. Trait. Primeiro aqui é integration barra.

**[02:20]** Aqui é o application. Integration barra application. E aqui é delete. Delete cache member as use cases. Ok. Belezinha aqui então. E delete, o que ele tentou fazer, né? Ele tentou buscar um id, create cache member. Depois deu um output, delete cache member. É, ele tentou fazer algumas coisinhas aqui. Não deu muito certo mesmo não. Então vamos lá. O nosso fact não tá conseguindo achar o delete aqui. Por que será? Vamos ver. Ah tá, é que não tem que ser direto, né? Na verdade aqui é display name. Display name, perdão. Ok. Agora então ele encontrou. E o que ele tinha que fazer? Bom, pra eu dar um delete primeiro eu tenho que cadastrar esse cara, né?

**[03:06]** Então eu vou fazer aqui o var, né? Example. Vai ser igual a nossa fixture. Get. Example. Cache member. Beleza. Get. Example. Cache member. Belezinha. Aí aqui eu vou salvar esse example. Cache member no banco de dados, né? Pra gente deletar. Então eu vou criar aqui um dbcontext. Var. Arrange. dbcontext igual a new. Opa, new não, né? Novamente, new. Fixture. Get. Na verdade create dbcontext, né? O compile está tentando, mas não está conseguindo prever muito bem o que eu preciso aqui. Então agora no arrange dbcontext eu vou salvar esse carinha, né?

**[03:52]** Então vamos lá. Arrange dbcontext. Add async. E aí eu vou adicionar o nosso exemplo. Exemple. Beleza. Vou dar um await aqui só pra ele esperar. Bom, adicionei então. Ok. Deu o await. Beleza. Uma vez adicionado, né? Agora eu já tenho o que eu dar o delete. Então o que eu farei vai ser criar um novo dbcontext, né? Que vai ser o dbcontext que eu vou usar, porque o meu delete ele vai precisar de dois caras novamente. UnitOfWorks e também do nosso... Além do UnitOfWorks ele vai precisar do nosso... O repositório, né? Pra pra gente dizer, né? Na verdade eu acabei invertendo. Ele vai precisar do repositório e do UnitOfWorks.

**[04:38]** Esses dois caras. Então vamos criar aqui. Mas primeiro a gente vai precisar do act. var act dbcontext. É o dbcontext que a gente vai usar no contexto do act ali, né? Então vai ser eu... Criar nossa ficha novamente. Create dbcontext. Eu passo o true pra manter o estado da aplicação. Ok. Então agora o repositório. Repositório. Vai ser igual a new. CacheMember. Repositório. Beleza. Eu trago aqui. Import, né? Então agora ele vai precisar de dois caras aqui. Um vai ser o nosso... Ah, na verdade o contexto, né? Somente um, cara. Não dois. Vai ser o act dbcontext mesmo. Que vai precisar de dois. Vai ser o nosso useCase. Então aqui depois do repositório. Eu tenho também o UnitOfWorks. Que vai ser new.

**[05:24]** UnitOfWorks. E aí eu passo também o meu context. Igual ele já tá prevendo aqui. Beleza. E aí eu dou import no meu UnitOfWorks também. E agora eu crio o meu useCase com esses dois caras. var useCase. Igual a new. DeleteCacheMember. Realmente passando esses dois. Porém ele não reconhece, né? Esse carinha aqui. Eu posso dar um import. Ele vai acabar trazendo a galera toda aqui. Mas... Falta uma parte, né? Então aqui eu vou fazer... Na verdade eu vou fazer... Pegar até aqui. Dar o useCase. new useCase. Ele não tem useCase. Então eu vou colocar aqui. using useCase.

**[06:10]** Igual esse cara aqui. Opa! O que eu vi? Nossa, ele copiou muita coisa além do que eu precisava. Vou tirar esse cara daqui. Deixa eu ver o que ele fez aqui. Apaguei esse cara aqui novamente. Acho que ele fez bagunça aqui. Vamos voltar aqui. Na verdade eu vou... Vou criar aqui mesmo. using useCase igual. Nossa, novamente. Ele pegou e colocou todo mundo aqui. Na verdade eu quero só o useCase. Não sei nem o que ele está fazendo aqui. Use... Eu acho que é o Copilot. Using useCase igual, né? Aqui eu posso colocar o Cycle.

**[06:56]** CodeFlix.catalogue. Catalogue. Ok. GetCastMember. Mas não é o GetCastMember dessa vez. É o Delete. DeleteCastMember. Beleza. Então eu vou usar o useCase aqui. using useCase. DeleteCastMember. Ok. E aí o input também, né? var input igual new useCase. DeleteCastMember.input Passando o ID do exemplo ID. DeleteCastMember.input Passando o ID, né? Do nosso exemplo ID. Belezinha aqui. var input. Ok. Então agora eu preciso...

**[07:41]** É realmente isso aqui. Só que eu preciso de um Cancellation Token. Cancellation Token. None. Belezinha. E bom. Feito isso. O que eu preciso verificar na sequência aqui. Ele não encontrou o None? Engraçado. Ah tá. Cancellation Token. Acho que eu acabei criando um arquivo daquele cara ali. Deixa eu confirmar. Não. Não sei o que eu fiz não. Aquele Cancellation Token estava escrito errado. Mas bom. Perfeito. Agora eu vou verificar o... Na verdade o output. Na verdade nem tem o output, né?

**[08:26]** Não precisa checar o output não. Só preciso checar se de fato ele excluiu do banco, né? E bom. Se ele não deu exception aqui. É sinal que o output... Não tem o output. É sinal que ele deu certo, né? Senão ele daria exception e a gente pegaria no teste. Mas aqui o que eu preciso verificar então. É apenas pegar... Eu vou criar um novo dbContext, né? Que vai ser assert. dbContext. Igual a... Vou novamente... Chamar nota fixa. Create dbContext. Dar True pra manter o estado da aplicação. Assert dbContext. Ponto. Cache members. Opa. Cache members. Ponto. Add no tracking. Ponto. To list. É isso. Pode ser. Aqui eu vou dar um var. List. Igual. Always. E aí o que eu preciso fazer?

**[09:11]** Bom. Pra checar se ele... Se excluiu. É só dar um list. Ponto. Should have count zero, né? Tem que contar em zero, né? Não pode ter mais itens. É só isso que eu preciso testar mesmo. Ok? Ah, aqui. Aquela hora eu criei uma clássica aqui. Poxa. Vacilo. Ok? Bom, vamos lá então. Vamos rodar o teste pra ver. Se eu venho aqui. O nosso carinha. É o deleteCacheMember. Agora vai ficar mais fácil da gente verificar. Eu vou rodar todos. E aí depois vai aparecer azulzinho, né? Aqueles que não foram rodados ainda. Então a gente vai conseguir identificar mais fácil. Os testes nossos que a gente tá criando. Vamos rodar todos aí pra ver como vai... Como vai rolar. E ver se tá tudo passando.

**[09:56]** Mas o nosso por enquanto é o deleteCacheMember. Esse cara aqui. Esse carinha que a gente tá testando aí agora. E aí a gente vê que ele deu um errinho. Vamos ver? DeleteCacheMember. Ele falou aqui... CacheMember tal. Not found. Ah, acho que é apenas... Ele não encontrou, né? Vamos ver aqui. ExampleId. Ok. E o exemplo que eu gerei. Eu vi no banco. Ah, verdade, verdade. Na verdade o teste aqui foi escrito um pouco errado, né? Eu acabei... Aqui no Arrange. Deveria ter dado Save Changes Async, né? Pra ele de fato comitar a nossa decisão de ação. Vamos rodar novamente o teste? Vamos ver aqui então agora.

**[10:49]** Vamos ver. E... Voilá. Rodando bonitinho então. O nosso delete agora também. A gente já fez o teste. A gente já esperava que tava funcionando, né? Mas só pra garantir. Fizemos o teste aí. Funcionando, belezinha. Então, bom. Próximo passo aí a gente vai testar também o Not Found no delete. Mas na próxima aula o pessoal não fica muito grande, beleza? Muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Teste do NotFound com GetCastMember](../m13-infra-castmembers/f336-m13-a23-teste-do-notfound-com-getcastmember.md) · [Teste de NotFound com Delete](../m13-infra-castmembers/f336-m13-a25-teste-de-notfound-com-delete.md) →
