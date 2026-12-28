---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 36
titulo: "Implementando a ordenação no search do VideoRepository"
duracao: "16:07"
status: transcrita
conteudo_id: 10399
video_id: "82c80729-72b2-4588-bab0-2074aa8d40f4"
temas: []
---

# Implementando a ordenação no search do VideoRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando a ordenação da busca no Video repository](../m17-videos-repository/f336-m17-a35-testando-a-ordenacao-da-busca-no-video-repository.md) · [Testando o retorno dos relacionamentos no search do VideoRepository](../m17-videos-repository/f336-m17-a37-testando-o-retorno-dos-relacionamentos-no-search.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar para o segmento, né? Na última aula a gente fez ali a questão da ordenação e agora a gente vai de fato implementar esse cara, né? Se a gente rodar aqui, a gente vai ver que ele ainda não está rolando. Vamos lá. Ok, a gente tem algumas ordenações que estão dando ruim. Vamos rodar todos aqui só para ver se está tudo passando e somente esse cara está dando ruim mesmo. Isso mesmo, todos passando, somente ele dando ruim. Vamos lá então resolver, implementar esse cara que é o que está faltando. A gente vai fazer um pouquinho diferente dessa vez. A gente vai usar o pattern matching, né? Que é um carinha novo aí do C Sharp, se não me engano 9 ou 10, mas vamos utilizar ele aí só para mostrar uma diferença de como a gente fez as outras vezes, né? A gente utilizou a nova sintaxe do switch, mas não usou o pattern matching e agora a gente vai usar.

**[00:48]** Então primeiro aqui, a gente passou, a gente já deu o where e vamos para a ordenação. Então o que a gente pode fazer aqui? Eu posso fazer o seguinte. Eu vou pegar o meu input e vou dar um switch em cima dele. Switch. E em cima desse switch aqui eu faço assim. Na verdade eu faço isso aqui, né? E aí aqui eu posso colocar... Opa, o compiler esquentou. Deixa eu ver se o compiler vai deixar... Isso... Deixa eu só ver aqui. É, mas aqui ele acabou trazendo algumas coisinhas que não ficou tão legais, né? O que ele está falando aqui, deixa eu só ver. Esse carinha aqui não pegou, será que deveria ser switch?

**[01:43]** Switch esse cara? Pois não, é isso mesmo, né? Esse carinha aqui. E aí a gente dá o switch em cima dele. Mas é porque eu preciso de um statement aqui, né? Então... Vamos ver aqui o que a gente consegue fazer. Esse cara precisa dar um statement. Então, o que a gente vai fazer? A gente vai retornar aqui, só para retornar algo. Return carry, né? Na verdade... Vou fazer a própria carry. Carry igual... E aí eu faço isso. Porque é a forma que eu vou realmente retornar ela aqui. Eu quero retornar ela. Então, beleza, né? Eu não consigo fazer assim direto, né?

**[02:29]** Porque eu preciso que esse cara esteja fazendo algo. Dando um assign a alguém. E aí o que a gente pode fazer aqui usando o pattern matching? Eu posso dar o sort aqui e realmente vai estar, né? Mas aí... Vamos lá, na verdade é o sort. Ah, na verdade é o order by, né? Então eu posso dar aqui o order by title. E aí se for order by title e... Se o order... For... Nosso search order... Ask. Então, se é title e é ask, o que eu posso fazer? Eu venho aqui. Carry. Aí eu nem preciso do carry, na verdade. Na verdade, ele acabou fazendo aqui duas vezes. Não precisaria disso. Eu posso vir aqui. Carry. Order by title.

**[03:15]** E como a gente já vinha fazendo. Aí depois eu dou um then by id, né? Then by id. Ok, vai ordenar então primeiro ali pelo nosso vídeo title. Que é o que a gente pediu. Depois pelo id. Ok, já que é ascendente a ordem, né? E aí a gente vai continuando aqui então. E quando for title. Mas... O order for... Desk. Aí vai ser a mesma coisa. Order by... Descending. Then by... Descending pelo id. A gente vai ter o title, né?

**[04:01]** Outra coisa é a gente vai ter o próprio id também. Então vamos colocar aqui. Id. E aí aqui a gente... Order by descending pelo id. A gente pode arrancar essa carinha toda aqui. Ok. Esse quando for descending, né? Quando for ascending a gente pega o id para que ascende. Colocar aqui também. Id. Id. Order by... Search order. Ascending. Então vai ser o id ascending. Ok. Order by id ascending. Beleza. E aí a gente tem o... A... A nossa lata de criação também, né?

