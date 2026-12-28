---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 4
titulo: "Criando caso de upload de upload das imagens parte 2"
duracao: "15:05"
status: transcrita
conteudo_id: 12143
video_id: "45fd4cf2-2f15-4601-a551-3dbda226561c"
temas: []
---

# Criando caso de upload de upload das imagens parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Criando caso de upload de upload das imagens parte 1](../m22-video-casos-de-uso/f344-m22-a03-criando-caso-de-upload-de-upload-das-imagens.md) · [Criando contrato do storage e implementação em memória](../m22-video-casos-de-uso/f344-m22-a05-criando-contrato-do-storage-e-implementacao-em.md) →

## Transcrição

**[00:00]** Salve, galeras. Beleza? Continuando a acessar aqui o nosso Codecir que está assistindo o catálogo. Na última aula, nós começamos a criar ali o nosso caso de uso. Na verdade, é por isso que eu dividi essa aula em duas para não ficar muito grande ali e separar os propósitos. Nós criamos a classe do caso de uso de upload das imagens e delimitamos o input e o output. É a primeira coisa que a gente tem que fazer. Então, com o input ali eu tenho o ID do vídeo e os dados do upload que estão vindo e o output que vai devolver apenas o ID porque nós estamos trabalhando com o CQS. Então, bora aqui para o nosso caso de uso para a gente poder implementar a nossa lógica. Qual que é a primeira coisa que a gente tem que fazer aqui antes de processar esse upload? Ver se o vídeo existe, né?

**[00:48]** Então, vamos fazer aqui o seguinte. Vamos pegar, aproveitar e copiar já esse código que vai gerar o vídeo ID e vai tentar fazer a consulta. É a primeira coisa que a gente tem que fazer. Então, eu tenho que importar aqui o vídeo ID. Aqui vai ser... Eu coloquei vídeo ID por causa que eu não estou no contexto ali do próprio vídeo para poder ficar mais claro. Tem aqui o Not Found. Cuidado, vai importar somente o seu e não lá do ReactVX e aqui o vídeo ID. Beleza. Então, eu preciso do repositório do vídeo.

**[01:36]** Então, vamos colocar aqui um private vídeo repo. Vai ser um iRepository, ou melhor, iVideoRepository. Tá, esse aqui foi o primeiro passo, nós temos que ver se o vídeo existe. Agora, eu posso fazer o upload das três imagens. Eu tenho o banner, thumbnail e o thumbnail ref. Seria interessante que a gente soubesse trabalhar com as três. E aí eu gosto sempre de fazer aqui um mapa para poder ficar fácil de saber com qual delas que eu estou trabalhando. Então, eu vou gerar aqui uma constante que vai ser um imagesMap. A gente sabe que o campo build, que está sendo passado aqui, ele vai ter um desses três valores.

**[02:36]** Inclusive, acho que até dá para poder fazer assim, colocando o estilo literal. Também seria uma outra opção. Melhor, peraí. Aqui, vai que seria tipo literal. Quando eu coloco aqui vídeo, ele não é mais uma string, ele é o literal dos três. Então, aqui eu estou falando assim, isso aqui vai ser um... O banner vai ser do tipo lá do objeto de valor. Thumbnail, do tipo thumbnail. Thumbnail ref, do thumbnail ref. Aí, olha só, fazendo isso aqui, a gente pode pegar um imagesMap na posição inputField, que eu estou pegando um dos três, certo?

**[03:37]** Então, a gente vai ter um createFromFile. Porque todos os três têm, eles não têm a mesma base. Então, eu fico fazendo o if, não preciso ficar fazendo o if ali. Se é um, se é outro, é a mesma operação. Então, eu vou fazer uma criaçãoFromFile. Eu preciso passar aqui o rawName, eu não tenho. O inputFile. RawName. Preciso passar o mimeType, também eu tenho o mimeType. Preciso passar o size, também eu vou ter o size. E, por último, qual é o videoId, o videoId também eu tenho.

