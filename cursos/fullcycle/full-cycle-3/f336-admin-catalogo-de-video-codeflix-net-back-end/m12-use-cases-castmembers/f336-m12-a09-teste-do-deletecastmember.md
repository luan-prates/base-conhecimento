---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 9
titulo: "Teste do DeleteCastMember"
duracao: "18:36"
status: parcial
conteudo_id: 8862
video_id: "6018ab40-a258-4811-8fd7-d73fd8336cc9"
temas: []
---

# Teste do DeleteCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Testes de not found no GetCastMember](../m12-use-cases-castmembers/f336-m12-a08-testes-de-not-found-no-getcastmember.md) · [Implementando o DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a10-implementando-o-deletecastmember.md) →

## Transcrição

> A legenda da plataforma termina em 13:27 de 18:36. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Vocês são muito bem-vindos, muito bem-vindos a mais uma aula. Bom, na última aula a gente fechou ali a parte do nosso GetCacheMember, né? Agora a gente vai partir para o DeleteCacheMember, né? O UseCade para deletar um CacheMember. Então, bora lá! Bom, vou puxar aqui a nossa application. A gente... Ah, na verdade nos testes, né? Vamos começar pelo teste, com certeza. Na application a gente já tem aqui o nosso CacheMember, GetCacheMember, CreateCacheMember, tudo passando aqui bonitinho, né? E agora a gente vai criar, então, o nosso DeleteCacheMember. Então, eu venho aqui, Add, New Folder, DeleteCacheMember. DeleteCacheMember, ok. E a gente segue o padrão que a gente já vem seguindo. Vou primeiro criar... Opa, não é pasta não.

**[00:48]** Vou primeiro criar a nossa classe de fixture, né? Vai ser a DeleteCacheMemberFixer. DeleteCacheMemberFixer, ok. Esse carinha vai ser public. Vou remover esses carinhas aqui. Ok. E aqui eu vou já criar a nossa... Na verdade esse cara, né? Ele vai herdar da nossa CacheMemberUseCaseSpaceFixer. Beleza. E aqui a gente vai ter a collection, que vai ser class. Opa, public class. DeleteCacheMemberFixerCollection. E esse carinha vai herdar da iCollectionFixer.

**[01:39]** E vai receber aqui, né? O nosso DeleteCacheMemberFixer. Ok. E não vai implementar nada por enquanto. E esse cara vai ser um CollectionDefinition. CollectionDefinition, né? Onde eu vou passar o NameOf da nossa fixer. Ok. Deixa eu só trazer o Exigent pra cá. Então acho que vai ficar tudo certo. Perfeito. Então, belezinha até aqui. Vamos partir aí pro nosso próximo... Nossa próxima classe, que vai ser a de teste, né? Então eu venho aqui, class. DeleteCacheMemberTest. Nesse cara aqui eu posso remover os carinhas que não são usados. Vai ser public também.

**[02:24]** Então eu coloco public aqui. E a gente vai saltizando uma collection aí, né? Uma fixer. Então aqui eu coloco Collection. E a collection que ele vai pegar vai ser NameOf da nossa fixer. Ok. E aqui também a gente já vai ter um private read-only. Que vai ser um DeleteCacheMemberFixer que vai ser um UnderlineFixer. E aí a gente traz aqui pro construtor desse cara. Já era o construtor. O construtor vai receber... Opa, na verdade... Fiquei no errado aqui, né? GenerateConstructor. Ok. Vai receber esse cara. Coloco ele como expression mesmo. Colocar aqui. Trazer o XUnit que eu ainda não trouxe.

**[03:10]** Ok. Perfeito. Tudo certinho aqui. Então agora eu vou... Eu vou estar criando aí o nosso primeiro teste, né? Só a estrutura dele. Opa, é fact. Fact. DisplayName vai ser NameOf. E bom, esse primeiro aqui vai ser delete mesmo. DeleteCacheMember. Ok. E o trait a gente vai seguir como a gente está fazendo. Trait. Que é Application, primeiramente. Application. Então a gente coloca o nome do nosso UseCase que é o DeleteCacheMember. Traço. UseCase. Ok.

**[03:55]** E aqui a gente coloca então um public... Vai ser assim que a gente já sabe. Então test. E... DeleteCacheMember. Ok. Lembra desse carinha aqui? Vai ser assíncrono. Certinho. DeleteCacheMember. E aqui então a gente... Fechou a base, né? Pelo menos aí a base do nosso teste já está totalmente pronta. Agora a gente vai pensar um pouco aí sobre como vai funcionar o DeleteCacheMember, né? O DeleteCacheMember, ele não precisa retornar nada porque se ele executar é porque ele retornou. Se ele não executar vai dar um show em um exception, né? Então a gente pode ir com essa mentalidade aí. Então o que eu vou precisar de dependência dele, né? Eu vou precisar do repositório, com certeza, né?

