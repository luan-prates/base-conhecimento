---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - API"
aula: 9
titulo: "Criando endpoint para o upload dos arquivos parte 1"
duracao: "14:00"
status: transcrita
conteudo_id: 12167
video_id: "8343e028-bef1-46dd-a889-4f96cf480fd2"
temas: []
---

# Criando endpoint para o upload dos arquivos parte 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - API](f344-m24-video-api.md)

← [Criando endpoint de atualização de um video](../m24-video-api/f344-m24-a08-criando-endpoint-de-atualizacao-de-um-video.md) · [Criando endpoint para o upload dos arquivos parte 2](../m24-video-api/f344-m24-a10-criando-endpoint-para-o-upload-dos-arquivos-parte.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos aqui no nosso Codeflex, nosso time do catálogo. Agora, vamos fazer o upload dos arquivos. A nossa ideia é usar aquele mesmo patch que está sendo utilizado para poder atualizar o vídeo, mas também que a gente possa enviar os arquivos. E lembrando a regra que a gente estipulou na última aula, nós podemos ou enviar os dados comuns ou upload, os dois ao mesmo tempo, a aplicação tem que negar. Então, bora aqui para o nosso projeto. Na verdade, o Nest já tem todo o suporte para poder lidar com esses uploads, inclusive, por trás, ele acaba utilizando o Express.

**[00:45]** Mas só falta um detalhezinho que a gente tem que fazer, fazer aqui a instalação de um tipo, que é o TypesMuter, ou Muter, que é apenas a tipagem que a gente está instalando aqui. Então, funciona assim, o Express tem esse Muter, aí vamos chamar esse cara assim, que vai ser, na verdade, um meter, que vai lidar, ele vai verificar quando o ContentType que está sendo enviado é um MultipartData, que é algo que o front-end vai acabar enviando lá. Se o front-end estiver utilizando o formulário convencional, ele vai colocar esse tipo de EncodeType na tag, ou se não, lá no JavaScript, ele teria que usar um FormData.

**[01:42]** Apenas para a gente poder entender essa questão. Aí, o que a gente vai fazer para trabalhar com esses arquivos? Em cima aqui do decorator do verbo, ou pode ser embaixo, tanto faz, a gente vai colocar um useInterceptors, interceptors é um outro conceito aí do Nest, que eles podem agir aqui, ele funciona como se fosse um meter, só que mais poderoso. Ele captura a requisição, pode fazer modificações nela, ele captura também a resposta que está sendo feita, pode ter vários interceptors, um passando as chamadas para os outros, no final das contas, vai ter a ação do controller no meio.

**[02:28]** Então, aqui nós vamos passar para ele um FileFieldsInterceptors, melhor, interceptor no singular, e aqui nós passamos quais são os arquivos que serão recebidos. Eu tenho outras maneiras de declarar isso aqui também, se eu tiver apenas um arquivo, mas como a gente quer receber vários aqui, então nós vamos passar assim, eu posso receber um arquivo que é o banner, e o máximo de banners que eu vou receber é um, porque eu posso receber múltiplos arquivos com o mesmo name. Então, como nós temos múltiplos arquivos, nós vamos passando aqui esses caras, então, eu vou ter aqui um ThumbNail, depois um ThumbNailRef, aí, por último, o Trailer e o Vídeo.

**[03:36]** E aqui o Vídeo. Então, ele vai colocar esse mutter por trás aqui, ele vai ver se é o MultipartData, e aí ele joga para uma variável que nós vamos colocar aqui, que vai ser o Files, pode ser qualquer nome de variável, mas aí a gente vai colocar em cima o PilotedFiles, para ele jogar exatamente para cá. Então, esse intercepto é da parte lá, inclusive do Express, e o PilotedFiles, o Decorator, que faz parte do próprio Nest, porque às vezes a gente pode trocar o Express pelo Fastify, por exemplo, aí o cenário muda um pouquinho. Então, aqui nós vamos receber assim, esse Files vai ser um objeto, em que nós podemos ter o Banner ali de cima, ele não é obrigatório, porque a pessoa pode não passar o arquivo.

**[04:33]** Então, aqui eu tenho o Express.mutter.file, e é no máximo 1 que eu vou receber aqui, então, eu vou colocar esse Array, mas a gente sabe que pode ter a posição 0. Então, eu vou fazendo isso para os outros. Então, aqui eu tenho o Thumbnail, ThumbnailRef, Trailer, e o vídeo. Foi de bola. O que ele está cheando aqui comigo? Aqui eu nunca usei aqui, e o Express.

**[05:19]** O Express eu preciso importar, acho que eu não preciso importar, porque ele está como Namespace aqui, global. Então, a primeira coisa que eu vou fazer aqui, como eu fiz, se eu tenho Data, eu quero ver se eu tenho Files. Então, se eu tenho Files, vai ser a mesma história. Agora, o que eu tenho que tomar cuidado no caso do Files, se eu não enviar nenhum arquivo aqui, isso aqui é Undefined. Então, porque às vezes, isso aqui tem que ficar muito claro. Vou até explicar isso de uma forma melhor. Eu posso não enviar nenhum desses arquivos, ainda há a possibilidade desse objeto aqui ser um objeto que ele vem e não tem nada dentro dele.

**[06:10]** Então, a verificação é um pouco mais específica. Se eu tiver Files, eu quero ver quantos Files eu tenho lá dentro. Caso contrário, já vai ser falso. Então, beleza. Se ele entrou no HasData, a festa do processamento ali, vai acabar retornando tudo bem. Agora, a gente pode fazer aqui antes, inclusive, um if, que se eu tiver Files e Dados, que a gente falou que não é possível enviar os dois ao mesmo tempo, eu posso fazer um throwNewBedRequestException, que vai acabar lançando um erro 400, é o usuário que está mandando errado.

**[07:04]** Posso falar assim, Files and Data cannot be sent together. De bom tamanho para a gente poder brincar. Inclusive, vamos fazer o seguinte aqui. Eu já quero testar aquele erro ali, porque a gente está brincando bastante com enviar requisição para valer, para poder ver se está tudo certo. Então, nós vamos gerar mais um pet, mas agora vai ser de upload de vídeo. E aí, o ContentType, ele vai ser o MultipartiformData. Vai ser exatamente isso aqui que o Copilot já me sugeriu. Mas aí tem que ser colocado aqui um delimitador, porque não é igual um JSON, que nós temos toda uma linguagem bem definida ali para poder saber onde está começando o campo, onde termina e tudo mais.

**[08:00]** Então, isso aqui, ele abre um delimitador e para cada campo que eu quiser enviar, a gente vai colocar um outro delimitador com o mesmo nome que eu coloquei aqui. E aí, tanto faz aqui. Posso colocar esse WebKitFormBoundary1234. Inclusive, vou até colocar aqui, 1234. Sem problema nenhum. Aí, quando eu defino isso aqui, eu vou colocar o ContentDisposition, que vai ser o formato de dado formData. E aqui, por exemplo, eu posso colocar o banner, que é o nome do campo que vai ser capturado aqui.

**[08:48]** Isso é como a requerição é enviada. E aqui seria o filename, como ele vai chegar lá. Então, vamos supor que fosse um vídeo mp4 e eu coloco aqui qual é o conteúdo desse arquivo. Ah, seria um vídeo mp4, por exemplo. Aí, se eu quiser brincar, que eu não tenho um vídeo aqui no momento, o REST Client consegue capturar qualquer conteúdo de um arquivo. Aqui, se eu colocar, assim, sinal de menor, ponto, barra, message.json, dockerfile, qualquer coisa que eu quiser enviar. Se a gente está enviando aqui um JSON, é possível fazer isso. Estou enviando um JSON aqui, mas falando que ele é uma imagem. Aí, eu tenho que fechar isso aqui. Aí, eu preciso...

**[09:36]** Se eu quero só enviar esse dado aqui, eu tenho que colocar o fechamento. Então, isso aqui seria um dado correto que eu estaria enviando. Estou com a minha API rodando, não, porque eu tinha parado lá no início da aula. Vamos rodar ela aqui novamente e eu vou enviar isso aqui. Aí, a gente errou em alguma coisa. expect end of form. Então, eu coloquei aqui o boundary, 1, 2, 3, 4. Aqui, eu acho que está faltando... Aqui, na verdade, são...

**[10:25]** Esse número de ifins aqui, que são 1, 2, 3, 4, 5, 6. Aqui em cima são 4. Beleza, vamos enviar de novo. Agora sim, o que aconteceu? Olha só. Ele não deu nenhum erro, né, porque eu só estou enviando files. Inclusive, vamos até fazer um console.log de files, para ver o que está chegando ali. Fazendo aqui o envio. Veja só. Então, eu tenho o objeto com o banner, eu tenho apenas um banner só e aquele maxCount, a gente está delimitando para vir somente um.

**[11:14]** Eu tenho o nome do field, que é esse mesmo nome aqui, o arquivo, o nome original, o encode, o mimetype e aqui está o conteúdo dele, que é o buffer. Lembra que eu falei do buffer do node? E aqui o size. Então, a gente já tem as informações bonitinhas conforme a gente precisa lá no caso de uso. Mas, beleza. Aqui, vamos pegar um novo arquivo. Aí, para poder enviar uma informação comum como texto, eu vou colocar, por exemplo, um title da vida. Não preciso desse ponto e vírgula. Estaria enviando, por exemplo, um textplain.

**[12:00]** E aqui embaixo, vamos colocar assim, vídeo, teste. Aí, esse cara que vai fechar, esse aqui, tira os dois tracinhos. Então, eu tenho dois blocos. Então, é assim que funciona. É sempre essas tags delimitadoras. Aqui que ele sabe que fez o encerramento. Então, vamos fazer aqui o envio. Malformed. O que eu fiz de errado aqui? Deixa eu cortar uma formideira que eu tenho. Só para eu não ficar batendo a cabeça. Eu iniciei. Ele vai ter um outro que vai fechar, na verdade, aqui.

**[12:49]** Eu dupliquei esse carinha aqui. Então, agora sim. Olha que interessante. Essa questão de a gente ter o update.dto ali. A gente vai ver que tem os dois dados. Tem hora que ele zica. Nas últimas versões do REST Client, tem hora que ele zica o botão de enviar request. Olha só. Então, eu tenho o banner e o title. Então, a gente já conseguiu fazer essa validação aqui, testando ela. Impedindo que ou a gente vai fazer aqui o update ou fazer o file.

**[13:39]** Vou fazer o seguinte, pessoal. Eu vou terminar isso na próxima aula para a gente poder ter mais tempo. Mas a primeira parte aqui, que é, na verdade, a explicação, a delimitação aqui do intercepto, já está pronta. Agora fica mais fácil poder lidar com os arquivos. Então, vamos seguir a nossa saga. É isso aí. E até a próxima.

---

← [Criando endpoint de atualização de um video](../m24-video-api/f344-m24-a08-criando-endpoint-de-atualizacao-de-um-video.md) · [Criando endpoint para o upload dos arquivos parte 2](../m24-video-api/f344-m24-a10-criando-endpoint-para-o-upload-dos-arquivos-parte.md) →