**[04:26]** E o videoId, ele precisa do objeto de valor, né? Então, aqui, na verdade, vai ser o videoId. Na verdade, até daria para poder minimizar isso aqui. Se eu fizer assim, inputFile, pegar todas as informações de file, retirando aqui, se ele não chear a tipagem, são os mesmos nomes, exceto o videoId, que é a instância do objeto de valor. Então, olha só, isso aqui vai nos dar o quê? Vai nos dar a imagem, que ele retorna um header, né? E aqui eu posso colocar um asArray para poder pegá-lo bonitinho, pera aí.

**[05:15]** Aqui já... Começou a dar as licas ali na tipagem, olha. Então, aqui eu pego... o objeto de valor que foi gerado, ou o errorImage. Então, eu não estou preocupado ainda com o upload, tá? Se acontecer aqui um erro, não tem outra coisa para poder fazer aqui, eu não preciso retornar um erro completo, eu já poderia fazer um throwNewEntValidationError, que aconteceu aqui um erro, né? Então, eu passo aqui o array com a posição inputFile no meu objeto, com o errorImage.message.

**[06:07]** Com o erro que aconteceu, né? E aqui ele... vai chear porque esse field não é uma string, né? O que ele está... Aqui, na verdade, precisa ser um array. Deixa eu tirar a string daqui para ver se ele vai chear. Não cheou também. Beleza. O que a gente pode receber aqui no final das contas, né? Eu posso receber... um erro... aqui do nosso... createFromFile. A gente recebe sempre os mesmos tipos, né? Não tem nenhum tratamento específico de erro para poder fazer, vou ter sempre a mensagem, todos os três terão a mesma coisa.

**[06:58]** E a gente pegou, então, o tipo certinho ali, então, a gente estaria... formatando aqui o erro corretamente. A gente tem ali a questão do MIMETYPE, tem a questão do SIZE com relação ao que está ali, ele pode acabar retornando... Daria até para a gente poder, agora vendo isso, poder colocar os erros que podem retornar, esses dois erros aqui, né? Um ou outro. Poderia colocar um IDER com... a própria referência da classe, o primeiro erro ou o segundo, para poder melhorar essa documentação. Beleza. Aí, agora, chegou a hora de se preocupar com o PILOGE.

**[07:47]** Obviamente, eu não vou fazer o PILOGE nessa aula aqui. Mas a gente vê que, como que o Domain Dream é isso, o que eu gosto de pensar e refletir, como que o Domain Dream é isso, o que eu gosto de pensar e refletir, como que o Domain Dream é legal. Porque, olha só, eu não me preocupei aqui até agora em lidar com como isso vai ficar armazenado em algum lugar. O próprio objeto de valor aqui das imagens já está resolvendo toda a nossa questão, que a gente já viu aqui. Então, agora, eu vou armazenar esse objeto de valor, né? Então, eu não sei o que eu vou ter ainda. Eu sei que eu vou ter um STORAGE.

**[08:33]** Em quê? Vou ter um método STORE, quero colocar dessa forma. E aí, aqui não tem segredo. Se você nunca modelou uma classe genérica para poder fazer o STORAGE, você vai fazendo ali e vai vendo os dados necessários que você precisa. Claro que eu vou precisar do quê? Deixa eu passar aqui um objeto. O INPUT. PONTO FILE. Dentro do nosso BANNER, ou melhor, dentro do BUFFER, eu tenho, ou melhor, dentro do INPUT FILE, eu tenho o DATA. É o BUFFER. Vou passar o BUFFER, armazeno o BUFFER, que tem todo o conteúdo que a gente precisa. O MYMTYPE é necessário.

**[09:19]** Isso aqui eu já estou antecipando. Por quê? Na hora que a gente for salvar lá no Google Cloud, é interessante falar, isso aqui é uma imagem JPEG. Ah, não, PNG, porque aí ele já vai salvar com esse MYMTYPE lá, eu consigo ter um preview do arquivo, enfim, a gente tem benefícios quanto a isso, mas não é obrigatório. E qual seria o local de armazenamento? Eu vou chamar isso de ID. E qual seria o local? Aqui na imagem que eu recebo, aqui... a gente tem os três. Será que a gente não colocou essa... A gente colocou, mas acho que está com outro nome.