**[04:47]** Que é o createDesk. Primeiramente aqui o... O ascende, né? Mas vamos fazer aqui mesmo. Quando o order by... For... Created at... Que é a ordem por ascendente. Eu venho aqui no order by pelo createDesk. Vídeo. Vídeo. CreateDesk. Ok? E caso contrário, né? Quando for o createDesk com o order by mais for descending. Descending. Aí eu dou um carry. Order by video. Ok. Até aqui. Só que é o order by descending. Descending. E aqui? Curie. String. Order by descending. Vídeo. Title.

**[05:33]** Não precisa ser descending, né? Vai começar do maior? Não. Vai começar do menor mesmo. E aqui eu posso dar um dnby. dnby.id. Bom. Belezinha. Daria pra gente fazer assim, né? Utilizando o pattern matching aqui. A... A única coisa aqui, eu acho que não vai dar certo. Vou dar um shoot flower aqui. Será que... Já acabaram pegando, né? Eu acho que esse carinha, ele pode vir ou pode não vir. Vamos ver como que a gente está passando ele aqui. A... Vamos dar o nosso teste, na verdade. Os testes.

**[06:19]** A gente tem aqui os testes. A verdade é o integration, né? Repositório. Repositório. Vídeo repositório. Vamos rolar pra baixo aqui até o nosso teste. E aí o que ele está recebendo aqui? Ah, é minúsculo mesmo. Aí a gente pode cuidar de sempre deixar esse dado normalizado, com o minúsculo então. Ou também aqui, qualquer coisa, a gente vai lá e seta esse carinha pra minúsculo. Mas perfeito. Então eu acho que o nosso teste vai passar. Vamos ver aqui. Vamos primeiro dar um review aqui pra ver se está bonitinho. Aí eu seto a query aqui e recebo ela de volta, né? Então eu vou acabar subscrevendo o que já estava. E ao final, ele vai executar com esse ORDER BY.

**[07:05]** É, é isso. Vamos ver então se os testes vão passar. Opa, quase todos passaram, né? Exceto quando eu passo ORDER BY CREATED AT. Ah, e aí é por causa da maiúscula, né? CREATED AT. Então o que a gente pode fazer? A gente pode usar o WHEN também. A gente tem a cláusula do WHEN, quer ver? Vamos tentar lá. E é mais pra mostrar pra vocês, o pattern matching também. Acho que aqui a gente pode então talvez usar o WHEN. Acho que aqui não tem muito o que a gente fazer pra esse cara ficar minúsculo.

**[07:53]** Mas, deixa eu ver se eu consigo usar o WHEN direto aqui. Acho que não, né? Eu vou ter que esse INPUT aqui, ele é um tipo SEARCH INPUT. Então, SEARCH INPUT E WHEN E aí a gente pode acabar trabalhando aqui então com o . ORDER BY IS Mas aí a gente consegue aqui fazer o nosso TO LOWER, né? Ok, eita.

**[08:39]** Na verdade ele acabou pegando demais, né? TO LOWER E ORDER BY TO LOWER IS E aí a gente passa aqui, né? TITLE Então esse ORDER BY já sai daqui. E esse cara aqui, acho que a gente pode colocar ele aqui e fazer um RAND. Eu não precisaria do RAND aqui. Na verdade tem uma maneira talvez esse cara seja o primeiro que eu tenho que fazer. SEARCH INPUT SEARCH IS Olha que vai ter que acabar usando o AND mesmo, então vamos voltar aqui, na verdade.

**[09:33]** Na verdade eu acho que eu voltei demais, né? Então SEARCH INPUT IN WHEN IN.ORDER BY O que ele está reclamando aqui? Dá um UNDERLINE INPUT UNDERLINE INPUT Só para a gente testar. E aqui ele está reclamando que The first operand of IS or AS operator may not be a lambda expression anonymous method. Sim, mas não é, né? WHEN... Será que eu poderia só pegar o INPUT aqui? Eu precisaria fazer esse cara.

