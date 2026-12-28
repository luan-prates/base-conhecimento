---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 17
titulo: "Implementando o GetGentre"
duracao: "12:02"
status: transcrita
conteudo_id: 8306
video_id: "7b25fad8-18de-4e34-981a-dc031d3fa07d"
temas: []
---

# Implementando o GetGentre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Primeiro teste do use case GetCategory](../m08-use-cases-genre/f336-m08-a16-primeiro-teste-do-use-case-getcategory.md) · [Teste do DeleteCategory](../m08-use-cases-genre/f336-m08-a18-teste-do-deletecategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. Nesta aula a gente vai dar prosseguimento ao nosso use case aí, o GetGeneral. A gente fez o teste dele, por enquanto não está passando, não está nem buildando, né? Se eu tentar rodar aqui ele vai quebrar, né? Porque ainda não existe o use case, né? O input que eu coloquei aqui. Então, bora lá implementar esse cara. Vamos aqui no Search, Application, Use Cases, General. A gente tem aí o GetGeneral e o CreateGeneral que a gente já criou. Vamos criar então o nosso GetGeneral também. GetGeneral, beleza? E aí no GetGeneral a gente vai ter primeiro o nosso input, né? Vamos criar aqui. GetGeneralInput.

**[00:51]** Esse é um carinha público, vamos tirar esse carinha que você não usa. O que a gente vai ter no nosso GetGeneralInput? A gente vai ter apenas um GUID, né? Que vai ser o ID. O ID que eu quero buscar, ok? E esse cara também, ele vai vir do IfRequest, né? Vai implementar o IfRequest aí do nosso mediator. E o retorno dele vai ser um GeneralOutputModel ou GeneralModelOutput, vamos ver. UseMediator. É, acho que é GeneralOutputModel. Perdão, GeneralModelOutput. Isso. Ok, então. É aqui, tudo certo. O ID. Vamos só colocar também o construtor, né? Para ficar mais legal. Belezinha.

**[01:37]** Construtor aqui nem precisa. Beleza. Então, isso daí. O nosso Get a gente precisa do ID. É apenas isso. Vamos lá, vamos criar aqui a nossa interface para o nosso UseCase, então. Novo item. New item, né? Que vai ser o P. A Get. General, né? E GetGeneral, que é o nosso UseCase. Ok. Esse é público. Vou tirar esse carinha daqui. E GetGeneral, ele vai implementar, na verdade, o P. RequestHandler. Com o GetGeneralInput e o nosso GeneralModelOutput.

**[02:32]** Vamos ver aqui. Usando o Mediator, ok. Aqui tá tudo certo. Vamos ver se também tá trazendo. Belezinha. E ok. Por enquanto, o nosso interface é essa, né? Ele vai só estender a interface do RequestHandler, do nosso Mediator. Que vai receber um GetGeneralInput e vai retornar um GeneralModelOutput. Ok. Belezinha, então. Vamos criar o nosso cara, o nosso UseCase. Que vai ser, de fato, o GetGeneral, né? Vamos lá. GetGeneral. Ok. Vai ser público, né? Public. Vamos tirar esse carinha daqui. Bom, esse carinha, então, ele vai implementar o GetGeneral.

**[03:21]** Beleza. Tá aqui tudo bem. A gente vai ter aí algumas dependências, né? Na verdade, lembrando aqui, a gente vai ter as dependências do nosso repositório. Então, private. WriteOnly. Vai ser o GeneralRepository. E aí a gente vai colocar aqui. GeneralRepository. Beleza. GeneralRepository, GeneralRepository. Using. É isso mesmo, esse cara aqui. Eu devia ter escrito algo errado. E GeneralRepository. Vou usar esse carinha. GeneralRepository. Ok. Vou criar um construtor, só pra eu injetar esse cara aqui no construtor.

**[04:09]** Tá aí. Ok. Beleza. Então, aqui a gente vai receber um input, né? Um cancellation token. Aí a gente já tem, então, o nosso repositório. O que a gente faz, então? A gente vai dar um var. General. Igual ao nosso repositório, né? GeneralRepository. Opa. GeneralRepository.get. O get aqui, ele recebe o id, né? Que vai ser aqui do nosso request. Ou do nosso editor de input, né? Que a gente chamou aqui de request. Vai ter o id nesse carinha. Então, é isso mesmo. E o cancellation token. Cancellation token.

**[04:54]** Até então, é isso aqui que ele vai receber. Esse carinha é assíncrono. Então, vai ser ao age. E esse carinha aqui tem que marcar como eles são. Beleza. E também, ele tá retornando porque ele tá esperando o retorno e a gente não retornou nada. Então, eu posso retornar aqui. Return o nosso generalmodeloutput.fromgeneral. E é isso. Ele já vai mapear, né? Perdão. Ele já vai mapear aqui pro general, né? Pro nosso generalmodeloutput do general que a gente trouxe pro repositório e vai retornar. Em tese, é isso aí. Vamos ver se o nosso teste vai passar agora.

