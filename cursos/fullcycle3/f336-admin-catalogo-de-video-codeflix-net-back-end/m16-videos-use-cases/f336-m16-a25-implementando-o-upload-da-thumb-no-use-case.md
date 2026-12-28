---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 25
titulo: "Implementando o upload da thumb no use case CreateVideo"
duracao: "14:21"
status: transcrita
conteudo_id: 9899
video_id: "1f722de7-638e-4e2e-8bdd-d4e847764b0e"
temas: []
---

# Implementando o upload da thumb no use case CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Teste para criar video com a Thumb](../m16-videos-use-cases/f336-m16-a24-teste-para-criar-video-com-a-thumb.md) · [Implementando o upload da thumb no use case CreateVideo Parte II](../m16-videos-use-cases/f336-m16-a26-implementando-o-upload-da-thumb-no-use-case.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E, bom, vamos lá então implementar esse carinha aqui, não é? Bom, eu acho que vai ser melhor dividir em duas aulas. Uma aula a gente vai implementar as interfaces, o file input, etc. E na outra aula a gente vai, de fato, colocar ali no nosso use case, ok? Então, vamos lá. A gente tem alguns carinhas novos aqui, né? O iStorageService é um deles, vamos criar esse cara então. Inclusive, eu acabei não colocando ali no nosso using aqui. Mas tudo bem, tem esse cara que a gente tem que criar também. Mas vamos lá, vamos por partes. Aqui, esse cara, né, aí tem algumas discussões pedodópticas aí, que dá pra gente trazer e conversar. Que é, algumas pessoas acreditam que, sendo ali um gateway, esse cara deveria estar no domínio, né?

**[00:52]** E algumas pessoas também acreditam que, poxa, mas sendo um gateway puramente técnico ali, né, de questão bem de fazer upload de arquivo, né, não é algo do negócio, né? É um gateway bem técnico, assim como o nosso Unix Upwork. Então, ele estaria no application. Eu, né, se galhinha de colocar no application, porque eu entendo que é um gateway extremamente técnico, né? Então, ele não tem regras de negócio. Ele tem mais regras de aplicação, talvez, do que regras de negócio. Então, eu não colocaria no domínio. Eu realmente colocaria ele na nossa application, assim como a gente fez com o Unix Upwork. Mas, existem várias linhas aí, né, várias pessoas que usam tanto o Unix Upwork quanto os nossos gateways, né, ali no domínio.

**[01:38]** Então, tudo bem, né? São maneiras de fazer, ok? Então, vamos lá. Aqui na interface, a gente vai criar um carinha novo que vai ser o nosso carinha. Vamos lá. New class, que na verdade não vai ser class, vai ser interface. E startedService, vamos adicionar esse cara. E startedService, ok. Por enquanto, a gente vai ter somente um cara aqui, hein? Esse carinha não precisa ser internal, até porque, na verdade, ele pode ser internal, sim. Na verdade, depois a gente vai ter que usar ele lá no teste pra ele ser public mesmo. E startedService. E esse cara vai ter o upload apenas, né? Então, vamos pensar aqui. Esse cara, ele vai ter uma task. Opa! Uma task, né? Que vai retornar uma string que vai ser o caminho do arquivo lá na nossa storage.

**[02:26]** Ok? E aqui vai ser upload. Upload. E esse upload vai receber alguns carinhas, né? O primeiro vai ser o nome do arquivo, string filename. Ele vai subir. E, em segundo lugar aqui, a gente pode passar o string. String, que vai ser o file do string. A gente precisa receber de alguma maneira, que a gente vai receber por um string. E o cancellation token, porque vai ser assim então. Faz sentido a gente passar o cancellation token pra eu pagar aqui pra ele. Cancellation token. Beleza. É isso aí que a gente vai receber no upload, ok? Então, perfeito.

**[03:14]** É isso que esse cara vai ter. Vamos voltar lá no nosso teste, então. Create View Test. Agora a gente já tem o nosso... Opa! Por debaixo. A gente já tem o nosso file source, né? E agora o file input, que a gente não tinha ainda. A gente precisa desse cara. Então vamos lá. Lá no file input. Esse cara... Vamos... Na verdade a gente vai criar, né? Vai criar aqui no próprio vídeo, porém a gente vai criar a pastinha common agora. Common. Ok. É common mesmo que a gente deixou nas outras, né? Common, beleza. E aqui a gente cria esse cara. Esse cara pode ser um record mesmo, né? A gente já vem trabalhando com record aí, então a gente vai criar um record mesmo.

