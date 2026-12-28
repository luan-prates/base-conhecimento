---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 3
titulo: "Implementando o use case CreateCastMember"
duracao: "18:51"
status: parcial
conteudo_id: 8856
video_id: "1a574d14-ae39-46c8-8326-9931f63c2a40"
temas: []
---

# Implementando o use case CreateCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Teste do use case CreateCastMember](../m12-use-cases-castmembers/f336-m12-a02-teste-do-use-case-createcastmember.md) · [Refactoring no teste e no use case](../m12-use-cases-castmembers/f336-m12-a04-refactoring-no-teste-e-no-use-case.md) →

## Transcrição

> A legenda da plataforma termina em 15:49 de 18:51. O restante está pendente.

**[00:00]** Opa! Fala pessoal, beleza? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E nessa aula aqui a gente vai implementar então o nosso user case. A gente já criou o teste dele aqui, bonitinho, e agora a gente parte então para a implementação. Vamos lá, seguir igual a gente já vinha seguindo aí. Vou só criar aqui a estrutura, né? Vai ser lá no nosso... Ah, a gente já estava aberto aqui, era no application mesmo até. O teste está quebrando, né? Conforme a gente viu aí na última aula. O teste do create aqui, se eu tentar rodar, ele nem builda, né? Não está nem buildando, então realmente vai quebrar. Vamos esperar... Ok, quebrou. Ah, e uma pequena coisinha também que eu me lembrei, só para ficar de acordo com todos, né? Aqui eu acabei invertendo. Na verdade o primeiro é o director e o segundo é o actor.

**[00:51]** Porque, bom, foi definir esse padrão aqui, entre todos os tutores, né? E aí para os micro-serviços conversarem da maneira correta. Seguiu o padrão que os outros micro-serviços seguiam. Enfim, digamos que o negócio aqui declarou, né? Mas boa, perfeito então, já feito isso. A gente pode até rodar uns testes só para garantir que nada aconteceu, né? Com o nosso Cache Member. Cadê o nosso Cache Member? Aqui, Cache Member. A gente roda um teste só para garantir que, bom, alterando um ali, nada vai quebrar. Continuar tudo passando bonitinho. Ah, é verdade, né? Está quebrando aqui, então nem adianta.

**[01:40]** Na verdade, depois que a gente implementar, a gente roda todos os testes. Os testes do Cache Member e os testes do Use Case. Então, bora lá. Aqui na Application, a gente vê nos Use Cases, né? Eu vou ter um Use Case novo, na verdade uma pastinha nova aqui, que vai ser a nossa Cache Member. Cache Member, ok? E aí dentro desse Cache Member, a gente cria a nossa outra pastinha, né? Que essa outra pastinha vai ser diferente ao Use Case, que vai ser o Create Cache Member. E também, lembrando aí, a gente sempre tem o nosso Common, né? Vamos criar aqui também a nossa pastinha Common, que é onde a gente vai ter ali o Output, né? Igual a gente fez nos outros aqui, por exemplo, né? A Tagger Model Output.

**[02:27]** Aqui a gente vai ter o nosso Cache Member Model Output. Inclusive, vamos já criar ele, então. Vou vir aqui na Class. Vai ter o nosso Cache Member Model Output. Output. Esse cara aqui vai ser Public mesmo. Public. Aqui a gente reanima essas carinhas, ok? Public Cache Member Model Output. E o nosso Cache Member Model Output, a gente vai colocar nele o ID, né? ID, que vai ser o nosso ID. A gente vai colocar também o nome dele, né? O Pass. Uma String que vai ser o nome.

**[03:14]** Name. Também vamos ter o tipo. E o tipo a gente vai retornar o enum do tipo mesmo. Então, aqui a gente pode colocar top de Cache Member Type, que vai ser o nosso Type. É o tipo ali do Cache Member, né? Tipo do Membro de Membro. Aqui a gente traz esse cara, beleza. Então, ok. E a Lapa de Criação também. Vamos lá, então. Prop G. Vai ser um Date Sign. Created At. E aí a gente encerra aqui as propriedades, e a gente cria um construtor para facilitar a nossa vida com esse cara.

**[03:59]** Ok. Esse construtor, né? Ele vai receber o Guide, o ID, o Name, o Cache Member Type, e também o Created At. Ok, até aqui. Então, belezinha. Aqui também, beleza. Já estão seis caras. E perfeito. É o que a gente precisa até aqui. A gente vai também criar aqui o nosso Input. Então, vou vir aqui. Class, né? E vai ser o Cast Member. Na verdade, Create Cast Member Input. E o nosso Create Cast Member Input, ele vai ser do tipo Key Request, que vai retornar o nosso Cast Member Model Outputs.

