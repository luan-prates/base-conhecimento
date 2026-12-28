---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 39
titulo: "Implementando a limpeza do storage em caso de erro"
duracao: "21:46"
status: transcrita
conteudo_id: 9976
video_id: "c6117ec6-d3b0-49e9-ad57-c84bea98dbcf"
temas: []
---

# Implementando a limpeza do storage em caso de erro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Verificando casos de not found fo Video no UploadMedias](../m16-videos-use-cases/f336-m16-a38-verificando-casos-de-not-found-fo-video-no.md) · [Teste para garantir que no caso de rollback apague apenas arquivos enviados no momento](../m16-videos-use-cases/f336-m16-a40-teste-para-garantir-que-no-caso-de-rollback.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula que a gente vai dar para o segmento, então, né? Na última aula ali, a gente fechou, né? A questão do erro. Porém, vamos voltar lá no nosso e dizer que eles dão uma estudada nele. Esse carinha aqui, né? Na verdade, esse é o Create Video. Vamos lá no nosso Upload Medias. Upload Medias. Perfeito. Só fechar esses outros caras aqui. Na verdade, vamos fechar tudo, exceto o erro. Cruzar o batiz. Ok. Bom, a gente faz o que, aqui, né? A gente pega o vídeo, ok? O vídeo que veio no input. A gente sobe, faz o upload da mídia ali do vídeo. Faz o upload da mídia do trailer. Depois, a gente faz um update e um commit, né? E aí, tem esses dois caras. E se, caso, acontecer algum erro aqui, né? Na verdade, se, caso, acontecer algum erro nesse cara no Upload Trailer, né?

**[00:45]** Bem, tipo, depois que eu já subi o vídeo, eu preciso ter uma taxa de compensação igual a gente fez no Create Video. Então, é isso que a gente vai trabalhar nessa aula aqui, ok? Ok. Vamos voltar lá no nosso teste. Esse cara aqui tá ok. Application, Vídeo, Upload Mídia Teste. Ok. Então, vamos nesse cara aqui. A gente vai voltar exatamente como a gente fez aqui. Tchã, tchã, tchã. Pegar um cara novo aqui. Perfeito. E agora, a gente precisava de um cara que ele tivesse o primeiro item, né? Que é o vídeo, né? A mídia do vídeo. Mas não tivesse o trailer. Na verdade, ele pode até ter os dois, né?

**[01:30]** Minho. Eu quero que ele tenha os dois, mas que ele dê erro no segundo. Então... Vou colocar aqui. Vai ser o carinha aqui, né? Clear. Storage. In. Error. Na verdade, Upload Error Case. In. Upload Error Case. Case. Ok? Vai limpar o storage, né? Em caso de upload. Então, ok? Vou criar um vídeo. Vou criar um vídeo input, né? Com a ideia daquele vídeo. Ver com as duas imagens. Ok? Vou criar aqui os files dentro. É o que eu espero. Bom, vou precisar disso. Não vou, né? Não preciso desses caras. É, na verdade, eu vou precisar sim, né? Na hora que for salvar ali.

**[02:15]** Então, vou precisar desses caras. Primeiro é o vídeo e depois o trailer. É a mesma ordem, né? Primeiro o vídeo e depois o trailer. Ok. Então, beleza? Na verdade, eu vou mudar aqui. Fazer o seguinte. Esse aqui vai ser o vídeo. File name. Ok. E esse segundo aqui vai ser o Var Trailer File name. Ok. Vídeo file name e trailer file name. Perfeito. Repository mock setup. Ok.

**[03:00]** Então, aqui, nosso repository, realmente, eu quero que ele retorne o vídeo, né? Quando bater ali. Eu acho que aqui cabe até na mesma linha. Não vai caber não. Então, ok. Quero que ele retorne o vídeo quando quando bater aqui com mais de o vídeo que eu criei. E aí, esse Storage Mock Service, eu quero que o setup, o upload, ele realmente retorne aqui nos casos it is in string, ele retorna esse cara na maior parte dos casos. Mas, no caso específico, né, do segundo que é o trailer, eu quero que ele dê erro. Então, eu viro aqui. Então, aqui. Isso. Quando esse cara for o nosso trailer file name, aí eu quero que ele jogue um erro, né?

