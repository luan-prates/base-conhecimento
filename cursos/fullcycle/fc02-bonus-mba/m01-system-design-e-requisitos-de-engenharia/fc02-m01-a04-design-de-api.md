---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "System design e requisitos de engenharia"
aula: 4
titulo: "Design de API"
duracao: "05:44"
status: transcrita
conteudo_id: 15977
video_id: "0b7ab004-ea27-47fc-946c-b40339d67a4f"
temas: []
---

# Design de API

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [System design e requisitos de engenharia](fc02-m01-system-design-e-requisitos-de-engenharia.md)

← [Entidades Core](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a03-entidades-core.md) · [System design](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a05-system-design.md) →

## Resumo da plataforma

### Endpoint derivado do requisito funcional
O endpoint de alto nível nasce diretamente da ação descrita no requisito funcional. Retomando o cenário de solicitar corrida, a operação principal é o passageiro pedir uma nova corrida a partir de uma origem e um destino; isso já sugere um `POST` associado a essa ação. Em System Design, o objetivo não é fechar um contrato completo, mas tornar explícita a intenção arquitetural da interação externa.

### Organização por recurso ou entidade principal
A escolha do caminho da API depende de qual entidade organiza melhor a semântica da operação. Como `rider` e `ride` já foram identificados no domínio, a API pode partir de `/rider/request`, `/request-ride` ou de uma estrutura centrada em `ride`, desde que a ação continue clara. O critério principal não é preferência pessoal, mas legibilidade: quem lê precisa entender rapidamente qual recurso inicia a operação e o que está sendo pedido.

### Payload mínimo
O payload mínimo contém apenas os dados indispensáveis para executar a ação principal. No caso de solicitar corrida, isso inclui a localização atual e o destino; em algumas variações, também aparece o identificador do passageiro. Esse recorte evita poluir o design com campos prematuros e ajuda a comunicar o núcleo da operação sem confundir implementação com intenção.

### Identidade implícita por autenticação
O identificador do usuário nem sempre precisa aparecer explicitamente no payload. Se a autenticação já fornece um token capaz de identificar o `rider`, a identidade pode ser inferida pelo backend e o `riderId` deixa de ser obrigatório na chamada. Essa decisão reduz redundância e deixa a interface mais limpa, desde que a origem da identidade permaneça inequívoca.

### Nomenclatura expressiva e clareza semântica
Nomes como `location`, `destination` e `riderLocation` existem para reduzir ambiguidade sem exigir documentação extensa. Uma nomenclatura expressiva permite que o significado do campo ou do endpoint seja percebido imediatamente, o que é especialmente importante em discussões de arquitetura. Clareza semântica vale mais do que aderir cedo demais a um formato detalhado ou excessivamente formal.

### Limite de detalhamento em System Design
Em System Design, o desenho da API deve permanecer em nível high level. Não é necessário escrever JSON completo, especificação OpenAPI ou todos os detalhes de validação para comunicar a operação principal. O foco está em mostrar quais endpoints existem, quais dados mínimos entram e como isso se conecta ao domínio já modelado.

### Ponte entre domínio e arquitetura
A API funciona como a ponte entre as entidades do domínio e a arquitetura externa do sistema. Lembra das entidades core já definidas: elas agora deixam de ser apenas estrutura conceitual e passam a orientar a superfície de interação do sistema. Quando a ação do requisito encontra a entidade principal e o payload mínimo, o domínio se transforma em uma interface arquiteturalmente compreensível.

### Aplicação prática no caso de solicitar corrida
Um desenho suficiente para esse cenário pode ser representado como `POST /rider/request` com `location` e `destination`, e opcionalmente `riderId` quando a identidade não vier do token. Outra alternativa é organizar a operação a partir de `ride`, desde que a criação da corrida continue semanticamente evidente. Se quem olha o endpoint entende imediatamente que o passageiro está iniciando uma nova corrida com origem e destino, o design já cumpriu seu papel nesse nível.

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou sobre entidades relacionadas, entidades core, e agora eu quero falar para você sobre o design de API. Isso aqui você tem que tomar muito cuidado, porque muitos desenvolvedores acabam pirando nessa parada, e normalmente, por exemplo, numa entrevista, você vai gastar um tempo gigantesco para fazer o design de uma API. O design da API no System Design, na realidade, ele vai focar principalmente nos recursos baseados nos requisitos funcionais. Então, quando eu vou falar que eu quero criar o design de uma API, eu vou fazer isso da forma mais simples possível. Por exemplo, o passageiro e o cliente solicitam uma nova corrida a partir de uma localização e um destino. Como que eu posso fazer isso?