**[04:03]** Class, ok. Esse cara a gente vai chamar ele de file input. File input. A gente vai usar ele em vários outros use cases, então a gente deixa ele compartilhado aqui. Vai ser um public. Public. Record. File input. A gente pode tirar esse carinha daqui e aí a gente pode colocar aqui no record mesmo. Esse cara vai ser de dois caras, né? Um vai ser stream. Extension. E o outro vai ser stream. Que vai ser o nosso stream, né? File. Stream. E é isso que ele vai receber. File input, né?

**[04:49]** Que vai receber, perdão. Extension e file stream, ok? Vamos ver aqui no nosso teste se já deu certo. Apareceu. Belezinha até aqui. Ah, é aqui, né? Também aqui. Tá meio vacilo na frente porque a gente não tem o... É, na verdade aqui não preciso, né? Poderia colocar apenas thumb.jpg. Vamos deixar o thumb extension aqui. Que é o que ele vai retornar então, né? No fluxo do programa quando estiver rodando mesmo a gente vai ter o ID, mas aqui não precisa. A gente só retorna, ok? Ah, é. E bem pensado também, né? Pra gente salvar o ID. Ah, mas a gente pode passar no name, né?

**[05:35]** Passar esse ID ali no name. Então, ok. Vamos pensar aqui então. Memory stream eu criei. Passei aqui no nosso file input, né? Tanto o .jpg quanto o memory stream. Pra ficar melhor, talvez, var exampleStream. Só pra ficar um pouco mais claro aqui. Esse cara eu vou tirar ele daqui. Colocar aqui. E aqui eu vou colocar o exemploStream. Vai ficar mais fácil de ler esse código. Ok. E aqui agora ele está reclamando o createVideo, né? O createVideo não tem aquele carinha aqui embaixo. E o output também não tem o thumb. Então, vamos lá. Vamos resolver isso.

**[06:20]** Primeiramente, vamos no createVideo. Vamos lá, createVideo fixture. Opa, na verdade não é o createVideo fixture não. O createVideo fixture também não era pra ele estar falando esse problema aqui não. O que ele está falando? CreateVideo input does not contain constructor data. Ah, tá. Verdade. O input também, né? Vamos lá no input primeiro então. Esse cara aqui. Agora que a gente já tem o file input. A gente já vem aqui, file input. E chama de thumb esse cara. Thumb. Ok. O que ele está reclamando aqui? Optional.

**[07:05]** Ah, é. Tem que ser opcional. Belezinha. Ok. Agora estamos com o optional. O que ele está reclamando é o thumb. Beleza. Já deu certo. Vamos voltar aqui. Agora lá no nosso createVideo, né? E no nosso output também. Nós vamos primeiro no createVideo. Nosso createVideo não recebe ainda. Não recebia. Porque agora vai receber. E Service. Na verdade, StorageService. E StorageService. E a gente chama esse cara de StorageService. StorageService. E aqui a gente coloca ele. StorageService vai ser igual ao StorageService.

**[07:57]** Esse cara vai ser o meu StorageService. Ele está reclamando. Mas eu já usei aqui. É. Porque na verdade depois daqui eu não usei ainda, né? A gente também não vai usar por enquanto. Vamos voltar lá no nosso teste. Ver se está tudo certo. CreateTestVideo. Vamos lá. CreateTestVideo. Esse cara aqui então. Vamos lá um pouquinho para baixo. Tem aqui a Thumb também. É lá no output que a gente não tem. Então vamos só adicionar. A Thumb vai ser uma String mesmo.

**[08:48]** String Thumb. E aqui a gente precisa passar também, né? From Video. Ok. Video.thumb.test. Isso. Ele reclama aqui que pode ser nu. É. Pode ser nu. E ele pode receber nu também. Então vamos lá. Colocar aqui. Nullable. E aí eu acho que ele vai reclamar porque ele está falando que esse cara não pode ser nullable. Coloca aqui que pode sim ser nullable. Ok.

