---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 28
titulo: "Testando a busca básica do Video Repository"
duracao: "12:58"
status: transcrita
conteudo_id: 10391
video_id: "73ee833a-8c7d-4302-ab48-7b14a5abdbc9"
temas: []
---

# Testando a busca básica do Video Repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando corner cases do GetIdsListByIds no castMemberrepository](../m17-videos-repository/f336-m17-a27-testando-corner-cases-do-getidslistbyids-no.md) · [Implementando a busca básica do Video Repository](../m17-videos-repository/f336-m17-a29-implementando-a-busca-basica-do-video-repository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, beleza? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Então, nessa aula a gente vai começar os testes, né, referente ao nosso search, ok? Search do repositório de vídeo. Então, vamos lá, vou fechar tudo isso aqui, né, que a gente abriu bastante coisa nas outras aulas. Vamos lá no nosso teste do repositório de vídeo. Vídeo repositório teste, ok? E vamos criar o search, né? O primeiro teste que a gente vai fazer no search é fazer um search bem comum até, né, só sem passar nada e ver se ele traz tudo ali, né? E depois a gente faz o search para cada filtro. Primeiro só para a gente fazer a implementação dele mais tranquilinha. Vamos lá. Vou pegar aqui embaixo.

**[00:46]** Esse cara aqui. Beleza. E aí esse cara vai ser o nosso... Na verdade não vai ser o get, né? Vai ser o search. E aí só o search padrão. Search. A gente vem aqui e dá um search. E o que a gente vai fazer? A gente vai cadastrar diversos itens, né, diversos vídeos aí e ver se ele vai retornar certinho depois, né? Então, vamos só criar uma lista aqui. Vou pegar um aqui que a gente já esteja trabalhando com lista. Acho que é esse aqui, né? A gente cria... não, a gente cria só um. Eu acho que talvez a gente não tenha nenhum que a gente criou a lista.

**[01:35]** Deixa eu ver lá na nossa fixtures se a gente já tem a lista em get list, né? A gente tem um get example vídeo, get random rating, get title. Ok. Get random catch name, get example catch member. Get get category, get random, get get general name, get random, get value of video with all properties, value of image. É, ok. Então agora a gente vai criar um get example list, né? Vai retornar uma lista. E para esse get example list, vamos dizer que a gente também poderia passar para eles algumas strings. Se a gente quiser ter alguns nomes. Ou... é, a gente poderia passar os títulos que a gente quer, né?

**[02:20]** Talvez até a descrição, mas por enquanto vamos focar no título. E vamos lá então. Vamos voltar ali. Então, a gente tem o get example video aqui. Por hora, não precisa ter todas as propriedades, né? A gente pega só esse cara aqui. E acaba criando com ele mesmo. Vamos lá então. Só que aqui em vez de ser apenas um, a gente vai pegar uma lista, né? Pode ser uma lista mesmo aqui, a gente não precisa. Get example video list. Example video list. Ok. E aqui a gente usa o cara de cima, né? Aqui eu primeiro passo um... Eu posso passar um contador.

**[03:08]** Ou também, né, uma lista de nomes. Vamos pensar. A princípio, eu vou passar um contador, né? É, eu acho que vai acabar tendo dois métodos, né? Um que vai criar com esse contador. E aí vai ser o que a gente vai fazer aqui, que só vai criar. E depois a gente faz um outro método para gerar com os nomes, né? Então vamos lá. Eu vou criar aqui um int. Count, né? Que é o número de itens que eu quero gerar. Por exemplo, vai ser 10. Eu venho aqui, né? No meu enumerable. No range. E aí eu vou do 1 até o meu count. E para cada um desses eu gero um item, né? Um get example video. E dou um to list ao final. E retorno esse cara.

