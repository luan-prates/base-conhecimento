---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 61
titulo: "Implementando o cenário feliz do ListVideos"
duracao: "17:08"
status: parcial
conteudo_id: 10091
video_id: "a9a4e0a4-2f5f-4a9b-bab4-15c983e20b48"
temas: []
---

# Implementando o cenário feliz do ListVideos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Teste do cenário feliz do ListVideos Part II](../m16-videos-use-cases/f336-m16-a60-teste-do-cenario-feliz-do-listvideos-part-ii.md) · [Verificando os casos de resultado vazio no ListVideos](../m16-videos-use-cases/f336-m16-a62-verificando-os-casos-de-resultado-vazio-no.md) →

## Transcrição

> A legenda da plataforma termina em 15:08 de 17:08. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E bom, a gente terminou o nosso teste ali do ListVideos. Se eu vier aqui tentar rodar, vai dar erro, né? Tá quebrando porque a gente ainda não implementou nada, né? Aqueles itens que a gente precisa, o input, o output. Então, a gente vai partir pra aula onde a gente implementa agora, né? Vamos lá, então. Aqui no Application, a gente vem aqui no Vídeo. E aí, a gente já tem o Create Vídeo, Delete Vídeo, Get Vídeo, Upload Vídeos e a gente cria o nosso ListVideos. E a gente vai começar pelo nosso Output. Vamos lá, Add. E a gente vem aqui na nova class e vamos criar o nosso ListOutput.

**[00:47]** ListOutput. Na verdade, ListVideosOutput. ListVideosOutput. E eu até havia comentado que a gente usaria Record, né? Mas como a gente usou uma parte com classe e uma parte com Record pra mostrar duas maneiras de fazer, esse carinha foi uma classe abstrata. Na verdade, o carinha que a gente tem que herdar aqui, né? Que é o nosso PaginatedListOutput e aí eu faço aqui pra ele o VideoModelOutput. VideoModelOutput. Então, esse carinha, ele é uma classe abstrata. Então, eu não vou conseguir fazer Record aqui. Vai ver que ele vai reclamar daqui a pouco. Record só pode herdar OutRecord. Então, a gente vai seguir usando o clássico, esse cara, por enquanto. Se a gente tivesse um Record abstrato lá, a gente conseguiria implementar tranquilo.

**[01:35]** Mas pra gente manter ali. Mas bom, se você está usando com consistência Record como todos os seus UseCase Inputs, Inputs de UseCase, então vai dar certo aqui. Como a gente começou a mostrar as duas maneiras, começou de uma e depois mostrou outra. Então, a gente não vai conseguir, mas aqui a gente vai pro clássico. Mas aí o ideal é seguir um padrão, né? Enfim, e manter ele. Mas aqui é porque a gente está mostrando várias maneiras de fazer, como a gente fez com validação, como a gente fez com algumas outras questões. Ok? Bom, ele está reclamando aqui. Acredito que caiu a pausa do construtor. Vou gerar o construtor. Beleza, parou de reclamar. Só quebrar aqui pra ficar um pouco mais fácil de ver, né? Ele vai gerar todo mundo aqui. Já vai chamar o Base com tudo. A gente não precisa criar nada aqui. Bom, por enquanto, pelo menos.

**[02:20]** Beleza, a gente criou esse cara. Só que aí tem outro cara que a gente também tem que implementar. Esse aqui a gente vai herdar. E tem um cara que a gente tem que implementar, que é o iRequest. Passando aqui o nosso... Ah, na verdade, é minto, né? Esse aqui não é o Request, né? Esse aqui é o Output. Então, está tudo belezinha. É isso que a gente precisa mesmo. Só implementar o nosso Paginated List Output. E, na verdade, o nosso Input vai ser lá no Input mesmo, né? Aí a gente mapeia ali a herda do Request. Na verdade, a gente implementa o Request, né? E herda também do Paginated List Input. O que a gente vai fazer agora, por sinal, vamos lá então.

**[03:05]** ListVideosInput. Add. Rewriting. É um class também. Ah. ListVideosInput. Ok. Remover toda essa galera daqui. Vai ser public class ListVideosInput. E esse cara aqui, ele vai herdar ali do Paginated List Input. E também, né? O nosso iRequest. Passando aqui o nosso... O nosso vídeo. O caso é o nosso ListVideosOutput.

