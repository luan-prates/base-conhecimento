---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 9
titulo: "Refatorando os identifiers dos agregados"
duracao: "15:07"
status: transcrita
conteudo_id: 9769
video_id: "6be14964-b309-4adb-86d8-a9fc455d5292"
temas: []
---

# Refatorando os identifiers dos agregados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Criando o jpa repository de video](../m24-infrastructure-de-video/f330-m24-a08-criando-o-jpa-repository-de-video.md) · [Criando as migrations das entidades de video](../m24-infrastructure-de-video/f330-m24-a10-criando-as-migrations-das-entidades-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer um primeiro refactor aqui do curso. A gente vai refatorar a criação do identificador de categoria. Vamos começar por categoria, depois a gente vai mudando os outros. Por quê? Porque a gente, lá no começo do curso, a gente fez a parte de infraestrutura, mapeando o ID das nossas entidades como um varchar 36. E ele, no nosso domínio, é gerado a partir de um UUID. Acontece que essa não é a melhor prática. Ela não é a melhor prática e no domínio de vídeo, nas aulas passadas, eu andei explicando que a melhor prática é armazenar como o binary 16. Porque você ocupa bem menos espaço para armazenar a mesma informação.

**[01:01]** Todavia, a gente já está fazendo dessa forma. Armazenar o binário em si numa tabela é um pouco, como eu tinha justificado no começo também, é um pouco irritante, entre aspas, porque você vê o hexadecimal dele, os binários todos feios, não fica muito claro. E uma segunda boa prática, considerando que, de ponto de vista de performance, ele também vai estar bom, o maior trade-off é o storage, a quantidade de armazenamento, mas é armazenar com char 32. Ao invés de ser var char 36, char 32 fixo, porque a gente ocupa menos espaço, então pelo menos um byte a menos de espaço e a gente vai padronizar a geração desse UUID para sempre encaixar nesse char 32, que são todos os números e letras de um UUID menos os traços. Então, essa é a forma que a gente vai seguir daqui pra frente no curso 100% char 32. Até por conta da didática, de vocês verem o UUID mesmo, ele é um pouco mais fácil, mas lembre-se sempre que a melhor prática de todas para você poupar armazenamento a longo prazo é usando o binário 16. Mas ok, então vamos lá.

**[02:29]** Já mudei aqui o char 32 para a categoria, agora a gente vai lá no category ID e a gente vai ter que mudar esse cara aqui. Ele está aqui embaixo, gerando a partir de um UUID, ele basicamente, deixa eu até já inverter a ordem aqui, porque esse chama esse que chama esse, beleza. Então, toString, toLowerCase, e aí a gente vai usar aqui o replace disto para isto. E pra não ter que ficar repetindo isso aqui em todo o lugar, a gente vai criar um útilzinho. Deixa eu ver aqui onde a gente está, estamos aqui.

**[03:16]** Vamos criar um útilzinho aqui, ID úteis, para a gente deixar aqui, não ter que ficar copiando e colando e acabar de repente se esquecendo. Então, como é uma classe de úteis, eu vou colocar o construtor privado dela como final, para que ela não seja estendida, porque o papel dela vai ser expor apenas métodos estáticos. Então, public static, vamos retornar uma string, e aí vamos colocar aqui o UUID e retornar um UUID.random e isso aqui. Então, eu vou encapsular esse cara aqui, beleza. Então, ele gera um UUID de novo, chama toString, toLowerCase e faz um replace de tudo que é traço para string vazio. E aí aqui a gente pode simplesmente usar este cara aqui como o cara principal, e esse aqui meio que ele cai em desuso, a gente não precisa mais dele. Beleza. Vamos fazer isso. Na verdade, a gente vai fazer primeiro só para a categoria, depois a gente faz para os outros. Então, agora que a gente mudou esse cara, vamos rodar os testes para ver se quebra. Então, deixa eu rodar os testes do domain primeiro para ver se tem algum quebrando.

**[04:41]** Aproveitar que a gente está aqui, já deixa eu refatorar esse cara aqui também, a gente pode colocar ele aqui direto. Então, o do domain não quebrou, beleza. Vamos rodar agora a application. Beleza, também passou, agora a gente roda por final infraestrutura. Opa, teve um aqui que, deixa eu ver aqui que ele quebrou, .categoryId, videoCategoryId, ah tá, aqui a gente está mapeando como o id. Então, vamos fazer o seguinte, vamos aproveitar e vamos ir lá no nosso videoId e vamos mudar também. Esse cara está ok, na verdade a gente vai vir aqui no videoJPAEntry mesmo e vamos mudar, ele não vai armazenar um id, ele vai armazenar string igual os demais. Então, deixa eu até padronizar esse cara aqui, então id, beleza, aqui é string mesmo e aqui é o que vier do banco. Show de bola.

**[06:07]** Aqui, categoryFrom, ah tá, aqui é o que estava mapeando, na verdade isso aqui é string, string, vamos colocar tudo pra string aqui. Esse cara é string, esse cara é string, todos esses caras são strings. Beleza, então agora já está ok. E aqui também é string, porque tudo que era o id não vai ser mais id, vai ser string. Deixa eu aproveitar e já modificar aqui também. Esses caras aqui, tanto video, genre, tudo isso aqui que estava o id vai ser tudo string, então é só selecionar tudo, mudar para string e ajustar o outimport.