**[10:25]** WHEN INPUT ORDER BY IS Boa, boa. Perfeito, então. E aqui eu também conseguiria pegar o INPUT, né? INPUT IS E fazer igual a gente fez ali. Que era isso aqui. AND INPUT IS Na verdade, UNDERLINE INPUT Ele traguei aqui, vamos só quebrar esse cara. WHEN IS tal, tal, tal. Ah, aqui eu acho que vai ser um E mesmo. E INPUT IS Então, INPUT WHEN INPUT ORDER BY TO LOWER IS TITLE E ESC Acho que aqui a gente não conseguiria fazer esse carinha antes.

**[11:21]** Vou só fazer um teste. No fim eu ia acabar precisando desses carinhas da frente. E mesmo com E AND É, então a gente conseguiria fazer um INPUT, INPUT, INPUT ORDER BY IS LOWER IS TITLE A gente consegue fazer isso. Outra maneira, acho que a gente não conseguiria. WHEN Vamos ver se ele pega com INPUT INPUT ORDER BY Vamos ver se ele consegue pegar esse cara. Ah, boa, a gente consegue também sem precisar fazer aquele E.

**[12:11]** Então, isso daqui, quando INPUT ORDER BY TO LOWER IS TITLE Beleza. Aí a gente pode continuar com os demais nessa mesma pegada. Aqui a gente pode tirar esse cara. Vai ser quando esse cara WHEN E aí a gente volta novamente para o nosso INPUT PONTO Nesse carinha aqui é o nosso ORDER BY Continua ali sendo ORDER BY ORDER BY PONTO TO LOWER E aí o que esse cara tem que ser dessa vez? Continua sendo TITLE, porque esse aqui é o inverso, o DESK E TITLE Belezinha.

**[12:57]** Aqui a gente tem outro ORDER BY com ID Esse carinha daqui a gente pode deixar, porque esse cara não houve problema nele, mas a gente também pode já passar, vai ser bem tranquilo aqui, eu pego esse cara E aqui eu dou WHEN WHEN INPUT PONTO E aí a gente pega o nosso ORDER BY PONTO TO LOWER IS E aqui a gente já tem o ID Mesma coisa aqui no de baixo, a gente arranca esse ID daqui, a gente dá WHEN E aí novamente, nosso INPUT PONTO ORDER BY ORDER BY PONTO TO LOWER IS ID E agora, isso tudo a gente fez por causa desse próximo cara, mesma coisa Deixar no ORDER aqui, deixar no ORDER aqui também E completar com WHEN WHEN INPUT DOT Aí a gente segue no ORDER BY ORDER BY TO LOWER IS E aí a gente tem o nosso CREATED AT, minúsculo E no de baixo aqui a gente deixa a mesma coisa, só copia o WHEN E o último Esse cara, vai ser o ESCAPE Que é quando não achou, e a gente manda embora Vamos ver se esse carinha vai passar Vamos lá, vamos rodar E belezinha, tudo passou

**[14:39]** Ou seja, é uma outra maneira de a gente fazer, também legal Com o Papermatching, com a nova maneira de fazer os switches, a gente pode até aqui Fazer o seguinte, vem aqui Colocar o EXTRACT METHOD E aí a gente pode Pôr RESEARCH ORDER BY Vai passar o INPUT e a CURY, e vai passar aqui pra baixo, agora a gente fez o outro mesmo, e aí Eu posso até Fazer esse cara retornar a CURY Ele já retorna a CURY aqui, então nem precisaria desse cara, eu poderia fazer o seguinte Acredito que eu posso Vamos fazer um teste E boa Ele já vai retornar pra gente O A CURY Que a gente vai colocar aqui Vamos ver aí se continua Tudo passando bonitinho Vou rodar aqui, e aí a gente Usou uma maneira diferente, ao invés de usar o switch padrão Como a gente usou da outra vez Lá a gente usou a nova sintaxe, mas não usou o pattern matching Aqui é com o pattern matching, tudo certinho Vamos ver na hora Nos outros, na hora que a gente passar qualquer coisa E segue tudo passando Belezinha? Bom, obrigado Por estar comigo mais uma aula, e até a próxima, valeu

---

← [Testando a ordenação da busca no Video repository](../m17-videos-repository/f336-m17-a35-testando-a-ordenacao-da-busca-no-video-repository.md) · [Testando o retorno dos relacionamentos no search do VideoRepository](../m17-videos-repository/f336-m17-a37-testando-o-retorno-dos-relacionamentos-no-search.md) →
