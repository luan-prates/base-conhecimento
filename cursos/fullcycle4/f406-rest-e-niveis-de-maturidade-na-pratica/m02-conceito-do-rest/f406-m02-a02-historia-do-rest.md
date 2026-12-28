---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Conceito do REST"
aula: 2
titulo: "Historia do REST"
duracao: "07:37"
status: transcrita
conteudo_id: 14735
video_id: "8da50cc3-8c08-4d89-a494-83ef46e25609"
temas: []
---

# Historia do REST

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Conceito do REST](f406-m02-conceito-do-rest.md)

← [Introdução](../m02-conceito-do-rest/f406-m02-a01-introducao.md) · [O que é REST e quais são seus princípios](../m02-conceito-do-rest/f406-m02-a03-o-que-e-rest-e-quais-sao-seus-principios.md) →

## Transcrição

**[00:00]** Salve, 10, beleza? A web foi criada em 1989 por Tim Bersley, o pai da web, com o objetivo de compartilhar informações entre cientistas e pesquisadores de todo o mundo. No início, a web era apenas um conjunto de documentos estáticos sem interatividade, sem dinamismo, sem multimídia, sem nada. Neste início, basicamente universidades e laboratórios governamentais se conectavam na internet. Com a popularização da web em 1993, os problemas de desempenho e escalabilidade começaram a surgir, especialmente com o aumento do uso de imagens e outros tipos de mídia, como vídeos.

**[00:45]** Isso demandou uma arquitetura mais robusta, com suporte a cache compartilhado e extensibilidade, o que incentivou a formação de grupos de trabalho para revisar e aprimorar os padrões principais da web, como a URI, o protocolo HTTP e o HTML. Nessa época, estávamos protocolo HTTP e o HTML. Nessa época, estávamos na versão HTTP 1.0. Inclusive, em cima do conceito de URI, se pensava que uma vez que a gente tem um endereço apontando para um documento, por exemplo, um documento de texto, toda vez que esse documento de texto mudasse, a URI deveria mudar, deveria ter ali um endereço totalmente diferente. Isso era um problema, porque se você tivesse um link para um documento e esse documento mudasse, então esse link não funcionaria mais, estaria quebrado.

**[01:34]** Isso era um problema para a web, porque a web nada mais é do que uma rede de documentos interligados e se algo quebrar, vai sair quebrando uma série de outras coisas também. E também se pensava na web apenas como documentos estáticos, mas a web também pode ter serviços. Ao acessar um endereço, esse pode não necessariamente estar representando um documento, mas um serviço. Ou às vezes você está acessando um endereço que vai te direcionar para outro endereço que pode fornecer um serviço ou até um documento. Para que a web evoluísse, era necessário focar nos seguintes requisitos. Para garantir uma ampla adoção da web, era necessário que tivesse uma baixa barreira de entrada para todos os tipos de usuários, desde leitores a desenvolvedores de aplicações.

**[02:28]** A interface de Hypermedia usada pela web foi escolhida por sua simplicidade e generalidade, além de suportar consultas e links para relacionar informações de forma estruturada e acessível. Embora a simplicidade tornasse a implementação possível, era necessário que a web e o HTTP fossem extensíveis para permitir a evolução contínua da web, pois, com o tempo, os requisitos de usuários mudariam assim como a sociedade mudaria ao longo do tempo. Um sistema que pretende ser tão longínquo quanto a web deve estar preparado para mudança. E dada a natureza descentralizada da web era crucial que a arquitetura suportasse escalabilidade sem controle central, permitindo novos elementos que se integrassem sem impactar os sistemas já existentes.

**[03:31]** Isso possibilitou que a web crescesse de forma anárquica, onde novas funcionalidades poderiam ser adicionadas por diferentes grupos, mantendo a interoperabilidade e a estabilidade do sistema. Também era importante que essa arquitetura suportasse Hypermedia distribuída, pois ela permitiria que informações e controles fossem integrados ao conteúdo, permitindo a interação do usuário. Um exemplo bem prático de Hypermedia distribuída é o YouTube. Quando você clica ao assistir um vídeo, o conteúdo do vídeo, a miniatura, o título, os botões de controle, como curtir e compartilhar, são enviados dos servidores do YouTube para o seu dispositivo.

**[04:20]** Tudo isso é transferido como um bloco de dados para permitir que você interaja com o conteúdo para assistir, comentar, curtir, em uma única interface, sem precisar baixar o vídeo completo ou os controles separadamente. Enfim, tínhamos várias questões a serem resolvidas e implementadas no HTTP versão 1.0 para web. E é aí que vai entrar o REST. O Roy Fielding é o grande responsável por definir o REST através de sua tese de doutorado nos anos 2000. O REST, na verdade, já estava sendo concebido em 1994. O Roy Fielding trabalhou na criação do protocolo HTTP versão 1.0 e 1.1.

**[05:13]** A versão 1.1 já está ativa há décadas e continua sendo utilizada por boa parte da web hoje em dia. Inclusive, o seu browser está utilizando ela, provavelmente, para assistir essa aula. Ele também era membro ali das entidades W3C e ETF, além de na época participar do projeto de criação do HTTP server da Apache. Portanto, ele participou dos pilares da web como conhecemos hoje. Já na criação do protocolo HTTP versão 1.1, ele percebeu que para a web evoluir era necessário uma arquitetura diferente, uma arquitetura que fosse melhor adaptada para sistemas distribuídos, porque a web nada mais é do que um grande sistema distribuído funcionando em cima da internet. E assim nasceu o REST, que acabou virando a tese dele no começo dos anos 2000.

**[06:10]** Então, o resumo dessa história toda é que, dado aqueles requisitos da web, e foi por conta desses requisitos que a web se tornou tão popular e acessível, o protocolo HTTP versão 1.0 e certas ideias que se tinham iam emperrar para que a web evoluísse. iam emperrar para que a web evoluísse. Então, na criação da versão 1.1, se pensou em adicionar e mudar algumas coisas para que aqueles requisitos da web fossem satisfeitos. E foi aí nesse ponto que o Roy Fielding percebeu o seguinte, a web vai crescer, nós vamos ter vários sistemas se comunicando, A web vai crescer, nós vamos ter vários sistemas se comunicando, então eu vou definir aqui uma filosofia, uma boa prática, isso foi sendo aplicado, a web como a gente conhece hoje tem DNA do REST, mas ele criou essa filosofia que depois ele acabou publicando lá na tese de doutorado dele e aí foi sendo usado por todos os sistemas e a gente tem o REST como um sucesso como é hoje, é isso que a gente precisa entender, lá atrás isso já estava sendo meio que vinculado ali com a própria web na década de 90 se estava atualizando o protocolo HTTP e outras coisas e o Ray Fielden já estava pensando no REST maravilha pessoal, então vamos seguindo a nossa saga, é isso aí e até a próxima

---

← [Introdução](../m02-conceito-do-rest/f406-m02-a01-introducao.md) · [O que é REST e quais são seus princípios](../m02-conceito-do-rest/f406-m02-a03-o-que-e-rest-e-quais-sao-seus-principios.md) →
