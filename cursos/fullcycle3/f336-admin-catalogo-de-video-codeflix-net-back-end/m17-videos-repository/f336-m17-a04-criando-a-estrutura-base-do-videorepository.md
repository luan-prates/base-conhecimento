---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 4
titulo: "Criando a estrutura base do VideoRepository"
duracao: "11:15"
status: transcrita
conteudo_id: 10289
video_id: "29454a27-c14b-4576-93ab-d0dd896e36a2"
temas: []
---

# Criando a estrutura base do VideoRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Criando o teste básico do Insert](../m17-videos-repository/f336-m17-a03-criando-o-teste-basico-do-insert.md) · [Configurando os Value Objects no Entity Framework](../m17-videos-repository/f336-m17-a05-configurando-os-value-objects-no-entity-framework.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na última aula, a gente fechou a questão dos testes, a questão na verdade do nosso primeiro teste do Repositório. Vamos até pegar ele aqui. Aqui nos testes, a gente está fazendo o teste de integração. E o vídeo Repositório de Teste Fixed e o vídeo Repositório de Teste. E é só um Create mesmo. A gente criou aqui o vídeo Repositório, a gente foi ali e deu o Insert nele e logo na sequência a gente deu o Save Change e depois a gente buscou e viu se o vídeo estava salvo ali no nosso banco de dados. Então, bora lá já implementar esse carinha aqui. Então, esse cara não está rodando, a gente consegue já... deixa eu pegar o teste aqui.

**[00:47]** Teste de Integration. A gente tem aqui Use Case, Use Case, Use Case, Repositório, Vídeo Repositório. Esse cara, se eu tentar rodar aqui, ele já vai... não vai nem buildar, porque faltam aquelas questões ali, os recursos que a gente criou que a gente tem que criar também com o Repositório e também aqui no nosso Repositório e também lá no nosso Context, o Vídeos. Então, vamos lá. Primeira coisa, vamos lá no nosso Context. Esse Framework, aqui no nosso Context e bora já criar o Vídeos aqui. Vamos criar um carinha novo. Vamos seguir aqui a ordem alfabética, a gente já deu uma invertida.

**[01:34]** Então, vamos deixar o Vídeo por último. Vídeo. E aqui a gente põe Vídeos. Ok. Belezinha, então a gente tem aqui o Category, Cache Member, Cache Member na verdade, Gênero e Vídeo. E aí é o Vídeo aqui. Então, ok, agora vamos implementar o nosso Repositório. A gente tem o Repositório aqui, a gente vai criar o nosso Vídeo Repositório. Vai ser Vídeo Repositório.

**[02:21]** Vídeo Repositório, ok. Beleza, Vídeo Repositório, vou salvar isso aqui. Ok. Esse cara pode ser public, né, porque eu vou precisar de outras camadas dele. Esse carinha vai implementar o que? Vídeo Repositório. Beleza, aqui ele vai falar, né, que para implementar esse cara eu acabo precisando, então, implementar a interface. Mas eu posso também herdar aqui o nosso I Generic Repository. E trazer aqui o Generic Repository com o Vídeo. Vídeo. Ok, será que eu tenho mais? É só agregate, eu agreguei esse Vídeo, né.

**[03:06]** Tudo o que eu preciso aqui, use. Beleza. E implementar a interface. Só entender por que ele já não... Ah, tá, é que eu acho que eu poderia ter usado o Generic Repository já direto, mas deixa eu só ver se eu tenho o Generic aqui. Não. Ah, verdade, verdade, eu acabei não... Na verdade, não tem esse Generic aqui, né, porque a gente acabou não utilizando ele. A gente não criou um cara Generic, a gente criou caras específicos, né. Então, só confirmando aqui. Então, realmente, é só o específico. Então, o Vídeo, né, eu acabei criando o Generic aqui de um outro projeto que eu estou trabalhando, que eu acabei criando o Generic. Mas, boa. Então, aqui a gente tem os métodos que a gente vai precisar, né.

**[03:51]** Por enquanto tá tudo como show. A gente vai lá no Insert, que é o carinha que a gente vai testar agora. Pega esse cara aqui, trago pra cá. E aí, eu já posso, né, não preciso mais fazer esse trovo aqui. O Insert, por hora, vai ser bem tranquilinho. Na verdade, aqui também, vamos ver se o nosso Compiler já vai ser Insert insuficiente aqui. Ah, na verdade, não, né. Deixa eu só pegar aqui uma base no nosso Category. E a gente vai precisar aqui do DBContext, né. E aí, vai ser exatamente isso aqui. Vamos voltar lá. Só que aqui, em vez de ser o nosso Category aqui, a gente vai fazer o seguinte.

**[04:37]** Codefix DBContext, ok. Private DBSet Videos. Vídeo, na verdade, né. Vídeo. E aí, a gente põe aqui Vídeos. Vídeos. Ok, que vai ser o SetVideos. E aí, a gente pode criar aqui um Constructor. O Depository que vai receber, né, o nosso Context e vai colocar ele aqui no Context. E aí, tudo certo. Então, agora, aqui nesse Insert, o que a gente precisa? A gente precisa só do Vídeos. E aí, a gente pode dar um Add. Um Add, sim, até. E passar aqui o nosso Aggregate. Aggregate. E o nosso Consolation Token.