**[03:53]** Então pronto. Vou gerar 10 caras aqui para mim. Belezinha. Isso foi preciso por enquanto. Lá no nosso teste. Deixa eu voltar lá. Beleza. Use search. Então vamos lá. Vamos gerar 10 caras aí para a gente. Então var example videos list. Igual a nossa fixture ali. Get random videos list. Na verdade não, né? A gente colocou get valid. Vamos ver ali como a gente colocou mesmo. Get example videos list. Poderia ser get random também, né? Get random videos list. Mas get random vai na mesma então. Tranquilo. Retorno esse cara.

**[04:38]** Belezinha. Bom, aí na sequência o compiler já criou aqui algo para a gente. Vamos ver o que ele criou, né? Ele já extensionou aqui o dbContext. Ok. Esse dbContext só para a gente deixar um pouquinho mais... Isso aí vai ser o nosso dbContext do arrange. Então arrange. dbContext. Belezinha. Create dbContext. Ok. Aí a gente dá um arrange dbContext videos.addRange. Adiciona os vídeos. E dá um saveChanged para salvar esses vídeos. Ok. Pronto. Tenho ali os vídeos já salvos no meu dbContext. Aí na sequência o que eu posso fazer? Eu posso já criar um outro dbContext que vai ser o meu dbContext.set.

**[05:23]** Var. Act. dbContext. dbContext vai ser igual a minha fixture. Create dbContext. Passando o true para ele manter o estado. E aí eu vou criar o repositório. É, isso aqui mesmo, né? Posso dar um var aqui para gravar o repositório. VideoRepository igual a new. Repository.videoRepository. Passando dbContext. Beleza. Criou o repositório que a gente quer. E agora a gente cria o input da busca. Mas esse input vai ser bem tranquilo. Vem aqui. Var. Search. Input. Igual a new. Search. Input. Search. Input. Ok.

**[06:08]** E só para a gente lembrar como que é o search input. Até pode ser assim mesmo. Mas eu não lembro se ele... Vamos usar aqui public. Beleza. A gente tem que passar essa galerinha aqui, né? Então beleza. Base, etc. A gente passa aqui. Está abrindo o construtor. Vamos passar lá. Vai ser melhor. Mas aí aqui... Eu já vou gerar um cara que vai trazer tudo, né? A página. Eu quero a página 1. A quantidade de itens. Vou colocar para mim os 10 itens mesmo. Na verdade eu vou colocar 20, né? Para garantir que está abrindo somente os 10. Search. Não vou passar nenhuma busca. Aí a gente tem também o orderBy. Não vou passar nenhum orderBy. Pode ser o default mesmo. Eu posso vir aqui e dar um default. E o searchOrder.

**[06:54]** E aí eu também não preciso. Posso deixar o default. Na verdade esse orderBy aqui... Eu posso passar vazio. E esse aqui sim eu passo o default. Beleza. E... Belezinha. Então agora... Eu vou executar de fato, né? Então eu vou vir aqui. ViewDepository. Depository.Search. Aí eu passo o searchInput. Um canceleiro e um token. E pego o result. E aí... Tem que dar o await, né? Guardo o result. Eu dou o await. Executo o nosso search. E vou. Vou fazer o search ali. Belezinha. Ah... Ok. Até aqui então tudo bem. E agora eu vou ter que pegar esse result. E fazer alguns checks nele, né? Result.

**[07:39]** Ponto. Ah... E aí eu preciso verificar. Né? Aqueles itens. Que eu tenho o itens aqui, né? Should. Headcount. E aí tem que ter retornado a minha galera toda. Do ExampleVideos. ExampleVideos.Count. Beleza. E também... Eu já tenho aqui um itens. Na verdade nem itens, né? Eu tenho aqui um count, se eu não me engano. Na verdade vamos lá no result só para encher. Na verdade eu tenho o total, né? Total per page e current page. Então, ok. O total... O total tem que ser... O total que tem. Que também é 10, né? Should be...

