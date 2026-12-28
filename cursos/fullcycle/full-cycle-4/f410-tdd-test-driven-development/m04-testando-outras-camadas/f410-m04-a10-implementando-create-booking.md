---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando outras camadas"
aula: 10
titulo: "Implementando create booking"
duracao: "12:05"
status: transcrita
conteudo_id: 15018
video_id: "13e9cb78-d6b7-4df2-b262-58d835e8950b"
temas: []
---

# Implementando create booking

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando outras camadas](f410-m04-testando-outras-camadas.md)

← [Controlando comportamento dos mocks](../m04-testando-outras-camadas/f410-m04-a09-controlando-comportamento-dos-mocks.md) · [Cobrindo teste com as exceções](../m04-testando-outras-camadas/f410-m04-a11-cobrindo-teste-com-as-excecoes.md) →

## Transcrição

**[00:00]** então vamos lá meu povo, agora que eu consegui controlar o comportamento desses caras vamos ver como é que a gente faz essa implementação, tá nós vamos fazer o seguinte galera vamos lá eu vou aqui no meu booking service e já dá pra perceber que eu preciso do repositório do mock property service e do mock user service então eu preciso do repositório, do mock property service e do mock user service. Então, eu preciso do repositório, um property service e um user service. Então, aqui no meu construtor, eu vou ter que colocar isso, né? Construct, aí eu vou precisar, nesse meu construtor, um private read-only Booking repository, que vai ser um booking repository.

**[00:58]** E aqui eu vou precisar de um property service e de um user service aqui para mim. Beleza? Agora, tem uma coisa importante aqui para mim também, galera, que é o seguinte, esse meu booking repository, esse cara está muito claro aqui para mim que ele é uma interface na realidade. Esse cara é uma interface que é do Esse cara, ele é uma interface que é do nosso Booking Repository. Beleza? Então, eu acho que é importante a gente conseguir se ligar com isso. Então, eu tenho o meu Booking Repository, ele é uma interface. Agora, o que que acontece aqui pra gente é construtor, né? O que que acontece aqui pra gente é construtor, né?

**[01:48]** O que acontece aqui para a gente é que esse property service e esse user service aqui, o correto desses caras é eles serem, de fato, também uma interface, tá? E por quê? Porque daí eu posso trocar esse service na hora que eu quiser, tá? Então, o correto desses caras é eles serem uma interface, somente para eu ter aqui mais uma camada de abstração e deixar esses caras mais não soltos aqui. Posso colocar direto essa tipagem aqui? Posso, não teria problema de forma geral, mas eu tenho um acoplamento extremamente forte, tá? Mas eu poderia chegar aqui normalmente e colocar add import, import esse cara aqui também, né?

**[02:35]** Por que ele tá dando, tá bravo aqui com a minha promise? É porque eu não tô retornando esse cara aqui ainda, né? Então, o que eu vou fazer aqui galera eu vou fazer o seguinte quando nós chegarmos aqui eu vou precisar fazer o que eu vou precisar consultar a minha property tá eu preciso de uma property para consultar uma property aqui já está assim que não é no começo para eu consultar uma property eu vou precisar fazer um await this.property service .findproperty by id passando o id do meu DTO qual que vai ser o resultado disso galera? olha só que interessante a gente não está injetando o id do meu DTO. Qual que vai ser o resultado disso, galera?

**[03:25]** Olha só que interessante. A gente não está injetando o nosso property service aqui no nosso teste. E esse property service não vai ter esses métodos que vão ser utilizados e esses métodos estão com os valores fechados, então eu consigo manipular o comportamento. Essa é a grande sacada. E agora eu vou fazer o seguinte, if not property, eu vou dar aqui, vou dar assim, propriedade não encontrada aqui para mim. Então olha só que interessante que eu já comecei a cair aqui nessa situação. Outra coisa que eu vou precisar é buscar o meu guest.

**[04:11]** const guest é igual a await dis userServiceFindUserById passando o guest id. Se eu não tiver um guest, usuário não encontrado aqui para mim. Beleza? E agora eu preciso do dataRange, const dateRange aqui para mim, que é igual a new date range. E aqui está uma coisa interessante, eu já vou falar para você sobre. DTO.startDate, DTO.endDate aqui para a gente.

**[04:58]** Esse cara aqui eu vou deixar para você refatorar. Por que eu estou dizendo isso? Porque toda vez, você tem que pensar o seguinte, toda vez que você der um new dentro de uma classe, significa que esse é o maior acoplamento que você pode ter. Nesse momento aqui, quando eu for testar a minha coisa, a única coisa que não tá com mock é o date range. É a única coisa que não tá com mock é o date range. É a única coisa que não tá com mock. Significa que se esse cara tiver com qualquer tipo de problema, qualquer tipo de bug, ele vai afetar o resultado desse meu teste. Então, altamente acoplado precisa Então, altamente acoplado precisa de mock.