**[10:08]** Tem o URL, né? Eu consigo passar aqui o URL. O URL é... Na verdade, ela não é um método, ela é um campo. Porque quando a gente está lidando com esse armazenamento, cada arquivo é considerado um objeto, então o objeto tem um identificador dele. Então, o ID vai ser justamente a URL que, no final das contas, a gente colocou... o location, mais o nome do arquivo, que vai acabar sendo aqui... Vamos pegar no banner.

**[10:56]** O location é vídeos, o ID do vídeo barra image, mais o nome. Então, vai ser exatamente isso aqui que a gente estava falando. Quero armazenar em vídeos barra ID, barra images, e o nome do arquivo. O nome do arquivo. Que é o nosso novo nome do arquivo aleatório. Esse aqui vai ser o ID dele. Então, pela URL, a gente consegue sempre, depois, recuperar esse cara. Tá? Então, a gente fez o armazenamento. Até antes de fazer o armazenamento que eu fiz de forma... antecipada, a gente pode fazer a operação de negócio.

**[11:44]** Se eu verificar que a imagem é uma instância do banner, então, eu faço um vídeo... replace banner. O replace é sempre que eu consigo mudar aquela imagem. Eu mudei o banner. Ah, eu voltei para o thumbnail. E voltei para o thumbnail ref também. Então, depois, a gente faz o nosso armazenamento. Aí, eu vou precisar de fazer o save do repositório, passando o vídeo. Olha só. O repositório não sabe nada do que aconteceu. Da minha regra de negócios foi orquestrada pelo caso de uso. Então, a gente tem aqui o UOW, né? Vamos pegar o nosso UOW aqui. E IUnitOfWork.

**[12:37]** IUnitOfWork. Vamos ver como tudo se encaixa e acaba ficando... acaba fazendo sentido. Todas as operações que foram construídas aqui, a gente tem operações de negócio. Daqui para baixo é só operação de negócio. Não tem nada. Aí, eu faço o armazenamento. E aí, depois que esse armazenamento... depois que esse armazenamento... deu certo, eu vou colocar até um await aqui, né? Eu vou lá e salvo.

**[13:25]** Ah, mas e se o meu vídeo não for armazenado corretamente? Então, a gente não vai ter o IUnitOfWork. A gente não vai ter o IUnitOfWork que vai garantir a consistência. Não vai fazer nenhuma modificação. Aí, eu poderia simplesmente aqui fazer um tratamento... Se eu quisesse excluir o arquivo, eu poderia ter uma operação de excluir aqui e no catch eu faria a exclusão. Mas seria responsabilidade dele aqui garantir essa consistência. Mas esse armazenamento da imagem poderia representar como backup, alguma coisa assim?

**[14:10]** Então, depende do que você considerar que seria a forma correta de tratar isso aqui. Mas a gente tem que fazer o upload antes de salvar. O salvar é o final que a gente tem aqui, que tudo aconteceu corretamente. E até pensando bem, o nosso output, pessoal, pode ser um void, né? Porque eu não preciso retornar o ID do vídeo aqui. Poderia retornar? Se eu já estou passando ele, eu já conheço, né? Pensei melhor. Então, o que a gente não tem aqui é o storage, que eu não sei ainda como lidar com ele. Eu sei que eu vou lidar com o buffer, com o mimetype, com o local de armazenamento aqui, que é o ID, e já tem toda a minha operação de negócio feita.

**[14:56]** Agora, vamos nos concentrar em criar aqui o nosso storage para que a gente possa concluir esse caso de uso. Então, vamos continuar essa saga. É isso aí e até a próxima.

---

← [Criando caso de upload de upload das imagens parte 1](../m22-video-casos-de-uso/f344-m22-a03-criando-caso-de-upload-de-upload-das-imagens.md) · [Criando contrato do storage e implementação em memória](../m22-video-casos-de-uso/f344-m22-a05-criando-contrato-do-storage-e-implementacao-em.md) →