**[08:24]** 10. Ok? Ah... E aí eu tenho o page também. Então, o meu result page tem que bater com o meu input, né? Page... Current page, na verdade. Should be... E aí pode bater com o meu input ali. SearchInput, né? SearchInput.page. E também o per page, né? O per page tem que bater com o meu input também. Que é o per page. E aqui também é per page, né? Per page. Belezinha. E agora a gente acaba tendo aqui, né? A gente vai verificar também se o result trouxe a galera certinha, né? E aí novamente no resultItems. E aqui eu posso até também falar que o resultItems should not be new, né?

**[09:10]** Should not be new. E vamos lá. E aí eu vou até fazer um for instance, cara. Result... Result. Item. Na verdade é melhor... Eu já vi que eles batem, né? Então eu posso dar um ponto item aqui. Ponto. Será que eu quero um for it? Item. Então, na verdade... Should list. E aí eu dou um for it nesse cara. E aqui é o resultItem. Result... Item. E aí eu mando bala em um teste aqui pra ele. E vamos lá, né? O que a gente pode testar aqui?

**[09:56]** Na verdade eu vou primeiro verificar, né? Pegar o item ali. ExempleItem. Vai ser igual, né? E a gente vai lá no nosso exemplo... ExempleVideosList. FirstOrderFull. E aí eu pego o ID desse cara, né? Então, aonde... O ID, né? Bate com o meu resultItemId. ResultItemId, beleza? E aí eu posso... Cair para as visualizações. Então a primeira coisa é verificar se esse... ExempleVideosList, né? Should not be nul. Should. Ponto. Not be nul. Beleza. A primeira coisa é não ser nul. E aí a gente começa, né?

**[10:44]** E aí eu posso... Não vou verificar tudo também, mas vou verificar aqui... Na verdade, eu acho que aqui a gente pode verificar tudo sim. Mas para isso eu vou acabar pegando aqui já... Algum carinha que a gente já tem verificando tudo. Aqui o primeiro carinha que a gente tem, a gente já faz uma verificação bem legal, né? E a gente vai seguir nela. Então... Tem que bater com esse cara, porque a gente não tem nada inserido. Então eu vou fazer igualzinho a gente fez lá nele. Só que aí tem algumas mudanças, né? O nosso DBVideo aqui, na verdade, passa a ser o nosso... Na verdade, o Mintro, né? É o ExampleItem, o ResultItem que tem que bater com o nosso ExampleItem. Então tudo aqui vira o ResultItem. O Opened.

**[11:31]** Published. O nosso CreateDex. O nosso Duration. Nosso Rating. O Thumb. Ah, Thumb na verdade, né? ThumbHouse também. Media. Trailer. Tudo tem que passar por esse cara. E ali na sequência também a gente precisa que... ExampleItem, né? A gente chama de ExampleVideo. Vou fazer... Vou trocar o nome dele. Que aí fica legal. Então, ExampleVideo. Que aí vai bater com o que a gente já tem aqui. E aí fica legal. Aqui eu já tenho esse cara no olho em cima. Então, boa. Vamos lá. Vamos testar esse cara pra ver se ele vai passar. Agora a gente já está no nosso repositório de vídeo.

**[12:16]** Então, vídeo repositório aqui. A gente rola um pouquinho pra baixo. Tem aqui esse cara. E roda. E vamos ver. Tá lá, né? Chegou o erro aqui de... Not ImplementedException. Então, beleza. Não está implementado por enquanto. Tudo certo. Era isso que a gente esperava. Na verdade... É isso aqui. E na próxima aula a gente parte pra implementar ali essa primeira versão da busca. Onde a gente só quer que traga uma lista de dados. Belezinha? Bom, brigadão por estar comigo mais uma aula. E até a próxima. Valeu. Abração.

---

← [Testando corner cases do GetIdsListByIds no castMemberrepository](../m17-videos-repository/f336-m17-a27-testando-corner-cases-do-getidslistbyids-no.md) · [Implementando a busca básica do Video Repository](../m17-videos-repository/f336-m17-a29-implementando-a-busca-basica-do-video-repository.md) →