**[03:50]** Vai ser o Output. Aqui ele está reclamando também o construtor. Ok. Mesma coisa. E aí a gente já cria o construtor. Não precisa implementar esse caso. Bom, beleza então. Input e Output criados. Agora a gente cria a nossa interface para seguir o que a gente já vem fazendo. Interface. Request. E aí, né? Essa interface aqui vai ser o nosso iListVideos. Isso. IListVideos. Isso. Que é o nosso user case. Vai ser aqui um public mesmo.

**[04:35]** Remover toda essa galerinha. E aí a gente coloca aqui, né? Que esse cara vai ser um iRequestHandler. iRequestHandler. E aqui a gente vai ter o nosso... O input, né? Vai ser o ListVideosInput e o Output. Vai ser o ListVideosOutput. Ok. IRequest, né? Com isso a gente não precisa implementar nada aqui. iRequestHandler. O Input e Output. É o que a gente precisa. E agora vamos de fato criar o nosso user case. E aí, vou pegar esse cara e vai ser o ListVideos.

**[05:29]** Ok. ListVideos. Vou pegar essa galerinha daqui. Esse cara que vai ser public. Public. Classic. ListVideos, né? E aí vai jogar o ListVideos. Ok. Ele já vai ter aqui pra implementar a interface. Certo. Entra aqui. Uma coisa que a gente sabe é que esse cara vai ter repositório, né? Então, private read-only. Opa. Private read-only. E aí vai ser o nosso P. VideoRepository. Underline. Repository. Na verdade, underline é VideoRepository. VideoRepository. Ok. E aí, esse cara a gente vai receber no constructor.

**[06:16]** A indicação de dependência. Vamos lá. GenerateConstructor. Ok. Perfeito. Então, recebi esse cara no constructor aqui. Posso usar uma expression. Esse cara aqui eu já sei que ele vai ser esse. O input, né? AconciliationToken. E o que eu farei? Eu vou chamar o nosso repositório. Repository. Que vai... Output. Na verdade, vai... Search. Result. Vai ser igual a... Uma await aqui nesse cara. Await nosso repositório. E a gente vai chamar o search. Porém, cadê o search? A gente não tem. E a gente não tem esse cara porque a gente...

**[07:03]** Não... A gente não colocou aqui, né? Ele não está marcado, né? Que esse contrato vai estender o contrato tanto do GenerateRepository quanto do SearchableRepository. Então, a gente vem aqui e faz também o contrato do searchable. E searchable. Repository. De vídeo. Vídeo. Ok. Vou quebrar aqui só pra tentar ficar mais fácil de ver. Beleza? Ele vai implementar esses dois caras. A gente volta nesses dois caras aqui então. E aí? Agora eu vou ter um search aqui. Vou apagar aqui. Já acho o search. Porém, esse search vai receber os dois caras, né? O nosso conciliationToken e o input. Vou deixar o input aqui. O conciliationToken a gente pode mandar... O conciliationToken a gente recebeu, né? ConciliationToken que a gente recebe aqui.

**[07:51]** Acho que a gente não precisa fazer isso aqui. E aí o nosso input... A gente vai acabar... Acho que já tem um mapper pronto, né? Deixa eu só confirmar. Como que a gente fez no category aqui? No gem, por exemplo. No nosso list, a gente instancia... A gente mapeou. A gente já tem o TrueSearchInput, né? Então eu posso só pegar o input aqui. TrueSearch... Ah, na verdade... Os caras de input. Agora sim. Input. TrueSearchInput. A gente já criou esse método abstrato que já vai fazer isso pra gente. Na verdade, esse método não é abstrato, né? Criou esse método na classe abstrata.

**[08:37]** TrueSearchInput, perfeito. E aí a gente vai ter o SearchResults. E aí a gente pode fazer o SearchResults, então, de... Fazer o mapeamento. Ah, bom, aqui a gente não tem... Não tem o mapeamento genérico. Acho que a gente vai ter que fazer. Então vamos só confirmar aqui. Como que a gente fez também aqui no ListDemos. Aqui a gente tem o Output. Então SearchOutput. Mas esse cara é bem específico, né? É, esse cara é bem específico. Então a gente vai fazer a mesma coisa. Vai criar um método. Mas antes a gente pode fazer o simples, né? Ver se passa. E depois fazer o mais complexozinho.