**[09:34]** É, porque, bom, se não tem Thumb, né? É melhor retornar nu do que retornar a String vazia. É, também são opções. Mas aqui a gente vai retornar nu. Certo. Aqui então está ok também. Porém, acho que agora se eu tentar rodar aqui, buildar, provavelmente tudo vai dar certo. Exceto os testes. Os testes acredito que vai dar bastante errinho. Vamos lá. É. Unity Test failed. Failed. É. Vocês passaram. O teste unitario falhou. Por quê? Justamente por causa desse teste, né? Ele está agora com bastante Create Video Test.

**[10:22]** Se a gente rolar para baixo, todos os Create Videos aqui, eles vão estar com problema, né? Porque a gente só tem um... A gente não colocou o parâmetro, né? O último parâmetro. Aí o que me leva a pensar que aqui a gente pode acabar criando, talvez, esses carinhas. Vamos ver como que a gente pode estar criando. Criando um Use Case por teste, né? Todos os testes vão usar o Use Case, então a gente pode estar criando um Use Case por teste. E para simplificar, para a gente não ter esse problema de sempre que muda, a gente ter que ir mudando todos aqui, a gente pode fazer o seguinte. Aqui além da fixture, a gente vai ter um segundo cara. Vai ser um private. E aí vai ser o Use Case mesmo. Use Case Create Video.

**[11:08]** Private. Video Only. Use Case Create Video. Use Case. E aí, para a gente ter esse cara, a gente vai acabar tendo que ter alguns outros carinhas também. Mas, vamos lá. A gente vai ter que ter o Mock. Do Video Repository. Só que aí a gente vai ter que dar o Setup. A gente vai ter que dar o Setup antes do...

**[11:57]** Vamos pensar aqui. Na verdade, acho que a gente vai ter que criar um método para criar o nosso Use Case. Um método privado. E aí a gente pode passar para a fixture até. É o que eu estava pensando. Porque colocar no construtor não vai dar muito certo. Mas, bom. A gente faz um Refactor na sequência. Eu vou só colocar aqui nos outros, esse carinha que a gente acabou de criar. Os que estão quebrando, tipo aqui. Ele está falando que não tem. Eu vou vir aqui e só dar um Mock Off. Mock. Mock Off. E fazer o nosso serviço aqui. E... Storage Service. Ok. Então ele vai parar de reclamar. E vou fazer isso para os demais. Vamos lá.

**[12:42]** Onde está reclamando? Aqui também. Mas depois a gente vai refatorar. Porque aqui você vê que a gente acabou tendo que criar esse Use Case todas as vezes. Isso vai acabar... Pelo menos esse Use Case aqui que vai ter muita dependência. E pode ser que essas dependências aumentem com o tempo. Esse cara é um cara que a gente precisa se respaldar. Para melhorar a mantenabilidade do sistema no futuro. Então vai ser um cara que a gente vai refatorar para criar de uma maneira mais legal essa criação aqui. Ok. Beleza. Vamos ver esse cara também. Boa.

**[13:33]** E aqui vamos só fazer um teste então. Vou vir no teste Explorer. Vamos rodar essa galera toda. Só para ver se os nossos testes continuam tudo... Tudo belezinha. Nada quebrando. Quer dizer... Esse teste em específico vai quebrar. Pelo menos dá para ele quebrar. É porque a gente está testando ali o Output. O Thumb no Output. E nem existe Thumb lá. Passou todo. Esse era o nosso Create with Thumb. Que é o que a gente esperava mesmo. Ok. Bom. Belezinha então. Na sequência. Na próxima aula. A gente parte ali do uso que a gente faz. Para implantar esse cara aí. E fazer ele salvar a imagem. E aí a gente vai fazer uma regra. Se veio, se não veio. Mas na próxima aula a gente parte ali. Beleza. Obrigado por estar comigo nessa aula. Até a próxima.

**[14:18]** Valeu.

---

← [Teste para criar video com a Thumb](../m16-videos-use-cases/f336-m16-a24-teste-para-criar-video-com-a-thumb.md) · [Implementando o upload da thumb no use case CreateVideo Parte II](../m16-videos-use-cases/f336-m16-a26-implementando-o-upload-da-thumb-no-use-case.md) →