**[04:56]** E esse Request aqui vem do Mediator. Beleza. Aqui a gente limpa essa galera toda. Perfeito. Então, esse é o nosso Request. E o que a gente vai ter? O que esse Request vai trazer para a gente? Se a gente lembra ali, ele vai trazer dois carinhas. Na verdade, eu acho que ele pode até ser um próprio G também. Ele vai trazer, primeiramente, o nome, String Name, e também String... Na verdade, não vai ser String, né? Vai ser Cache Member Type. Cache Member Type. Vai ser o Type. Type. Ok.

**[05:41]** E a gente também criou um Constructor aqui para facilitar. Create Constructor. Belezinha. É só inverter esse Constructor para baixo aqui. Se você prefere também, o Constructor ali em cima, está tranquilo, não muda muita coisa. A questão de preferências e padrões, o legal é seguir um padrão, a equipe inteira seguir o mesmo padrão. Beleza? Bom, então esse aqui vai ser o nosso Input. A gente, aqui já tendo o Input, vamos criar a nossa Interface, então. Vou criar aqui um New Item. Vai ser Interface. Interface. Que vai ser o nosso eCreateCacheMember. Opa!

**[06:26]** eCreateCacheMember. Ok. Vamos criar as carinhas aqui. Aqui pode ser public mesmo. public eCreateCacheMember. Ok. Então, nosso eCreateCacheMember aí, a gente sabe que ele vai ser um eRequestRenderer, né, fazendo ali do meu jeito. eRequestRenderer. E o Input dele vai ser um eCreateCacheMemberInput. Enquanto o Output vai ser um, na verdade vai ser um eCacheMemberModelOutput. Isso aqui vai ser o nosso Input e o nosso Output.

**[07:11]** Ok. Então, preciso só trazer os caras aqui, né, usando o Mediator. Deixa eu tirar esse carinha aqui. eCreateCacheMemberInput já tá na mesma Namespace. Esse carinha eu trago na Namespace column. E, em tese, é isso. Vamos ver por que ele já tá reclamando aqui. Acho que é só cache mesmo do Visual Studio. Porque, bom, a interface eCreateCacheMember, né, ela é pública e ela vai implementar, na verdade, o eRequestRender desses dois caras. Não tá mostrando aqui o erro disso. Vamos ver. Ah, pai, eu devia ter deixado alguns desses carinhas.

**[07:57]** Coloca como public também. Agora acho que ele resolve. Esse aqui também dá. Ok. Agora sim, ficou certinho. Então, vamos partir, né, eCreateCacheMemberInput. Aí, eCreateCacheMember. E agora vamos, de fato, criar o nosso Visual Studio. Add class CreateCacheMember. CreateCacheMember. Ok. Esse carinha vai ser public. A gente pode tirar todo esse carinha daqui. Esse carinha aqui vai implementar o nosso eCreateCacheMember. eCreateCacheMember. E a gente traz aí a implementação desse cara.

**[08:45]** Ele vai trazer uma testa. A gente já pode até marcar aqui como isso. E a gente vai receber dois caras, conforme a gente havia previsto. Na verdade, aqui a gente realmente recebe o eRequest e o CancelationToken, mas a gente vai receber, por indicação de dependência, dois carinhas também. Vou só fazer aqui um construtor. Na verdade, nem precisa. Vou colocar aqui um private. Que vai ser o nosso repositório, primeiramente. Que ainda não tem. A gente vai criar esse cara. E também um private read-only. Que vai ser o nosso UnitOfWork.

**[09:32]** Na verdade, aqui é um interface. É a função interface. Interface e UnitOfWork. Esse aqui é o UnitOfWork. UnitOfWork. Ok. Esses dois caras aqui. O UnitOfWork a gente já tem. A gente só precisa usar ele. O nosso eCacheMember. Esse cara é um cara lá do domínio, conforme eu falei. A gente não criou, porque a gente precisa de um teste para criar. Só agora que a gente conseguiria chegar nele. E vai ser um carinha igualzinho aqui o nosso eCategoryRepository. Vou até pegar uma boa de uma base aqui nele. ECategoryRepository. Vamos voltar aqui. E vamos dar o Add. Plus. E vai ser igualzinho.

**[10:18]** Vamos voltar aqui. E vamos dar o Add. Plus. Na verdade não é Plus. É interface. Que vai ser o eCacheMemberRepository. Ok. Aqui eu posso arrancar esses caras aqui. E aqui. Vai ser exatamente isso aqui. Na verdade eu posso deixar assim. Ele vai ser um genericRepository. Só que aqui vai ser do eCacheMember. E aqui também. eCacheMember. Ok. Então aqui eu vou trazer esse cara.