**[05:52]** Definitivamente. E agora, o que eu vou fazer? Eu vou criar o meu novo booking. Então, eu vou falar const booking é igual a new booking, aqui para mim. E agora esse new booking eu preciso gerar um ID para ele. Esse que é a grande sacada. E eu vou fazer o seguinte. Para eu gerar um ID, e ainda mais hoje em dia que a gente está trabalhando muito com sistemas distribuídos e qualquer coisa desse tipo, eu vou importar um cara aqui, tá? Eu vou dar um npm install uuid, tá? Menos menos save. Eu vou instalar esse pacote aqui do uuid aqui para mim.

**[06:39]** Por quê? Porque agora eu consigo criar um id da forma que eu quiser. Então eu vou fazer assim, uuid v4 aqui para mim, vou importar esse cara aqui, né? Na realidade, para eu importar ele é o v4 as uid, né? Então eu vou colocar aqui, import v4 as uuid aqui pra mim fora esse cara aqui que eu preciso importar o que eu preciso passar? a minha property preciso passar o meu guest preciso passar o date range e preciso passar o guest count legal? e agora que eu fizer isso, eu vou dar um await dis.booking repository savebooking e eu vou retornar o meu booking aqui.

**[07:36]** Galera, se você perceber, a gente acabou de fazer a implementação do nosso create booking. A grande sacada aqui dessa implementação é que quando eu executar esse meu New Booking, esse meu New Booking vai passar por todas as regras possíveis. Certo? Guest Count, Validate Guest Count, IsAvailable. Todos esses métodos aqui que a gente passar, a gente vai ter forçado o resultado deles. Entendeu? Então, não tem como as regras que estão sendo utilizadas ali darem qualquer tipo de problema aqui pra gente.

**[08:28]** Se tiver bug no property, se tiver bug no user, mesmo assim eu não vou sentir. Só tem um local onde eu vou sentir, e eu vou deixar aqui como tarefa pra você, que é fazer a mesma coisa para o nosso querido date range. A gente pode ter um ponto de bug aqui. É o único local onde eu estou tendo uma dependência direta aqui nesse cara. Beleza? Então, com isso, tá? Em tese aqui, a gente pode rodar esse teste. Se esse teste passar, beleza. Se ele não passar, a gente tem que entender onde que está o problema, tá? Então, vamos lá. Eu vou dar um... Até vou rodar aqui, né, melhor. Vou dar um run e falhou o nosso teste, mas ele falhou por alguns motivos aqui, ele não conseguiu achar alguns alguns imports aqui na realidade, né?

**[09:25]** Property, Domain, Entities, Import. Onde? No Property Service. Então vamos lá. No meu Property Service. Deixa eu só entender onde que ele está dando esse problema. Application, services, property service, deixa eu dar uma olhada, hum, eu acho que é porque a gente botou dentro, eu botei dentro de uma pasta chamada services ali, né? Deixa eu dar uma olhada aqui no meu property service, é, provavelmente é isso, ó. Esse cara fez isso, deixa eu ver se o o booking service ele tá sofrendo dessa forma aqui também não, esse arrumou aqui, ó, já tava com erro também aqui esse cara tava com erro também só pra garantir que não tem mais nenhum aqui também e aparentemente tá ok, tá? Então vamos botar esse cara pra rodar novamente, user service fake booking repository esse cara property service, booking service, booking service teste, vamos botar pra rodar e ver se vai rodar.

**[10:48]** Passou o nosso teste. Show de bola, galera. Era exatamente isso que a gente estava esperando. Poxa, Wesley, mas o que você testou no final das contas aqui? Eu testei apenas comportamento do meu booking service, do create booking, tá? Isolando qualquer tipo de problema que esses caras aqui pudessem dar aqui pra mim. Simplesmente, eu consegui controlar todos esses resultados para que na hora que eu desse o meu save aqui, ele funcionasse bonitinho, sem nenhum problema, garantindo que o resultado que eu tenho aqui em guest, em property, eles são totalmente controlados para caso esses caras aqui tivessem qualquer tipo de bug, eu não fosse pego aqui de surpresa aí nesse caso. fechou?

**[11:46]** Então, era isso que eu queria fazer em relação a esse teste, mas lembrando esse teste, ele é um teste de unidade, porque eu tô testando apenas o Booking Service independente de outras classes externas com a exceção desse cara aqui que você já sabe, fechou? Um grande abraço e é isso aí.

---

← [Controlando comportamento dos mocks](../m04-testando-outras-camadas/f410-m04-a09-controlando-comportamento-dos-mocks.md) · [Cobrindo teste com as exceções](../m04-testando-outras-camadas/f410-m04-a11-cobrindo-teste-com-as-excecoes.md) →
