---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 6
titulo: "Criando objeto de valor para banner do video"
duracao: "18:06"
status: transcrita
conteudo_id: 11967
video_id: "7925fb6d-edc6-422e-a529-6af943c69541"
temas: []
---

# Criando objeto de valor para banner do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Criando objeto de valor para abstrair upload das imagens](../m19-video-entidade/f344-m19-a05-criando-objeto-de-valor-para-abstrair-upload-das.md) · [Terminando outros objetos de valores para as imagens do vídeo](../m19-video-entidade/f344-m19-a07-terminando-outros-objetos-de-valores-para-as.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuam acessando o nosso código free e fácil de ver no catálogo. Na última aula, nós criamos aquela abstração para poder descrever os uploads das imagens. Entendemos ali que não tem preocupação nenhuma com aonde a gente vai armazenar. A gente quer armazenar o nome e o local que essa imagem está. Então, nessa aula, nós vamos criar os objetos de valores das imagens do vídeo utilizando aquela abstração. Então, bora começar aqui no VS Code. Então, eu vou fechar essa pastinha shared aqui. E dentro de vídeo, eu vou criar o banner.vo.ts. Então, vai ser uma classe que vai estender do ImageMedia.

**[00:49]** Então, ele tem nome e location. Isso já está mais que batido. Mas aqui eu quero preocupar, eu falei na última aula que eu não quero colocar validação nessa abstração. Eu quero que cada objeto de valor se preocupe da sua forma. Então, eu vou criar duas variáveis estáticas para a gente poder descrever qual que é o tamanho máximo. Por exemplo, 2 megas. Colocando aqui com a multiplicação fica fácil, porque a gente está trabalhando com bytes. Então, 1024 bytes vezes 1024 dá 1 mega, vezes 2 dá 2 megas. Aí temos os MIMETYPES. São os tipos dos arquivos.

**[01:37]** Eu posso colocar um jpeg, png e um image.gif. Colocando estático aqui, porque aí fica fácil para poder capturar esse valor quando for necessário. Agora, dado que eu vou fazer essa validação de MIMETYPES. E também eu vou querer gerar um valor aleatório para o nome do arquivo. Usar aqui o construtor. Poderia passar aqui o nome original do arquivo. O location vai ser definido dentro dele, eu não precisaria passar essa informação. Na verdade, eu prefiro usar um método estático. CREATE FROM FILE, por exemplo. Um factory method, que vai acabar sendo assim.

**[02:24]** E deixo o construtor para poder hidratar ele de forma simples. Então, o que eu poderia receber aqui? Eu poderia receber o roundName, que é o nome original dele. Qual é o MIMETYPE. O size atual. E já está de bom tamanho. Então, a validação do MIMETYPE a gente vai fazer depois. Tanto do tamanho, quanto do MIMETYPE. Validação de tamanho. Validação do MIMETYPE. A gente vai abstrair isso, porque vai ser usado nas outras imagens, também ali no vídeo.

**[03:14]** A questão de gerar um nome aleatório. GERAR NOME ALEATÓRIO. Também eu vou fazer depois. Mas no final das contas, então, a gente vai acabar tendo aqui um NEW BANNER. Passando qual que é o nome ainda que a gente não tem. Que é o nome aleatório. E a localização a gente vai pensar nisso também. Aí aqui, vamos definir a tipagem para esses caras. O roundName vai ser STRING, o MIMETYPE vai ser uma STRING também e o size vai ser um number. É bem fácil.

**[04:00]** O que está faltando aqui que ele está chiando comigo? Só porque as variáveis não estão sendo utilizadas e por algum motivo... Vocês viram que ficou tudo em negrito aqui? Estranho, né? Com o meu banner já definido, vamos chegar lá no agregado de vídeo e definir esse cara. Então, eu vou ter aqui um banner. No construtor, ele não vai ser obrigatório. Então, eu vou passar a interrogação ali. Por que não vai ser obrigatório? Porque a princípio eu posso criar o vídeo e eu não tenho esses uploads. Isso vai ser criado com o tempo. A gente até imagina ali, estou criando um novo conteúdo.