**[04:40]** Fazendo a analogia da gaveta de agregados eu vou ter que ir lá tirar aquele agregado da nossa gaveta. Então repositório é o cara que fará isso, né? Eu vou acessar essa persistência e remover. E aí também como eu estou alterando o estado na persistência, né? Alterando o estado que vai ficar persistido eu preciso comitar também essa alteração de estado e isso também a gente aforda. Pensando em dependências, são essas duas dependências e de maneira geral o nosso código vai ter que ir lá encontrar o, né? Pegar o objeto. Então ele vai dar um GET para trazer o objeto ver se o objeto realmente existe. Trouxe ali o nosso agregado ele vai usar o repositório para deletar aquele agregado deletando aquele agregado na sequência ele vai dar um commit e vai retornar vazio, não vai retornar nada. Então ok, a gente tem duas operações que serão feitas no repositório e uma operação que vai ser feita no nosso unit of work aí.

**[05:33]** Bom, então vamos lá. E depois eu verifico se realmente ele executou essas operações e retorno, não vai ter retorno para verificar, ok? Então bom, vou primeiramente aqui criar o nosso mock do repositório var repository mock vai ser um new opa new mock que vai ser o i cast member repository ok aqui também é ok vou abrir e fechar esse cara felizinha e também vou precisar de um mock conforme a gente falou do unit of work mock repository unit of work mock e unit of work beleza, até aqui unit of work ok perfeito então os dois carinhas já estão aí o repositório eu vou ter que acabar fazendo com que ele traga um item mas eu não preciso fazer com que ele não preciso fazer o delete, eu não preciso fazer ele trazer resposta nenhuma, eu só deixo como está ele vai retornar nu, não vai retornar nenhum, vai fingir que executou assim como no unit of work, somente eu preciso fazer com que ele retorne um agregado né, nesse meio que ele vai dar um get

**[07:13]** primeiro, então eu preciso que ele retorne para depois ele dar o delete naquele cara, então eu vou acabar pegando até uma base mesmo que a gente fez, mas nem precisa eu vou gerar um agregado aqui vou dar um var example cache member example cache member example que vai ser igual a nossa fixer vai gerar um cache member exemplo aqui fixer.get cache member e aí cache member example já está aqui na verdade o que eu preciso é fazer um repositor e retornar ele no get né, então vou fazer um repositor mark.setup e aí no nosso get e o nosso get pode ser qualquer git.xn qualquer git aqui git qualquer git que ele trouxe certo git.xn qualquer cancelation token que ele trouxe certo também beleza então nesse cenário aqui eu vou retornar returns returns async vou retornar o nosso objeto returns async repositor mock perdão, cache member example ok, vai retornar o exemplo nosso mock vai retornar esse exemplo

**[08:55]** quando ele for chamado então aqui eu vou passar o input agora, criar um input que é o input do nosso use case que ainda não temos né, a gente vai até ter que criar aqui o import desse cara já colocando um um hex né, a gente sabe que vai ser um application, use case ponto, a gente tem o cache member, categoria, vai ter o cache member mesmo, e aí temos o create e o get, a gente vai ter agora o delete opa, delete cache member e aqui a gente põe use case então aqui a gente pode falar que vai ser dessa namespace né o delete cache member input input, belezinha e aqui eu vou receber o, na verdade o id do que eu vou deletar né, que vai ser o nosso cache member .id cache member .id ok, esse vai ser o meu input, porque pra deletar eu preciso só informar o que que eu quero deletar, qual que é o id que eu quero deletar, e aqui eu vou fazer um var né, e também a gente precisa colocar aqui o nosso use case que vai ser um use case ponto delete cache member vou tá criando um novo cara, na verdade aqui, na verdade os dois aqui né, vai ser new e new, e aqui esse delete cache member que eu tô criando eu vou acabar passando pra ele primeiro o o id, na verdade isso, o meu input né

**[10:35]** o meu input, e depois um cancelation token cancelation token . belezinha então ok, e aqui eu vou dar então, vou executar esse cara e como que eu vou fazer né, como esse cara não tem o retorno, eu só quero ver se ele executou assim na exception, então eu vou fazer var action igual a e aí vai ser o nosso use case, use case ponto handle handle ponto handle e aí ele vai fazer o handle em dois com dois parâmetros né, um vai ser o nosso cancelation token, nome mesmo, cancelation token ponto nome ok e ah, na verdade aqui né eu acabei viajando ali né é o handle que recebe esses dois parâmetros, perdão na verdade o meu use case recebe as dependências né vamos lá, que na verdade é o repositor mock repositor mock ponto object e o nosso unit of work mock ponto object unit of work mock ponto object só mudar esse cara aqui né, pra começar com minúsculo isso, então agora tem o meu handle que vai receber os dois parâmetros né, perdão e o meu delete cache member, na verdade ele recebe as dependências do meu use case né

**[12:15]** ali que vai no software vai chegar a projeção de dependência beleza, então na sequência aqui eu só garanto que essa é action né, action ponto choose not true vamos ver como que a gente pode fazer isso aqui not true esse cara né, ele vai assert that current does not show any section, any exception not true racing será que tem racing? não está not true mesmo, ok então not true verificar e garantir que ele não dê exception né, então não dando exception na sequência o que eu quero garantir é que o meu o meu mock ali do repositório foi chamado duas vezes né, então vamos lá repositório mock ponto verify verificação que foi chamada né x .

**[13:23]** get .

---

← [Testes de not found no GetCastMember](../m12-use-cases-castmembers/f336-m12-a08-testes-de-not-found-no-getcastmember.md) · [Implementando o DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a10-implementando-o-deletecastmember.md) →