**[05:45]** Opa, ele passou, né? Vou já rodar todos aqui. Então, pelo menos o retorno aí do nosso general tá ok, tá retornando. Vamos aproveitar também para criar o nosso teste referente quando ele não encontrar. Ele tem que dar um exception. Quando não encontrar, vai dar um exception. E eu preciso verificar se ele tá retornando esse exception pro cliente do useCase, pra quem chamou o useCase. Então, vamos testar aqui. Vamos criar um novo teste. Bem parecido com esse aqui. Vai ser um throwWhenNotFound Aí eu vou pegar o general do mesmo jeito o exemplo general fazer um mock aqui do get Na verdade, só que a diferença desse mock do get é que, pensando bem eu nem preciso nem do exemplo aqui, né?

**[06:44]** Porque eu não vou retornar esse. É o cara que ele não encontra. Então, aqui vai ser throwsAsync throw Deixa eu só limpar esse cara aqui, então, pra ficar mais fácil. Não é algo enterrado aqui. Vamos ver. O exemplo general já não existe. Então, qualquer um que ele buscar aqui, is n. Só corrigir aqui primeiro, pra gente conseguir fazer. Ok. Então, agora é pra ele ter um throws async aqui. Aí eu jogo um newNotFound exception Vamos só importar aqui. E o texto desse carinha vai ser é, na verdade, vamos pegar um id randômico aqui var Posso pegar um id qualquer.

**[07:44]** exemplo id id id.newGrid newGrid, beleza. Mas, exemplo id na verdade, aqui, ele vai ser o que eu vou passar. Mas eu vou pôr um is n aqui. Na verdade, vamos colocar o id. x igual ao nosso exemplo id. Somente quando for ele que a gente vai mockar aqui. É pra garantir. E aí, ele tem que jogar de maneira assíncrona um de gênero e aqui o id do gênero not found e aqui no id do gênero a gente coloca esse id. exemplo id. Esses dois aqui eu fecho.

**[08:36]** Perfeito. Essa aí é a exception que ele vai jogar. Internamente no nosso use case. Use case vai ser o getGênero. Vai receber o repositório aqui. O nosso input vai ser somente o exemplo id. E aqui, na verdade, não vai ter output porque eu espero que ele lance uma exception. Vai ser var action vai ser igual async vai ser uma action e aí eu preciso confirmar fazer aqui um action should choseAsync aqui eu passo o tipo então espero que seja um not found exception not found exception e withMessage withMessage e aí a mensagem. Bom, a mensagem espero que seja a mesma que eu lancei aqui em cima.

**[09:38]** Ok, aqui eu tenho que dar o await e eu também espero que ele tenha chamado esse carinha aqui. Deixa eu só dar um ctrl c nesse cara. Eu espero também que o nosso Gênero repositório de mocs tenha sido chamado, o método get dele. Então eu faço isso aqui. Um get com esse gizde e com qualquer cancellation token pelo menos uma vez. Na verdade pelo menos não, exatamente uma vez. times11 Ok Só coloquei esse carinha aqui, a linha de baixo para ficar um pouco mais fácil de entender certinho o que está rolando.

**[10:26]** Beleza, então. Eu verifico se ele chamou uma vez o get, se chamou com aquele gizde que a gente passou e se chamou com um cancellation token qualquer, se chamou uma vez e se deu exception. Opa, na verdade está errado isso aqui. Porque é assim. Primeiro eu tenho que executar a action, senão ele realmente não vai ter chamado. Bom, agora sim está tudo ok. Vamos ver se ele já vai passar nesse teste. Será que eu deixei o mesmo nome aqui? throw e throw. Não apareceu o nome ali. Deixa eu só rebuild aqui para ver o porquê. testes rebuild Será que algo está quebrando? Não, está passando. Vamos ver aqui.

**[11:15]** testes Cadê o nosso getGenerator? getGenerator Ok, vamos ver se passa também. Opa, perfeito. Passou então. Vamos rodar os dois novamente. Realmente o que a gente fez é ele retornar. Retornou bonitinho, mapeou bonitinho. O que a gente fez também é ele dar o exception ao invés de ficar sem exception. Veio do mesmo jeito que foi lançado lá dentro. Também veio bonitinho. Então, por enquanto é isso aí. Pelo menos o nosso getGenerator é bem simples. É isso aí. Já está pronto. Tanto os testes quanto a implementação. E na próxima aula a gente parte para o próximo videocase. Beleza? Muito obrigado por estar comigo em mais uma aula e até a próxima. Abração. Valeu.

---

← [Primeiro teste do use case GetCategory](../m08-use-cases-genre/f336-m08-a16-primeiro-teste-do-use-case-getcategory.md) · [Teste do DeleteCategory](../m08-use-cases-genre/f336-m08-a18-teste-do-deletecategory.md) →