**[11:05]** Opa. Ok. Seedword. Certo. eCacheMember também eu preciso trazer. Entity. Ok. O SearchableRepository. Na verdade por enquanto. Por enquanto a gente não precisa colocar ele como SearchableRepository. Porque a gente não vai usar nada do Searchable. Só que a gente não precisa também por enquanto. Por enquanto ele vai ser só isso aqui. Ele vai herdar o genericRepository. Que tem as operações padrões ali. Então. Boa. É isso que a gente precisa por enquanto. Vamos voltar lá no nosso. Nosso useCase. Que é o nosso createCacheMember. Ok. Agora já existe essa interface. Será que a gente não colocou ela como public? Deixa eu ir lá de novo. eCacheMemberRepository. Tem que ser public. Public.

**[11:50]** Porque as camadas dizem que não vamos usar esse cara. Então eu volto aqui. Ok. Agora que é public já é para ele achar. Beleza. Achou. Coloquei aqui. Tudo certinho então. O que ele está reclamando aqui. De verdinho. É que esse cara não está sendo usado. E esse cara aqui eu ainda não estou retornando. Não estou implementando. Então vamos aqui. E vamos de fato fazer a ingestão desses caras. Que vai vir pela ingestão da independência depois. A gente já é um construtor que já coloca esses caras aqui. A gente até consegue fazer daquela outra maneira. Se a gente quiser. Da expression aqui. Onde a gente pode colocar o repository. Virgula. UnitOfWorks. Sendo igual ao que a gente recebeu.

**[12:37]** Repository. Virgula. UnitOfWorks. Está um pouquinho menor aqui. Talvez um pouco mais fácil de ler. Talvez é isso mesmo. Beleza. Ok. Então. Já recebi a ingestão da independência. Coloquei aqui. Então agora é hora de executar o nosso carinha aqui. Que eu vou receber uma request. E um cancellation token. Então. Ok. E essa request. Eu recebi ela com os dados ali. Que eu preciso cadastrar o usuário. Então eu vou vir aqui. Var. Usuário não. Perdão. CacheMember. Var. CacheMember. Igual a new. New CacheMember. CacheMember. Ok.

**[13:24]** E aqui dentro do new CacheMember. Vai ter o request.name. Request.name. E. Request.type. Type. Ok. Aqui eu posso trazer. Na verdade o CacheMember. Novamente aqui ele vai. A gente vai precisar fazer uma. Uma alias. Que vai ser o nosso. Domain. Entity. Que vai ser igual a. CodeFlix. Domain aqui. Domain. Entity. Belezinha. Bom. Ok. Então a gente pega o Domain Entity. E vai criar ele aqui. DomainEntity. CacheMember. Beleza. E aqui tudo certinho.

**[14:12]** New Domain Entity. CacheMember. RequestUser. Ok. Agora eu vou usar o nosso repositório. Para salvar esse cara. Então eu vou vir aqui no nosso. Repositório. Insert. E vou passar o nosso CacheMember. CacheMember. Opa. Na verdade é. CacheMember. Ok. E também. Aqui. Vai ser o CancellationToken. Que eu estou recebendo ali. Então. CancellationToken. Que eu estou recebendo. Né. Esse método. Recebendo aqui. Né. Na hora que eu chamo o handle. Eu passo um CancellationToken. Ok. E esse cara aqui. Ele é a stringer. Então aqui já é um cara. Que eu vou dar um await. Vou esperar ele fazer o insert. Uma vez feito o insert. Eu vou dar o await agora. No unitofwork.

**[14:58]** Unitofwork. Commit. Opa. Na verdade. Ponto. Comite. Ah tá. Nossa. Estou viajando aqui. Ponto. Comite. Beleza. E aqui. Novamente. CancellationToken. Beleza. Então. No final. Eu dou um return. New. Create. CacheMember. Na verdade. Nem vai ser o CreateCacheMember. Na verdade. Vai ser o CacheMember. Model. Output. Model. Output. E aí. Nesse CacheMember. Model. Output. Eu passo tudo que a gente trouxe aqui. Tudo que a gente tem ali no CacheMember. Que a gente criou. Que vai ser o CacheMember. Ponto. ID. CacheMember. Name.

**[15:43]** CacheMember. Name. CacheMember. Type. E CacheMember. Output.

---

← [Teste do use case CreateCastMember](../m12-use-cases-castmembers/f336-m12-a02-teste-do-use-case-createcastmember.md) · [Refactoring no teste e no use case](../m12-use-cases-castmembers/f336-m12-a04-refactoring-no-teste-e-no-use-case.md) →