**[00:50]** Eu posso colocar que eu vou ter um post, onde eu vou ter por exemplo, passageiro, né, ou rider, né, normalmente chama rider, ok? Barra rider, onde ele vai solicitar uma nova corrida, tá? Um rider barra request alguma coisa, tá? Então eu vou dar um exemplo aqui pra gente. Então esse cara aqui é um request rider barra request, né? Ou request ride. O nome que a gente quiser aqui. Legal? Uma vez que eu tenho essa informação, o que eu boto aqui na hora de eu fazer o design da minha API? Aqui de cara, o que você pode fazer é passar de cara quem são os caras que vão trabalhar aqui nesse ponto.

**[01:43]** Então, o que eu vou precisar aqui no final das contas é, eu vou passar o rider ID, né? Quem é o cara. Eu vou passar a location, né? Aonde ele está. Então, eu posso passar a location onde que está o rider. Legal? E eu vou passar a destination aonde esse cara vai tá, aqui pra mim, beleza? Então, isso aqui é um exemplo muito simples de design de API, qualquer pessoa que acaba olhando, acaba trabalhando aqui. Uma outra coisa que você pode fazer, dependendo da situação, você pode, às vezes, até esconder o Rider ID, porque pode estar implícito aqui que você tem algum token que identifica o Rider.

**[02:38]** A ideia que eu estou querendo trazer aqui para você, dependendo da situação, é que você vai passar isso aqui da forma mais simples possível, apenas pra que quem bate o olho entenda o que que esse endpoint, ele acaba fazendo, tá? Esse é a grande questão. Você não precisa ficar colocando centeiro, você não precisa escrever isso em JSON, entendeu? Coloca aqui, tá claro, pra todo mundo que olha o que que tá acontecendo aí, tá? Então, esse aí é um ponto super importante aí nesse nosso caso aí pra gente, tá? Então, fica ligado com esse tipo de design de API. Agora, a dica que eu dou também é, na hora que você for fazer o design da API, você vai ver o requisito funcional, tá?

**[03:29]** E baseado nesse requisito, você cria os endpoints referentes a ele, né? Aqui nesse caso, o passageiro solicita uma nova corrida a partir de uma localização. Pum! Isso aqui, eu matei, né? Esse requisito funcional. Eu sei que eu já estou cumprindo o que ali está acontecendo. O ponto é que a gente vai ter diversos recursos, como se diz, diversos recursos aqui para a gente. E aí, nesse caso, a gente vai criando um endpoint para cada cara. Então, é importantíssimo aqui que você consiga trabalhar. Bacana? Então, fica ligado porque vale a pena a gente conseguir se ligar. Uma outra coisa que você pode fazer também é sempre entender por onde o design da sua API começa, né?

**[04:20]** E por qual a entidade. Por exemplo, aqui, ó. Eu posso colocar aqui um rider. Ele faz um request, uma ride, né? Ou eu posso colocar que eu tenho uma ride, que é uma corrida, e eu tenho uma nova request de uma nova corrida, tá? Então, eu tenho uma ride, uma corrida aqui, né? E aqui, eu tenho uma request, uma nova corrida, onde eu tenho a localização, né? Start. corrida, onde eu tenho a localização, né? A start, a start e a destination, né? Onde que ele tá, onde ele tá, o location atual, né? E se eu quiser eu posso deixar isso mais expressivo, por exemplo, rider, location, qualquer coisa desse tipo que a pessoa bata o olho e consiga entender o que isso acaba fazendo.

**[05:08]** Fechou? Então, sempre quando você for fazer design de API, num requisito aqui de system design, você não vai passar disso aqui. Qualquer coisa além disso, você vai estar pirando, porque o system design, design de API, essas coisas são high level, galera. Não vai querer botar um design design de API, essas coisas são high level galera não vai querer botar um padrão open API e aí qualquer coisa desse tipo, normalmente inclusive se você tiver entrevista, são 40, 50 minutos de entrevista, o quanto menos você escrever e o mais você conseguir se expressar aí é melhor, fechou? então é dessa forma que a gente vai trabalhar com design de API

---

← [Entidades Core](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a03-entidades-core.md) · [System design](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a05-system-design.md) →