**[05:23]** Consolation Token. E aqui, a gente pode dar um Await nesse cara. Await. E aqui, Await, sim. Perfeito. Então, ele vai salvar, né, e vai seguir ali a vida dele. Vamos ver se vai dar certo nesse cara. Vou pegar o teste aqui novamente. Agora, em tese, é pra estar ok, né. Não é pra quebrar. A não ser que tenha faltado algum using. Aí, a gente volta ali e coloca. Tranquilo. Vamos ver. E quebrou. Ele quebrou, né. Invalid Operations. Vamos lá. Most Suitable Constructor Was Found For Entity Type Image That Follows Constructor's Head Parameters That Could Not Be Bound To Properties Of Entity Type.

**[06:10]** Cannot Bind Path In Image Depending Path. Ah, é. Isso aqui que ele trouxe, né, é a questão dos nossos... dos nossos... dos Value Objects. Realmente, a gente vai precisar tratar esses caras um pouquinho diferente, né, os Value Objects. A gente vai ter que mapear eles ali de uma maneira um pouquinho diferente pra que a gente consiga estar usando eles, né. Mas, por hora, o que a gente pode fazer? Mas, apesar de que eu acho que a gente vai ter que acabar entrando nos Value Objects, já não vai ter muito fazer aqui. Mas, bom, a gente então já tem aqui o nosso Video Repository, né. A gente criou ele aqui. E agora a gente vai partir só pra fazer aí esse ajuste nos Value Objects pra que a gente consiga trabalhar com eles tranquilo ali com o vídeo também.

**[06:58]** Apesar de que eles estão como nu, mas a gente vai precisar deles, né. Porque aqui na hora que a gente executa, o Entity, ele acaba não encontrando. Ele fala, poxa, tem um objeto aqui, mas eu não sei como tratar esse objeto e tal, e foi lá e quebrou. Então, a gente vai agora... tá atuando aí só pra... Na verdade, na próxima aula, né, pra essa aula também não ficar muito extensa, a gente já está se aproximando de 10 minutos. Na próxima aula, a gente vai focar só na questão dos Value Objects e ajustar eles ali através do Mapping. Beleza? Na verdade aqui, né, a gente já até... até pra já andar um pouquinho, a gente acabou não colocando o Configuration, né. Bora colocar o Configuration também, que aí a questão dos Mappings vai ser até parte do Configuration. Vamos pegar aqui esse cara. Pegar esse cara aqui de exemplo.

**[07:43]** Pegar todo esse cara aqui de exemplo. Vamos lá. Nova Class, né. Que vai ser o nosso Video Configuration. Video... Configuration. Ok. Vamos colocar todos esses carinhas aqui de cima. Aqui a gente quebra. E aqui a gente coloca. Opa, na verdade aqui eu não precisava ter colocado tantos. Deixa eu baixar esse cara. Esse cara aqui a gente realmente vai continuar herdando. Só que vai ser vídeo. Aí essa galera aqui de baixo a gente pode tirar. Tirar aqui também. E esse cara aqui vai ser o...

**[08:30]** Vai ser o nosso cara. Vou só passar esse aqui pra cá. Não, melhor aqui pra baixo mesmo, né. Ok, aí a gente vai ter o Configure, que vai receber aqui um Video Viewer. Vídeo Viewer. E aí a gente vai... Vídeo. Vou pegar aqui o vídeo. Aqui também. Aí é questão de máximos ali, né. Aí a gente pode pôr aqui o vídeo.title. Na verdade... É vídeo.title. Só confirmar lá quanto a gente tinha mesmo o tamanho máximo. Vou lá no meu domínio. Nos nossos validators. Vídeo Validator.

**[09:16]** Title, o máximo dele é 255. E Description 4.000. Então Title has maximum 255. E aqui a mesma coisa. Vídeo. Vídeo Description. Vamos pegar o Vídeo Description mesmo. 4.000. 4.000. Ok. Vamos voltar ali no nosso teste, só pra ver. Ele vai seguir com o mesmo erro, né. Na verdade ele primeiro. Vamos voltar aqui no nosso DBContext e adicionar aqui o Configuration também, né. Vou vir aqui. Category, Genre e agora o Vídeo. Configuration.

**[10:04]** Acho até que está faltando o Cache Member aqui, né. Porque a gente passou por ele e provavelmente não foi. Cache. Cache Member Configuration. A gente não tem um Cache Member Configuration. Acho que não foi necessário, né. Vamos vir aqui no Cache Member. As nossas configurações. Genre, Category, Genre, Genre, Category e Vídeo. Na verdade o Cache Member não foi necessário. Mas bom, aqui o nosso vídeo vai acabar sendo necessário. Vamos executar ele aqui e ver, né. Vamos ver se agora a gente consegue. Mas ainda assim ele vai dar esse erro aqui. Acho que ele não está sabendo como lidar com o Image. Não pode fazer o Bind do Path, né. E continua com esse erro, né.

**[10:53]** Esse erro aqui é o que não dá pra fazer o, né. O Bind ali do Path, porque é um Value Object que a gente precisa mostrar pro Entity como trabalhar com os Value Objects. Ok? Então, na próxima aula a gente parte aí pra gente trabalhar de fato com os nossos Value Objects. Beleza? E aí a gente configura os Value Objects ali no nosso Configure. Belezinho? Obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Criando o teste básico do Insert](../m17-videos-repository/f336-m17-a03-criando-o-teste-basico-do-insert.md) · [Configurando os Value Objects no Entity Framework](../m17-videos-repository/f336-m17-a05-configurando-os-value-objects-no-entity-framework.md) →
