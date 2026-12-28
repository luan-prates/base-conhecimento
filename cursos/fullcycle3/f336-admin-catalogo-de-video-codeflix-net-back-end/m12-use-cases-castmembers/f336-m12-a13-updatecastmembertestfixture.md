---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 13
titulo: "UpdateCastMemberTestFixture"
duracao: "11:22"
status: transcrita
conteudo_id: 8894
video_id: "61737169-f3af-47f5-9f3b-d573268fa29e"
temas: []
---

# UpdateCastMemberTestFixture

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Teste do UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a12-teste-do-updatecastmember.md) · [Testando o NotFound do UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a14-testando-o-notfound-do-updatecastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai dar para o segmento, a gente fez o teste ali do Update Cache Member na última aula. Nesta aula a gente vai fazer a implementação, ok? Então, vamos lá. Bom, já abri aqui a nossa Application, Use Cases, Cache Member, e a gente vai criar aqui o nosso cara. Na verdade, a nossa pasta, onde vai ficar toda a estrutura ali do nosso Update Cache Member, ok? E a gente vai começar criando aí o nosso Input, vamos lá. Este é o Update Cache Member Input, Update Cache Input, ok, Update Cache Member Input. Este cara aqui vai ser público, porque outras camadas vão precisar dele.

**[00:47]** Este cara aqui está inside aqui. Ok, então, Update Cache Member Input. Certo, este cara aqui, a gente só vai marcar que ele é um Equest, de acordo com o Mediator. E o Output dele vai ser um Cache Member Model Output. Belezinha, um Cache Member Model Output, a gente só precisa trazer aqui, beleza. Certo, então, o nosso Update Cache Member Input, o que ele vai ter? A gente vai precisar receber o ID, então vai ser um Gid, na verdade, ID, beleza. A gente também vai precisar do nome e do tipo, então vai ser uma String aqui para o nome, e também uma String para, perdão, uma String não, vai ser um Cache Member Type.

**[01:46]** Achei que ele ia estar na lista, mas não estava. Na verdade, acho que eu dei errado, mas é este cara aqui mesmo, Cache Member Type. Ok, e aí vai ser o Type, perfeito. Então, aqui a gente tem o Name e o Type, certinho. A gente cria aqui também um Constructor deste cara. Na verdade, eu não vou criar por aqui não, eu vou voltar aqui e vou criar aqui, porque aí eu já consigo criar certinho. Generate Constructor, Constructor com estes carinhas, só passo o Constructor para baixo. Ok. Bom, beleza, perfeito aí, está aí o nosso Update Cache Member Input, certinho. Agora a gente pode partir para o nosso próximo carinha, que vai ser a nossa interface do nosso Handle, então, do nosso Use Case.

**[02:36]** Então, eu venho aqui, vou adicionar uma nova class, mas na verdade eu vou ser a interface aqui. Vai ser o nosso iUpdateCacheMember, ok, este cara vai ser a interface para a gente fazer este Update. Ele pode ser interno mesmo, mas, bom, como a gente vai registrar por aqui mesmo, eu vou colocar público, vai ser melhor, a gente está escrevendo como público, vamos deixar público também. Ok. Este iCacheMember aqui, o Use Case, então, a gente vai implementar, na verdade, o iRequestHandler. Este RequestHandler é lá do nosso Mediator, e aqui a gente fala qual vai ser o Input dele, que vai ser o UpdateCacheMemberInput, e o Output dele vai ser o UpdateCacheMemberOutput, perdão, poderia ser, mas aqui vai ser, na verdade, o nosso Model de saída padrão aqui para os nossos Use Cases, que é o nosso CacheMemberModelOutput.

**[03:46]** Toda a Username aqui necessária, vou quebrar a carinha aí embaixo para ficar mais legível. E, ok, nossa interface está aí também, não precisamos ir muito além disso. Vamos agora, então, criar também a nossa implementação, de fato, do Use Case. Então, vem aqui, UpdateCacheMember, ok, este carinha vai ser public também. A gente pode tirar todas as carinhas aqui, e este carinha aqui vai implementar a iUpdateCacheMember. Ok, está reclamando porque não tem implementação, né? Coloca a implementação. Certo, ele vai receber um Request e um CancellationToken e executar o que ele quer executar. A gente já sabe que este cara vai ser Async, né? E vamos lá, então, a gente sabe também que a gente vai ter duas dependências aqui, né?

**[04:34]** Private, ReadOnly, o nosso I, CacheMemberRepository. Na verdade, é CacheMemberRepository, né? Isso, CacheMemberRepository. E a gente também vai ter um outro cara, que vai ser o nosso, na verdade, Underline, né? Repository, na verdade. O nosso I, CacheMemberRepository, e o nosso I, UnitOfWork. Vai ser o nosso UnitOfWork aqui, ok.

**[05:24]** Ah, acabei gerando a nova carinha dele, vamos arrancar aqui. Acho que eu escrevi algo errado aqui. E aí ele acabou perguntando se eu queria gerar ou se eu tinha escrito errado. Mas bom, agora sim. Ok, temos o CacheMember e o UnitOfWork. E pensando no que a gente pensou, no que a gente fez o teste, vamos lá. Primeiro a gente vai pegar CacheMember, vai ser igual. E a gente vai bater lá no nosso repositório e tentar puxar esse CacheMember. Então, Underline, Repository.get, ok. E nesse get eu vou passar ali o que a gente escreveu, o id, que a gente vai precisar pegar aqui, .id.

**[06:12]** E vou passar também, opa, na verdade o id ficou minúsculo lá, deixa eu voltar lá então aqui. Na verdade é maiúsculo aqui, né? Ok, então vou passar o nosso id e juntamente com ele um CancellationToken, que vai ser o CancellationToken que entrou aqui, assim a gente vê. Esse CancellationToken aqui. Beleza, mandei esses carinhas lá, o id agora é maiúsculo, ok. Então a gente vai retornar o CacheMember, eu não preciso verificar se está diferente de novo aqui, porque a gente sabe que no caso de novo o próprio repositório está com a responsabilidade de mandar etc. Então, ok, gerou aqui o CacheMember, o que eu faço agora é atualizar o meu CacheMember para as novas propriedades. Então eu venho aqui, CacheMember.update, update. Cadê o nosso update do CacheMember?

**[06:58]** Ah tá, aqui faltou o await, await. Agora eu mando um update aqui e eu vou ter que passar o nome e também o type, né? O nome vai vir do nosso input, então vai ser request.name e request.type. Belezinha. Fiz essa atualização, agora é hora de atualizar lá na nossa persistência, né? Então eu vou novamente trazer o repositório, vou dar um await aqui, trazer o repositório, repositório, pronto. E aqui eu vou dar um update, update em quem? Update no meu CacheMember, CacheMember.

**[07:45]** E também eu vou passar aqui o CancellationToken novamente, CancellationToken. Ok, então ok, peguei, atualizei, né? A gente pode também, né? Aqui a gente chamou de request, mas talvez pra ficar um pouco mais clean architecture, né? A gente chama esse cara de input, né? Porque é o input e eu o output. Ok, após isso eu dou novamente um await aqui e espero, na verdade, o nosso repositório, ponto. Oh, perdão. UnitOfWork, UnitOfWork, ponto, commit. Aqui novamente o nosso CancellationToken. Comitei esse cara, fiz tudo isso, eu posso retornar o objeto, né? E aí eu vou retornar esse objeto aqui que eu dei o update. Então vai ser o nosso CacheMemberOutputModel, ponto.

**[08:36]** Pronto, CacheMember, e aí eu passo CacheMember. Então ainda vai retornar tudo que a gente precisa ali pra dar o retorno. Que belezinha. E assim é o nosso, pelo menos o renda, o nosso input, né? Pro nosso useCase, falta apenas agora criar o construtor, onde ele vai receber a ingestão de dependência que a gente precisa. GenerateConstructor, os dois carinhas vão estar aqui pra receber. Beleza, eu recebi esse repositório e UnitOfWork. Ok. Tá aqui os dois. Então perfeito, vamos lá no nosso teste unitário pra ver se tá tudo ocorrendo como deveria ocorrer. Abre esse cara. Integration, Application, não, opa. Guardar o unitário, né? Esse cara aqui, a gente tem um update aqui, vamos ver se ele tá rodando como deveria rodar.

**[09:31]** Opa, deu um erro, vamos ver o quê? UpdateCacheMember does not contain a definition for id. Um id minúsculo. Ah, tá. Acabei renomeando. Tem que ter renomeado com Ctrl-R-R, né? Aí ele renomeia em todos os lugares. Mas bom, bora novamente, rodar esse carinha e vamos ver. Entendeu que ia passar, mas pode ser que eu tenha feito algum typo aí no caminho. Opa, o update não passou, vamos ver o quê? The following constructor parameter did not have matching fixture data. UpdateCacheMember test fixture, fixture. Ah, ele não recebeu. Nossa fixture, vamos ver aqui.

**[10:17]** Collection, name of. Ah, boa, boa. Acabei esquecendo um pequeno ponto aqui na nossa fixture, né? Que é o ponto que a gente colocar aqui, que era uma fixture definition. Fixture. Correto, collection definition. Collection definition. Name of. E o nome da nossa fixture. Belezinha, vamos voltar aqui. Vamos lá e vamos rodar a escada. Boa, perfeito, perfeito. Então o teste passou. E nessa aula é isso, né? Também para não prolongar muito a aula. Na próxima aula a gente parte ali para fazer a questão do garantir que a XdefiniteNotFound chegue para fora do user case, né?

**[11:03]** E também, depois a gente vai garantir também aquela invariância que a gente tem aí no nosso CacheMember. Beleza? Bom, vamos lá. E também, depois a gente vai garantir também aquela invariância que a gente tem aí no nosso CacheMember. Beleza? Bom, nessa aula é isso então. Até a próxima aula. Muito obrigado por ficar comigo e abração, hein? Valeu!

---

← [Teste do UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a12-teste-do-updatecastmember.md) · [Testando o NotFound do UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a14-testando-o-notfound-do-updatecastmember.md) →
