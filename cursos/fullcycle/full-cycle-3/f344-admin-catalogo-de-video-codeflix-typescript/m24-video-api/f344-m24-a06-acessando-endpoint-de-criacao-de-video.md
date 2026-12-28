---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - API"
aula: 6
titulo: "Acessando endpoint de criação de video"
duracao: "09:53"
status: transcrita
conteudo_id: 12164
video_id: "34fa76a8-0e3c-464e-bc2e-623c8a442a20"
temas: []
---

# Acessando endpoint de criação de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - API](f344-m24-video-api.md)

← [Acertando todas migrations do projeto](../m24-video-api/f344-m24-a05-acertando-todas-migrations-do-projeto.md) · [Acessando endpoint de capturar um video](../m24-video-api/f344-m24-a07-acessando-endpoint-de-capturar-um-video.md) →

## Transcrição

**[00:00]** Salve deus, beleza? Continuamos aqui no nosso Code Fix, ou seja, no catálogo. Nós vamos brincar com aquelas actions ali que estão no vídeo Controllers. Nós vamos começar pela aquela de criação, o caso de hoje já está criado, mas ele está utilizando aquele design ali com CQF, só para a gente poder consolidar. Mas, então, vamos aqui para o VS Code. Agora, eu estou focado mais em testar a aplicação para valer rodar ali o npm start dev e ficar mandando as requisições ali. Inclusive, eu já fiz um pré-teste antes da aula e eu vi que eu tinha esquecido algumas coisas na hora de ver se tudo estava ok.

**[00:48]** Vou até colocar aqui para que vocês vejam, porque o commit já estava aí, eu vou fazer o commit de novo. Mas, eu tinha registrado a validação lá dos IDs de gênero com o nome de categoria que eu fui copiando. E, obviamente, se não tem teste, se você não fez nada, só depois que você vai acabar descobrindo. E eu não tinha exposto ele também no exportes do módulo, então, o módulo de vídeo não iria conseguir utilizar. E, também, aqui na parte dos módulos do database módulo.ts, no for root eu tenho que passar a lista toda de módulos que eu tenho na minha aplicação. Então, se eu tiver 50 módulos, eu tenho que passar esses caras.

**[01:35]** Então, eu não tinha passado os outros, então, pronto também. Então, eu vou até aproveitar aqui antes da aula, baseado no último commit que eu fiz, eu vou fazer um commit. Amende aqui e pronto. Então, a gente vai se concentrar em fazer a criação do produto. Daqui a pouco, a gente vai refrescar a memória lá no controller. Mas, para poder ficar fácil esse teste, nós vamos utilizar, vou utilizar aqui o REST Client, ele tem um recurso muito poderoso, que é a nomeação das aquisições. E, a partir dela, você pode acessar dados da resposta.

**[02:21]** Ele guarda esses dados localmente, você pode aproveitar em outras aquisições. Isso aqui vai ser muito bom, porque lá na hora de criar o vídeo, eu vou ter que passar um ID de categoria, um ID de gênero, um ID de castmember. Então, a gente teria que criar esses caras antes. Poderia até ter um ID fixo, mas, às vezes, o banco de dados é resetado. Então, essa configuração acaba ficando dinâmica. Por quê? O que tem que tomar cuidado, se você for usar o REST Client, você coloca as três hashtags antes, aí, depois, uma hashtag com esse arroba name e coloca o nome que você quiser. Eu estou utilizando aqui o estilo KML Case. Então, tem Create Category. Depois que você faz a requisição, igual eu fiz aqui, que, obviamente, eu tenho que rodar a minha aplicação, como piloto do Bonitinho, na hora que eu fizer a minha requisição, ele vai mostrar a minha categoria que foi criada.

**[03:20]** Então, eu quero armazenar esse ID aqui que está dentro desse data. Então, consigo pegar a requisição, a resposta dela, o BORI, aí eu coloco data.id. A gente está trabalhando com JSON, então, fica fácil. Estou colocando em uma variável, assim que a gente defina a variável aqui com essa extensão, que fica mais fácil para poder usar depois, porque isso aqui é uma interpolação que está sendo feita. Ficar copiando isso ali para baixo é muito ruim. Usar a variável aqui é mais fácil. Então, tem que colocar essas três hashtags depois da requisição, aí você declara a variável e depois outras três hashtags para continuar colocando outras chamadas. Aí, eu fiz a mesma coisa para o gênero.