**[03:52]** Chose async. Jogue esse cara. New. Exception. Something went wrong with this upload. Something went wrong with the upload. Ok, vamos fazer a conclusion. Então, a gente executa. E ao final aqui, a gente vai esperar. Ah, aqui é o... O que é que era esse cara aqui? Ok, eu vou precisar desse teste, ver se ele chamou duas vezes. File names. Regular file names. Igual.

**[04:37]** New. List. List string. E aí, aqui, eu passo esses dois caras. Que vai ser o video file name. Ok. E depois, só verifico aqui, né? Se ele chamou duas vezes, porque ele vai chamar duas vezes. A segunda vai chamar um exception. O repositor mock. Ok, posso verificar todos sim. E esse cara aqui eu posso tirar. Na verdade, é. Isso é melhor a gente fazer o teste sim, né? Eu ia falar que a gente não precisava desses testes aqui, mas é legal sim, a gente fez o teste. Agora a gente vai ter uma action aqui.

**[05:24]** Que vai ser esse cara aqui, né? E aqui, esse cara, eu quero que vai ser assim, a widget. Action.choose choseAsync, que vai ser um exception. WithMessage. E aí, a mesma mensagem, né? WithMessage. E aí, a gente pega essa mensagem aqui. Ok. Com essa mensagem. Perfeito. Aí, ele dá nessa exception com essa mensagem. A gente vê que esse repositório foi chamado. Ok. Vai ter sido chamado.

**[06:09]** A gente também verifica, né? Se o nosso storage foi chamado duas vezes. E verifica o exception. Então, acho que é isso aqui mesmo. Vamos rodar esse cara pra ver se ele vai dar certo. Aqui. Acabou que ficou dois aqui sem rodar. Mas o outro, na verdade, a gente rodou. Mas vamos lá. Opa, e todos passaram. Inclusive, o chose, o NVidiaNotFound, o ClearStorage passou, mas porque a gente ainda não terminou o teste. Vamos aqui. Por quê? Realmente, ele deu aqui o exception e chamou esses caras que é o que a gente precisava realmente que acontecesse até então. Porém, a gente precisava também que ele limpasse, né?

**[06:57]** Então, a gente pode colocar aqui o que a gente esperava também com o StorageService. StorageServiceMod Verify. E aí a gente verifica se ele chamou o Clear também. E o Clear vai passar o quê? Somente o nome do arquivo e o ConciliationToken, né? Então, vamos lá. X. Delete. Ele espera que o Delete, né? X. O primeiro é a String. E como o primeiro foi o próprio vídeo, né? Então a gente espera que porque a gente já não pode usar X, né?

**[07:45]** Vamos colocar FileName. Primeiro a gente espera que seja o FileName igual ao nosso vídeo FileName. Vamos só quebrar isso aqui melhor. Espero que ele chame o Delete. Com o FileName sendo o vídeo FileName. O outro parâmetro. It. Qualquer ConciliationToken. ConciliationToken. Qualquer ConciliationToken. Perfeito, o Delete é isso. E que ele tenha chamado esse cara duas vezes, né? Então, times.

**[08:33]** Exactly. Minto, na verdade, uma vez, né? Por quê? Porque ele vai chamar somente pro vídeo o FileName. Inclusive depois eu... é, na verdade aqui eu acho que eu nem preciso fazer esse cara. Quero que ele chame uma vez esse cara. E eu quero, na verdade, garantir também que ele tenha sido chamado com qualquer item apenas uma vez. Que ele não tenha sido chamado de novo. É, porque na verdade a gente não precisamos, né? Não precisa fazer essa verificação, não. Porque no segundo aqui ele já vai dar o erro, né? Então Ok, com o vídeo FileName uma vez. E vamos ver, então, se vai dar certinho.

**[09:21]** Vamos rodar esse cara agora de novo. E boa, quebrando, né? Já era esperado. Por que quebrou? Porque, poxa, não chamou nenhuma vez o nosso invocation onDemocracyExactOneTime, né? O Delete. Não chamou nenhuma vez o Delete, né? E aí a gente precisa verificar o que houve, então. Então vamos voltar aqui. E vamos colocar aqui o nosso try. Na verdade vamos usar o snippet, né? Ok, atrás de tudo. E esses carinhas aqui todos vão dentro do nosso try aqui.