**[04:45]** Coloco todas as informações. Se tem muita informação para colocar, os uploads vão vindo conforme necessário. Já dentro aqui do comando de criação, vamos pensar. Aqui no comando de criação até poderia ter o banner também que não seria obrigatório. Agora, aqui ele é obrigatório? Ele sempre vai existir mesmo que ele seja NULL. Então, vamos colocar aqui que é banner ou NULL. Já aqui no construtor, banner vai ser igual a props com optional chain em NULL. Porque como ele pode ser undefined, se eu passar ele somente dessa forma aqui, ele vai falar, opa, banner undefined não é atribuível para banner ou NULL.

**[05:35]** Então, tem que ter o optional chain, porque se ele for undefined, a gente força ele para NULL. Aí as propriedades aqui estão sendo passadas na criação, beleza. Então, isso aqui já está feito. Nessa questão de validação aqui do tamanho, do MIME type, como eu não estou colocando algo que seja inerente aqui ao vídeo mídia para não ficar muita coisa e o vídeo mídia não vai se validar, porque a gente vai usar aqui um construtor, daqui a pouco vai ter a questão do header também, a gente vai ver o resultado final. Eu quero acabar criando uma validação de forma separada. Vou criar aqui um MediaFile.validator.ts Vai ser uma classe bem comum, em que a princípio eu recebo aqui no meu construtor qual é o meu tamanho máximo e aqui eu vou colocar um nome diferente para os MIME types válidos, com o valid na frente.

**[06:49]** Então, eu inicio essa classe com as minhas restrições. Então, eu vou ter um método de validação, vou chamar validate. Em que eu recebo qual é o nome original do arquivo, que eu vou chamar de roundName, qual é o MIME type do arquivo e qual o tamanho dele. Então, vamos criar aqui a tipagem em TypeScript. Tá, recebi esses três caras. Então, ok, eu vou fazer a validação do tamanho do arquivo, depois o MIME type e por que eu estou passando o nome para cá?

**[07:36]** Justamente para a gente poder gerar um nome aleatório a partir desse nome. Então, eu já quero que essa validação também nos ajude com isso. Quero já retornar aqui um novo nome aleatório. Então, vamos criar aqui um private validateSize, que vai ser se o size é menor ou igual que o size atual. No caso do MIME type, posso só o incluir. Passo ali o valor do MIME type para o array. Se não tiver incluso, ele vai retornar falso aqui. A gente faz as duas chamadas ali em cima.

**[08:34]** E eu posso colocar dois erros. Vou colocar eles dentro aqui da mesma classe. Vou chamar de Invalid MediaFileSizeError, que é do tipo de error. Aí eu quero receber aqui no construtor, até para ficar mais interessante, eu quero receber qual é o meu valor atual de tamanho. Qual é o tamanho máximo. A gente pode falar, olha, Invalid Media Size, aí coloca ali um sinal de maior, tá bom. E agora um erro para o MIME type.

**[09:19]** Será que o Coal Pirate aqui acaba gerando para mim? Construtor, eu tenho o meu MIME type atual. E quais são os válidos? Aí aqui eu poderia gerar, fazer um join, com uma vírgula, né. Que ele mostra ali qual é o meu atual. E quais são os válidos. Aí aqui eu tenho que fechar. Beleza. Então aqui dentro do meu método, a gente pode fazer as duas validações e chama os erros.

**[10:05]** E no final das contas, a gente retorna o novo nome aleatório. Esse novo nome aleatório, poderia ser um método aqui, né. Vamos criar aqui um generateRandomName. Passo o meu nome original. Eu quero extrair a extensão para concatenar depois com o novo nome que a gente tiver. Então pego aqui a extensão, RoundName, Split, Pop. Que aí ele vai separar ali, por exemplo, File, JPG. Aí com Pop eu pego somente a extensão aqui.

**[10:51]** Sem ponto, né. Então, a gente pode usar o Cripto do Node. Importar ele aqui em cima. Import Cripto. A gente consegue gerar, na verdade não dessa forma, né. Com Import S6. Então aqui eu posso fazer um Cripto. Cripto.create. Hash com o SHA-256. E o dado que a gente vai criptografar com o SHA-256 pode ser o nome mais um Math.handle mais a data atual.