**[09:23]** Vou só fechar tudo fora esse cara aqui. CloseAllButThis. Ok. E... Aí ele tá perguntando se eu quero salvar o nosso application. Deixa eu ver só o que que tem aqui na application diferente. Acho que não mudou nada. Não mudou. Deixa eu só salvar. Ok. Fechar aqui uma vez, então. Ok. Bom, aqui então a gente vai... Vamos criar o normal mesmo, né? Aqui vai ser o return new ListVideosOutput. E aí a gente vai colocando aqui manualmente nosso page. O page vai ser realmente o SearchResults. SearchResults.page.

**[10:11]** FrontPage. Depois disso a gente vai ter que passar aqui o nosso perPage, né? A quantidade por página. Então eu acho que o SearchResults tem... Vamos ver. FrontPage, total e perPage. Tem sim. Outro ponto aqui que a gente vai ter... Vai ser o total. Que o SearchResults vai precisar de também. SearchResults.total. Pronto. Ok. E aí a gente tem também o SearchResults. Ele tem os itens dele, né? SearchResults.items. Só que esses itens são do tipo vídeo. E a gente precisa dos itens do tipo ListVideoOutput, né? Então eu posso vir aqui no items. Dar um select. E nesse select aqui eu passo o nosso VideoModelOutput.fromVideo.

**[11:06]** E aí ele vai chamar, porém, está faltando o toList aqui para ele retornar como... É como vai no Marabu aí, como uma lista certinha que é o que ele espera. E bom, até aqui então acho que é isso. Deixa eu só então... Na verdade aqui eu não precisava nem quebrar, né? Não precisava colocar assim. E aqui eu poderia só passar o Result. Result. Perfeito. Bom, acho que é isso. Vamos ver se o nosso teste vai passar. Run. Opa, algo deu errado, vamos ver o que foi.

**[11:58]** Ela deveria ter usado o UseCase igual a gente fez. A gente fez. Lá em cima, ok, UseCase aqui. VideoPostalSearch, né? SearchInput. Esse cara está dando algum erro aqui. Vamos ver então o que é. Antes a gente tinha RecallReceiver. TaskList. ListVideo. ReturnAsync. Does not... Ok. TaskSearchInput. ListVideo. Então tem a definition for ReturnAsync. Acho que eu pus ReturnAsync um pouco antes do que eu deveria. Na verdade é aqui que ele deveria estar.

**[12:44]** Ok. É, na área Fazenda ele já estava com alguns erros aqui. Acabou que passou isso aí. Vamos ver então. Tem mais algum pequeno probleminha. Vamos lá. Setup. Does not contain a definition for ReturnAsync. Eita, ué. Search. Nosso Search. Vamos só confirmar se o Search é... VideoRepository. Ok. Search agora, né? SearchRepository. Aí a gente tem aqui um Search. Que recebe um SearchInput. E um CastRegionToken. Esse cara é... É, ele realmente é... Ah, é que ele retorna um SearchOutput.

**[13:33]** Talvez ele esteja pegando algo nesse sentido. Ele não retorna a lista igual eu fiz ali. Ele não retorna esse cara. Ele retorna um SearchOutput. Então a gente pode fazer aqui um new... Search... Output. NewSearchOutput. Se ele consegue já pegar aqui. Nesse... Nesse cara aqui. A gente consegue colocar a CurrentPage. Vai ser a página 1 mesmo. Eu vou colocar igual o Input. Input.Page. Aí depois o PerPage. Vai ser o Input.PerPage. Input.PerPage. Na sequência vai ser o Total. O Total vai ser o nosso...

**[14:19]** ExampleVideosVideos.Count. E na sequência... O nosso Items vai ser de fato a nossa lista. Eu acho que eu só preciso fazer o... O que está encarando aqui? Using the generic type. Ah, pera. Eu decidi passar aqui. Eu ia falar que ele vai trabalhar com vídeo. Porém eu vou precisar do nosso... Domain. Antes.Vídeo. Deixa eu ver se eu coloquei aqui. DomainAntes.Vídeo. Beleza. Aqui eu acho que só para ficar mais fácil. Esse ReturnAsync. A gente vai acabar tendo que quebrar ele um pouco. Para a gente conseguir... Ver se está rolando. Perfeito.

**[15:04]** Vai retornar. É um SearchOutput. Com esses dados. Vamos lá.

---

← [Teste do cenário feliz do ListVideos Part II](../m16-videos-use-cases/f336-m16-a60-teste-do-cenario-feliz-do-listvideos-part-ii.md) · [Verificando os casos de resultado vazio no ListVideos](../m16-videos-use-cases/f336-m16-a62-verificando-os-casos-de-resultado-vazio-no.md) →