**[10:09]** Perfeito, né? Dando tudo certo aqui, ele vai fazer o update, aí vai chamar o commit e tudo certinho. E caso ele caia aqui, a gente vai acabar chamando o Delete. Então, se ele chegar aqui, a gente vai fazer aquele mesmo caso que a gente fez lá no nosso createVideo, que vai ser if video.media is not new. Aí a gente vai somente pensar, né? Na verdade se esse cara for um update, isso aqui vai meio que não vai dar certo, né? Se esse cara for um update. Porque... É, a gente verifica o input, na verdade, né?

**[10:55]** if input . video.file is not new. video.media is not new, né? Bom, se veio ali o input, né? E se esse cara ele não é nulo, então a gente exclui ele. Por que eu estou verificando se veio o input? Porque talvez eu, por exemplo, eu já tinha o trailer, né? E eu não mandei o trailer. Só que eu já tinha saldo no banco, então quando ele buscou aqui, ele vai buscar o trailer. E aí se eu verificar somente a mídia, ela vai ter trailer, só que não foi o que eu mandei agora. Então deu erro, mas eu não vou estar apagando o que eu mandei agora, eu vou estar apagando o que eu já tinha mandado antes.

**[11:41]** Por isso que é melhor a gente verificar também o input, né? Pra ver se eu mandei agora e se ele fez o trailer agora, né? E aí se aconteceu, aí eu apago. Então, input video.file is not new e video.media is not new. Então, significa que ele mandou, né? Eu venho aqui e apago esses caras, então. Então eu vou fechar o nosso storage.service . .delete, né? Na verdade. E aí o delete vai ser o nosso video. .media .path .filepath e o nosso conception token. Conception token, aqui, ok. Aqui, bom, se aqui a gente já viu o que vai ter, então, é porque aqui a gente tem certeza.

**[12:29]** O que está dando erro? Deixa eu ver de novo. Ah tá, na verdade é por causa do await. Await, ok? E a mesma coisa para o nosso trailer. .trailer.file is not new .video.trailer is not new Então, a gente apaga. Delete .video.trailer e conception token. Ok, então eu vou verificar esses dois e fazer o rollback. Eu posso vir aqui e criar novamente o nosso método, né? .clear .storage Boa! Perfeito, ele vai acabar apagando os dois. Eu volto aqui nesse cara e vamos ver se ele agora vai passar. Vamos ver se ele chamou de fato.

**[13:15]** Opa, deu um erro. Vamos ver aqui. Nosso handle que ele reclamou. Está falando aqui, opa. The program does not outcode path returns. Ah, verdade, né? Aqui a gente acaba que é, a gente pode dar esse return aqui ali fora. Ah, na verdade nem precisa, né? Acabei que eu arranquei o throw daqui. Só a gente põe o throw para ele lançar a exception de volta para fora. Então vamos rodar novamente. Rodar todo só para garantir. Deu um erro.

**[14:07]** A gente esperava que ele chamasse uma vez o delete, mas né? Não chamou, pelo jeito. Então vamos só ver o que que houve aqui. Ah, e aqui no createStorage também. Boa. Vamos lá então. Vamos executar em modo debug só para a gente ver o que que rolou. Ok. Ah, aprior de vídeo. Aprior de trailer.

**[14:53]** Vamos só ver aqui se o nosso vídeo aqui pegou, né? Se ele fez aprior de vídeo então aqui o mídia vai ter algo. E tem, de fato. EncodePath ainda não tem, mas tem. Ela está pendente. Já criou esse cara aqui. Não, mas ele criou um file path. Ah, tá. É que a gente está retornando qualquer coisa ali no nosso no nosso storage, certo? Mas vamos ver. Vamos ver o próximo também. Aprior de trailer. Também fez aprior de trailer. Caiu no exception, nesse segundo. Ele vai chamar o createStorage e aí o que ele vai chamar aqui vai ser esse cara, né? Que não é bem o que a gente estava esperando.

**[15:43]** Vamos voltar lá no nosso teste. O que a gente estava esperando era o filename. Vamos ver aqui. O que a gente estava esperando na verdade deixa eu parar o debug aqui. O que a gente estava esperando na verdade era que ele desse um vídeo filename. O vídeo filename veio aqui do StorageNameCreated, né? Só que é porque eu precisava retornar esses caras do nosso StorageMock ReturnAsync. Acabei vacilando aqui, né? Porque na verdade eu não vou retornar esse cara. Eu vou vir aqui quando for 1, quando for por exemplo o vídeo filename na verdade quando for o vídeo aqui, né?