**[11:51]** E aí para poder pegar isso aqui no formato de String eu uso o Digest. Hexadecimal. E concateno com a extensão. Que era o que eu queria lá, né. Porque isso aqui vai gerar o novo nome. Aí vai ser o novo nome e ponto a extensão. Então a gente passa ele aqui. Foi de bola. Então agora eu posso criar o meu MediaFile. Validator. Vai ser igual a new MediaFileValidator. E eu tenho que passar o BannerMaxSize, que é o tamanho máximo, e os meus MIME Types.

**[12:41]** Se eu chamar a validação aqui ele vai estourar e é aí que eu vou usar o Wither pra gente poder ter aquele comportamento mais fluido. Então eu posso fazer um return either.safe E aí eu faço aqui o meu MediaFileValidator.Validate passando o nome original, o MIME Type e o Size. Aí eu recebo aqui o meu novo nome. A gente pode colocar até um new name aqui como o alias. E esse Banner daqui vem pra cá. Então aqui eu tenho o meu new name.

**[13:31]** E o local, hein? Qual que vai ser o local? Eu poderia armazenar num barra vídeos o ID do vídeo, o UID mais um images, né? Mas nesse caso eu teria que ter o ID do vídeo aqui então. Posso passar então o vídeo ID que vai ser uma String. Então aqui a gente já concatena direto. Vou passar vídeo, vídeo ID, o Copilot pegou a ideia. Pronto, então tá aqui o nosso local. Olha só, a gente tem 37 linhas, a validação, ela está totalmente abstraída. As outras imagens vão ser idênticas a essa. Mas essa repetição aqui conforme o Uncle Bob fala, não é uma duplicação intencional.

**[14:25]** Ela é acidental. Ela vai ser no momento idêntica entre os objetos de valores, mas todo o nosso código aqui, ele está bem abstraído na validação que vai permitir que refatorações não causem catástrofes aqui no nosso código. Por isso que eu não quero colocar essa validação, se eu colocasse esse trecho aqui, eu poderia fazer algo do tipo máximo que eu poderia abstrair, seria invalidate maxsize valid minetypes. Aí eu poderia passar se eu quisesse esse trecho de código, para cá e aqui.

**[15:32]** Eu poderia fazer essa situação lembrando que isso aqui vai lançar exceção. Tem que tomar muito cuidado com isso. Então, aqui eu não teria outro motivo. Estou colocando até o name aqui apenas já pensando que poderia ter outro retorno. Mas eu poderia retornar ele direto. Esse é detalhe também de ajuste. Eu poderia retornar assim. Eu teria que ter um roundname aqui também. Isso aqui poderia virar, na verdade, um objeto. Vai ficar fácil. Então, aqui vem o maxsize, o valid minetypes.

**[16:22]** Aí está vendo como que muda aqui a história? Porque a não ser que isso aqui fosse estático, aí eu poderia usar aqui direto um image validate e a abstraria. Até que acho que não fica ruim isso aqui. A gente passa dessa forma. E aqui vem o media validator. O que faltou aqui? A gente tem que passar mais coisas aqui, está vendo?

**[17:10]** Eu tenho que passar quais são os qual é o meu minetype válido, por isso que eu não acho que isso aqui fica legal. Mas seria uma opção também. Só estou demonstrando como seria. Passaria um método para poder fazer essa validação ali com todas as informações. Chamaria e ficaria um pouco menor. Ficaria mais abstraído. Mas também ficaria um método aqui que a imagem se não usaria. Então não gosto dessa abordagem, mas isso aí também vai de cada um. Então pronto. Agora as outras imagens vão ser dessa forma. Na próxima aula a gente termina para ver todas as imagens e também os testes para poder consolidar essa parte. E aí também a questão do vídeo vai ficar mais fácil. Então pessoal, vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Criando objeto de valor para abstrair upload das imagens](../m19-video-entidade/f344-m19-a05-criando-objeto-de-valor-para-abstrair-upload-das.md) · [Terminando outros objetos de valores para as imagens do vídeo](../m19-video-entidade/f344-m19-a07-terminando-outros-objetos-de-valores-para-as.md) →
