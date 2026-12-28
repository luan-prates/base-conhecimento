---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de video"
aula: 7
titulo: "Testes integrados do método findAll do gateway de video"
duracao: "15:19"
status: transcrita
conteudo_id: 12678
video_id: "59bb52aa-7dda-4594-99d5-0c8ef2b38832"
temas: []
---

# Testes integrados do método findAll do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de video](f334-m21-gateway-de-video.md)

← [TDD e implementação do método findById do gateway de video](../m21-gateway-de-video/f334-m21-a06-tdd-e-implementacao-do-metodo-findbyid-do-gateway.md) · [Implementando o método findAll do gateway de video](../m21-gateway-de-video/f334-m21-a08-implementando-o-metodo-findall-do-gateway-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente vai começar o Find All do vídeo. Mas como ele tem certa complexidade extra, algumas coisas que eu quero ensinar para vocês, a gente vai separar em duas aulas. Então, a primeira a gente vai fazer os testes, que já tem bastante conteúdo, e aí na próxima a gente vai fazer a implementação da busca. Então vamos lá. O que a gente vai precisar para os testes? Vamos abrir aqui. A gente já tem aqui dentro de FlasherApture, Application FlasherApture. Aqui a gente tem o nosso vídeo, onde a gente vai fazer os testes. E a gente tem aqui o do gênero, que eu acho que a gente até pode copiar. Então E aqui temos o do gênero que podemos até copiar. Vamos no do empty. Vou pegar o do empty.

**[00:49]** Até aqui. E vou trazer para cá. E vamos ajustar. Antes de começar a ajustar eles, vamos começar com o mock videos. O método que vai mockar para a gente os nossos vídeos. Então, dis.videorepositor.save, videodocument.from, picture.videos.java21, e a gente também vai mocar o nosso querido system design e vamos criar um novo então system design como primeiro java 21 e aqui e esse vai ser o nosso terceiro vídeo de mock que é o goleng e a gente pode mudar aqui o um vídeo da linguagem Go.

**[02:08]** E aí aqui ó, a gente vai colocar true e true, a gente vai mudar, ao invés de ser um boolean randóbico, a gente vai colocar true e true, e aqui embaixo também, a gente vai colocar dados fixos então para esse cara aqui que se não me engano é o deixa eu ver as categorias a gente vai colocar a categoria sei lá meeting esse cara aqui que é os cast members vamos colocar o wesley e por fim a gente vai colocar aqui Golang como gênero. Aqui a gente vai colocar, no Java 21, lives, vamos colocar o castmember como Gabriel, e vamos colocar esse cara aqui como Java. E por fim, nesse aqui de cima vai ser aulas, a gente vai colocar como Gabriel de novo, e vamos colocar aqui como System Design.

**[03:18]** Aqui também, nesses booleans aqui, nesse, nesse, nesse, nesse, a gente vai colocar como True, Published True true e opened true também. Java 21, e aí vamos só mudar a descrição, Java for the winner. E aqui, assist and design no mercado livre, na prática, e o vídeo mais assistido. Ah, e o ano a gente pode colocar um pra cada um também. Então esse aqui 22, o de baixo do Java 21, 2023 e Golang 2024. E o rating também vamos colocar fixo. Por que eu estou colocando fixoo porque a gente vai usar esses caras como filtro então o do goleng a gente pode usar como livre o do Java 21 a gente pode colocar como 10 getName, deixa eu só ver o que ele quebrou, string, deixa eu ficar bem invertendo sem querer, ah não, eu mudei o cara errado, então esse aqui é rating10.name, e por fim, o do system.des gente coloca RATING 16.NAME Beleza, agora a gente já consegue usar os filtros em cima de cada um deles de maneira única E aqui a gente tem o system design, o golang e o java

**[05:01]** Show de bola Agora vamos adequar os testes então, give and empty videos when call finds all should return empty list aqui é video search query aqui é video gateway só que o video search query ele tem mais coisas então ele é lateral ele vai ser a page per page terms sorte da erection Rating, vamos colocar aqui então, expectedRating como mulo Então expectedRating Launched as integer, year, launched, e aí depois categorias, cast members e gêneros. Então aqui, categorias, cast members e gêneros estão aqui ó categorias castmembers e gêneros beleza então já temos aqui o nosso search vídeo search query bem populado ele vai buscar e vai retornar vazio

**[06:41]** é beleza então vamos nem adianta nem vamos executar porque não tem implementado, mas beleza, ele retornou vazio Vamos para o próximo Então, esse aqui é o primeiro Já preenchido Given valid term When calls find all should return elements filtered a gente tem o expected terms, page per page, items, total count, expected name, só que o expected name na verdade a gente vai mudar para expected title. Vamos chamar aqui o mockvideos video gateway e deixa eu trazer aqui o video search query a gente vai ter esse video search query e aqui vai ser o title beleza e o que a gente vai colocar aqui search title direction ask vamos trazer aqui esses outros caras aqui expected rating string nulo ou vazio expected year nulo ou vazio, cast members, categories tudo vazio e beleza e aí quem que a gente vai esperar aqui ó Nulo, vazio. Cast Members, Categories, tudo vazio. E beleza.

**[08:05]** E aí, o que a gente vai esperar aqui? Quando fizer uma busca por Go, na página 0, com 10 por página, vai ter um resultado que retornou de 1 de todos, de total. E o nome vai ser golang 1.22. Quando a gente filtrar por Javaav ele deve retornar na página 0, 10, 1, 1 ele vai retornar java 21 quando a gente filtrar por design ele vai retornar aqui o system design deixa eu até pegar o nome dele porque é um nome bem completo aqui. Então, aqui ele vai retornar esse nome aqui.

**[08:54]** Quando a gente filtrar por assistido, ele vai retornar isso aqui também por causa da descrição. Lembra, a categoria mais assistido. Deixa eu só ver se está isso mesmo. O vídeo mais assistido é o vídeo mais assistido beleza quando a gente filtra por ftw vai retornar java 21 e por último quando a gente filtra por linguagem linguagem vai retornar gol link porque tem tudo isso porque a busca é por texto é por termo é por título e por descrição então um desses garante que cada um dos da descrição e do título de cada um deles vai dar match show de bola então esse aqui já adequado agora é vamos pro de baixo deixa eu trazer isso aqui porque a gente vai precisar em todos eles de vídeos esse aqui muda pra isso e vídeo gateway aqui esse aqui é title então given valid category when calls find all should return elements filtered então esse a gente vai filtrar por categoria então deixa eu tirar a categoria daqui e juntar o resto beleza então as categorias que a gente vai ter meeting e quando filtrar por meeting vai ser goleng 1.22, aulas, lives e vazio.

**[10:55]** Ou seja, não usando o filtro at all. Então no aulas ele vai ser esse carinha aqui. E no lives é java 21. Show de bola. Deixa eu trazer esses carinhas aqui, isso aqui tudo, porque no fim a gente vai acabar precisando para o próximo que é o do cast member. Ah, talvez o cast memberember nem tenha ainda, né? Então, peraí. É, vamos copiar e colar e vamos criar o castMember aqui. Given that castMember, when calls find out, should return elements filtered. Então, pro primeiro, Java 21 aqui, ó.

**[11:43]** Java 21 aqui Opa, pera aí Java 21 aqui Vamos colocar aqui Para o Java 21 é o Gabriel Para o Golang É o Wesley E para esse do System design é o Luiz e no caso de ser vazio vai ser o goleng a diferença aqui agora é cast member então se cast member é igual a nulo, se não é isso aqui e esse é expected cast member e esse aqui é expected categories show de bola agora a gente vai copiar de novo esse aqui pra fazer o progênero então agora um progênero given value genre when calls final should return elements future beleza java 21 é j, Golang e System Design e a gente vai inverter aqui show de bola o próximo agora então é o do sort and direction mesmo então deixa eu ver se estamos chamandoa, e esse aqui expect-gembras.

**[13:33]** Esse aqui vala também. Esse aqui é video-gateway. Beleza, e aqui é title show de bola então given valid sort and direction quando eu filtrar por title o primeiro que volta é golang 1.22 e o último que volta é o system design deixa eu copiar aqui o system design beleza do created jet, o primeiro é o Deixa eu copiar aqui o System Design. Beleza. Do CreatedJet, o primeiro é o System Design e o último é o Java 21. Show de bola. Vamos para o próximo, que é o da paginação. Given Value de Page.

**[14:20]** Então, página 0. Ah tá, peraí, deixa eu trazer isso aqui, que a gente vai precisar no lugar disso aqui, mockvideos, video gateway, title. Então, página 0, quem volta é o goleng 1.22. Na página 1 é o java 21 e na página 2 é o tal do system design. Deixa eu pegar aqui, system design. Beleza. Olha lá, é isso. Apenas 15 minutos para conseguir fazer correto todos os testes, mas são cenários que vão deixar muito bem cobertos os nossos testes de busca.

**[15:13]** Combinado? E aí na próxima aula a gente faz de fato as buscas. Até já.

---

← [TDD e implementação do método findById do gateway de video](../m21-gateway-de-video/f334-m21-a06-tdd-e-implementacao-do-metodo-findbyid-do-gateway.md) · [Implementando o método findAll do gateway de video](../m21-gateway-de-video/f334-m21-a08-implementando-o-metodo-findall-do-gateway-de-video.md) →