**[06:54]** Aqui talvez precise alterar, exato, aqui também precisa alterar, então a gente não vai ficar convertendo mais para o id. Então já diminui o risco de alguém colocar uma string que não é o id por engano e quebrar. Então a partir do momento que a gente gerou o id como string vai ser sempre esse cara. Aqui também a mesma coisa, tudo string. Beleza, e aí por último aqui a gente tira esse cast forçado aqui. Cast não, só construção forçada, beleza. Agora sim, aqui também é string. Aí show de bola, então vou aproveitar e vou dar o teste de tudo logo. Vou dar o teste de tudo. Beleza, deixa eu achar o que passou, vou focar nos que deram errado. Beleza, tá indo tudo bem, tudo passando. Imagino que vai passar já tudo praticamente. Então nessa aula a gente criou id úteis aqui para ele sempre gerar um id novo, para encapsular a geração de um id. Ele foi usado por enquanto apenas no category id

**[08:41]** aqui. A gente já pode também, como a gente já mexeu na parte do vídeo, já vamos fazer aqui o vídeo também. Cadê? Unique aqui. Vamos usar aqui id úteis.uuid. Beleza, esse from uuid aqui não precisa ter, a gente não vai usar nunca mais ele. É só from string. Beleza, vamos ver se tem algum outro lugar que tá usando o uuid. Opa, deixa eu centralizar esse cara pra vocês. Vamos ver se tem algum outro lugar que tá usando o uuid. id úteis, ok. Esse aqui é um teste. A parte do cast member, do gênero. Tá, vamos aproveitar então, vamos fazer tudo nesse mesmo vídeo. Vamos aqui no cast member e no gênero já fazer também essa alteração. Tira esse construtor que recebe o uuid e aqui a gente já direto chama o id úteis.uuid. Agora vamos fazer para o gênero também. Remove o construtor que recebe o uuid e já chama direto id úteis.uuid. Perfeito, vamos buscar de novo pra ver onde que tem

**[10:21]** agora esse cara. mock. Bom, vamos fazer o seguinte. Nesse cara aqui, vamos também usar o nosso querido id úteis.uuid. Vamos ver onde mais tem. Get, pra usar como checksum. Então aqui a gente também usa, vamos encapsular. id úteis.uuid. Ok, substituir esses dois por id úteis.uuid. E por último esse cara aqui, id úteis.uuid.

**[11:12]** Tô só passando, formatando tudo, tirando os imports desnecessários. E beleza, eu vou rodar rapidamente o teste novo, né? Passando já a metade do domenio do application, a gente já sabe que não vai quebrar. E agora a gente deixou encapsulado o uso do uuid também, só naquela classe de id úteis. E a gente sempre retorna ele toLaborCase e com o replace do traço por string vazia. Legal. E como a gente já mexeu naqueles caras, faltou modificar aqui nos resources também, né? Então aqui ó, esse cara aqui, o que era var char 36, vai se tornar char de 32. E esse cara aqui, char de 32 também.

**[12:13]** Perfeito. Vamos rodar todos os testes. Legal, os testes passando bonito. Agora ele vai começar a rodar os de infraestrutura. É, já deu pra ver que a grande maioria já passou, né? Então, já deu certo. Bom, um resumo aqui então, né? A gente ao invés de seguir na abordagem de usar um binary 16 e ter que mudar tudo, a gente seguiu na abordagem de apenas otimizar o tipo do campo que tá armazenado no MySQL. Então a gente agora tá usando char 32 ao invés de var char 36.

**[13:12]** A gente encapsulou toda a geração do UUID pra aquele ID útil, onde a gente gera a partir de um UUID, chama o toLaborCase e faz o replace de traço pra string vazia, pra ficar tudo concatenado em minúsculo. E também já ajustamos o vídeo pra ficar compliance com isso, e vale sempre lembrar. Dos benchmarks, a performance do binary 16 pro char 32, no ponto de vista de performance, não faz muita diferença. O que faz uma diferença boa é o ponto de vista de armazenamento. Assim, dessa forma, com o char 32, a gente vai precisar de muito mais espaço comparado a armazenar o UUIDs. Um outro ponto importante é que armazenar o binário direto, ele também é ruim porque a visibilidade na experiência do desenvolvedor pra um troubleshooting ou ali no banco de dados fica bem pior, porque você não consegue nem ver o UUID direito, fica bem confuso. Diferente dessa forma onde a gente armazenar string. Um teste quebrou aqui...

**[14:15]** Provavelmente é na comparação entre eles, então vamos fazer aquela comparação que a gente já conhece. Então, assert true, ponto size, equals, equals, ponto size, ee, ponto contains all. Aí, show de bola. Assim, não vai ser order by que vai atrapalhar mais o nosso teste, comparação mais correta entre listas.

**[15:02]** Mas é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando o jpa repository de video](../m24-infrastructure-de-video/f330-m24-a08-criando-o-jpa-repository-de-video.md) · [Criando as migrations das entidades de video](../m24-infrastructure-de-video/f330-m24-a10-criando-as-migrations-das-entidades-de-video.md) →