**[04:06]** Eu vou pegar Create Genre Responsible Data ID e o Cast Member também é a mesma coisa. Então, vamos só brincar aqui. Eu posso criar uma categoria, criar um gênero e criar um Cast Member. Aí, agora, fica fácil para a gente poder gerar uma nova chamada aqui de vídeo. Vamos colocar, assim, o post. Http localhost na porta 8000. Aí, eu vou ter aqui um vídeo. Vou ter o application JSON. Será que ele gerou certo aqui?

**[04:52]** Deixa eu só conferir se ele colocou todas as informações necessárias. Tem o título, a descrição, o ano de lançamento, o Opened, OK. Na verdade, a gente está usando... Deixa eu só confirmar, é IsOpened ou Opened? Eu compilo e chequei, às vezes, pode ser IsOpened, né? E no vídeo input também. A gente está usando o IsOpened. Então, aqui, ele quase acertou, né? Aí, tem o Rating, o Duration, aqui, os três relacionados.

**[05:44]** Acredito que está correto. Então, aqui também eu posso colocar um name nela, que depois, para poder brincar com os uploads, eu vou criar aqui o meu Create Video e três hashtags de novo. E quero armazenar o vídeo ID. Que vai ser exatamente o createvideo.response.bodydataid. Por que ele está mostrando esse sublinhado aqui? Porque ele está falando que a requisição ainda não foi enviada. Então, já fique atento, se ele está mostrando isso aqui, não é um erro. Se fosse um erro, você estaria com o sublinhado em vermelho. Então, isso aqui é muito bom para você saber se você enviou ou não. Então, show de bola. Então, aqui embaixo, a gente passou todas as variáveis com a dupla chave.

**[06:34]** Vamos fazer aqui o envio para ver o que vai acontecer. O que aconteceu aqui? O que não foi? Será que eu coloquei os três hashtags certinho? Ah, eu coloquei o 8000. Onde eu arrumei esse 8000? Pronto, criou o vídeo. E está aqui o retorno. Ele vai retornar com o ID, com o título, descrição, ano de lançamento, duration, rating. Todas as informações estão aí, os relacionamentos. A gente está dividindo dessa forma, colocando ali só um... um array para todos os IDs e ele de forma mais completa. Esse formato que a gente colocou aqui. Lá no controller, como nós já temos isso criado, vamos consolidar isso aqui na aula, porque nós temos o DTO sendo recebido.

**[07:29]** Aí, ele já está sendo validado aqui, conforme a gente já sabe. E aí, o caso de uso é executado, é capturado apenas o ID. A gente não retorna nada aqui. Então, a criação, ela não sabe das necessidades de como que o usuário quer as informações, de como que ele precisa. Ele não sabe também como ele retornar o vídeo de forma completa. Quem vai saber é o caso de uso de captura do vídeo. Então, aqui, eu já estou retornando ali os dados. O que está faltando para a gente poder fechar isso aqui, eu vou pedir para vocês na fase de projeto, que é o vídeo presenter, que é o que a gente já viu aí. Você vai pegar os dados ali e só fazer a consolidação dessa resposta.

**[08:19]** Mas isso vai ficar idêntico ao que a gente já tem aqui como... Ah, eu fechei a aba, não é? Então, o que está faltando é pegar o que o retorno e fazer isso. Então, olha que legal essa questão de como que funcionaria. Não tem problema nenhum em ter dois casos de uso sendo executado. Posso ter vários casos de uso, se eu quiser, mas desde que faça sentido e desde que não sejam casos de uso que vão fazer mudança no estado das informações. Porque, como eu já expliquei, se eu tiver aqui um outro caso de uso, save alguma coisa, como que eu vou garantir consistência nessas duas chamadas?

**[09:04]** Aí eu teria que jogar, trabalhando com banco de dados, um controle transaccional para a camada do controller. O controller é apenas um meio que a gente está acessando, ele não tem essa responsabilidade. Então, eu estou dispersando essa coordenação das regras de negócios fazendo a minha aplicação ficar mais complexa. Então, o create aqui já está ok. Beleza. Tudo de bola, pessoal. Então, agora a gente vai brincar bastante com o StartDev. Bom que a gente vai vendo se tem algum bug ainda, porque daqui do gênero para cima, nós temos testes aos montes. Então, se tiver algum bug, vai ser um bug bem pontual.

**[09:50]** Então, pessoal, vamos seguir nossa saga. É isso aí e até a próxima.

---

← [Acertando todas migrations do projeto](../m24-video-api/f344-m24-a05-acertando-todas-migrations-do-projeto.md) · [Acessando endpoint de capturar um video](../m24-video-api/f344-m24-a07-acessando-endpoint-de-capturar-um-video.md) →