**[16:29]** Quando esse cara receber a string com o nosso nosso filename vídeo filename É, apesar de ter não necessariamente vai ser o retorno, né? Então eu vou criar aqui na verdade somente o um carinha que vai ser só um teste mesmo. Vai ser o vídeo StoragePath e o vídeo trailerStoragePath E aí aqui eu coloco aquele mesmo carinha que a gente já tem lá em cima, né?

**[17:21]** Storage barra e aí aqui vai ser o vídeo filename e a mesma coisa no carinha de baixo. Só vir aqui substituir e aí vai ser o Storage barra trailer trailer filename, ok? Perfeito. E aqui no return desse cara eu consigo receber também um delegate será? Vamos ver. Só ver se ele vai aceitar isso aqui. Se ele aceitar isso aqui eu acho que fica legal, mas Cannot convert the expression type string because it's not delegate type. Ah, é.

**[18:13]** Não vou conseguir retornar um delegate. Mas então, aqui vamos fazer dois então. Quando for quando a gente passar aqui o nosso trailer filename que é o nome do arquivo que eu quero subir. Então eu vou vir aqui, né? equals equals to trailer filename Quando for igual eu retorno esse aqui, né? Storage trailer na verdade, trailer storage path E aqui, vamos lá Quando for o na verdade aqui eu peguei o trailer, né?

**[19:01]** Então, video filename no de baixo. Na verdade eu colo assim. Quando for o video filename eu retorno o video storage path retorno o video storage path Porque bom, aí ele vai colocar cada um com um nome ali ao final Esse cara aqui Ah, é verdade, né? Quando for o trailer ele vai até jogar x7. Eu não precisava do trailer, né? Somente do video Ok. Então, video filename, beleza retornar o video storage path E aí, quando for o trailer filename, ele vai até jogar o x7 Ok. Então, ao final aqui eu preciso verificar se ele chamou o storage service mock com, na verdade não o video filename, mas o storage video path video storage path Bom, agora vamos rodar esse teste, ver se está passando Que boa!

**[20:01]** Era isso mesmo, né? Então agora ele rodou com o nome do nosso video storage path E realmente, né? Deu exception, foi lá e executou então o nosso delete desse cara. E aí eu posso, né? Eu realmente posso aqui. Na verdade eu vou fazer verificar se ele chamou apenas uma vez, né? Vou colocar it is n deixa eu ver se cai menos aqui e ver se ele chamou apenas uma vez mesmo Acho que eu preciso, né? Passar algo aqui É, preciso Então de qualquer forma eu vou acabar colocando esses caras aqui. Eu vou pesquisar, né? Informar algum payload que ele tem que receber Mas, aí eu verifico, né? Se ele chamou o delete apenas uma vez, que é o que eu espero, né? Que ele chame apenas uma vez mesmo Vamos fazer o último teste pra ver se continua tudo ok ...

**[20:55]** Belezinha, tudo passando certinho. Então a gente já fez aqui, né? A operação de volta Ele já está removendo o que ele subiu ali Está certinho. Na próxima aula a gente vai apenas fazer uma outra variação que era Também pode acontecer de na hora do update dar um erro ou na hora do commit dar um erro E aí o que a gente faz? Se der um erro no commit Bom, não vai ter saldo no banco Se der um erro no update também não vai ter saldo, então a única coisa que a gente precisa tomar uma ação de compensação é nos dois uploads A única coisa que eu vou fazer vai ser verificar. Poxa, quando der o erro aqui, eu preciso que ele chame duas vezes agora, não apenas uma Eu preciso que ele execute as duas vezes e corrija, né? E corrija na verdade limpando o meu storage, né? Pra não ter lixo Beleza? Na próxima aula então a gente faz essa validação e aí a gente fechou Fechou esse mais um use case, beleza?

**[21:43]** Obrigado pela presença e até a próxima aula Valeu!

---

← [Verificando casos de not found fo Video no UploadMedias](../m16-videos-use-cases/f336-m16-a38-verificando-casos-de-not-found-fo-video-no.md) · [Teste para garantir que no caso de rollback apague apenas arquivos enviados no momento](../m16-videos-use-cases/f336-m16-a40-teste-para-garantir-que-no-caso-de-rollback.md) →
