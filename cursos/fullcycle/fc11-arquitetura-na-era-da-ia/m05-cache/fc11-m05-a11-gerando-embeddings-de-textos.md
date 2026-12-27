---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 11
titulo: "Gerando embeddings de textos"
duracao: "06:20"
status: transcrita
conteudo_id: 18346
video_id: "3edb4a72-1e87-4b0b-a8aa-3851bbc40e61"
temas: []
---

# Gerando embeddings de textos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [O que é um modelo de embedding](../m05-cache/fc11-m05-a10-o-que-e-um-modelo-de-embedding.md) · [Similaridade, distância e threshold](../m05-cache/fc11-m05-a12-similaridade-distancia-e-threshold.md) →

## Transcrição

**[00:01]** Bom, pessoal, agora a gente vai falar sobre embeddings. E só para a gente se organizar um pouco melhor aqui no projeto, nos arquivos, deixa eu trazer aqui para vocês como é que ficou a organização disso. Dentro da pasta Models, eu tenho basicamente aquilo que eu já mostrei para vocês antes. Ticket Request, Ticket Analysis, o Fingerprint, o Cache Info, Ticket Response, o Config Update, o Config Response. E agora, o que acontece aqui no meio da história? Entraram três novos models aqui. Um é o embedding request, que é quando a gente vai ter um endpoint novo, então a gente vai mandar mensagem ali e a gente vai ter o request para a gente ter um embedding. Eu tenho o item do embedding, ou seja, vai ser o texto normal, o texto normalizado, a quantidade de dimensões que vai ter no nosso vetor e um preview, do nosso vetor, porque o nosso vetor tem mais de 1 .500 posições. Então, a gente só tem um pequeno preview ali para a gente olhar. E aqui, o embedding response para a gente retornar o resultado ali para a gente.

**[01:10]** E por que eu estou falando isso aqui? Porque o que acontece agora, pessoal, vai ser o seguinte. Eu tenho o meu normalize text, que eu já tinha antes. Eu tenho o meu build fingerprint. Eu tenho o meu build cache aqui. Nada mudou. E aqui, eu tenho o meu prompt normal. Nada mudou. Mas agora, olha só aqui que interessante. Eu tenho o meu prompt normal aqui, o create chat model, mas eu tenho um novo cara aqui nessa minha linha, que é o embeddings underline model. E ele tem uma chamada aqui, chamada de create embedding model. E o que isso, no final das contas, representa? Representa que ele vai pegar um modelo, e nesse caso, ele vai pegar ali um modelo da OpenAI, que inclusive está no meu .envy. exemplo aqui, que eu tenho o meu open embedding e aqui o model temperature, deixa eu já aproveitar e colocar aqui, tá? E o que que acontece aqui?

**[02:07]** Esse é o modelo da OpenAI pra embedding, a versão small dele. Então significa que quando, né, eu chegar aqui no meu main .py, né, e dar um create embed model, ele, né, usando o langchain nesse caso, ele já vai fazer automaticamente o quê? Uma chamada ali pra OpenAI, vai pegar aquela informação que a gente precisa, e aí com essa informação ele vai gerar o vetor, onde vai ter aquela mensagem de forma vetorizada, ou seja, a gente vai pegar aquela mensagem e transformar ela dentro de um vetor. Então aqui eu tenho um barra config, o config que eu tinha antes, aqui eu tenho o meu analyze tickets, que continua exatamente a mesma coisa, mas agora aqui, Eu tenho um barra embeddings, barra generate.

**[02:57]** E esse generate ele vai usar aquele request que eu falei para vocês. Lembra do nosso model? Ou seja, eu tenho embeddings request, onde eu vou receber uma lista de textos onde eu posso trabalhar. Ou seja, eu vou receber diversos textos. E o que ele vai fazer? Vai normalizar os textos normalmente. Ou seja, vai ser uma listagem. Então, ele está pulando linha para cada texto. Ele vai normalizar. Vai verificar o tempo. E agora, o que vai acontecer? Ele vai pegar aqui, embeddingsmodel.embeddocuments. Lembra que a gente tinha aqui embeddingsmodels para a gente? Cadê o nosso camarada? EmbeddingsModel, que é o nosso creating embeddingsModel. Agora, aqui, o que ele vai fazer? Ele vai usar esse cara. Cadê aqui? EmbeddingsModel.embeddocuments. E agora aqui, ele vai pegar quais documentos que eu estou querendo fazer o embedding, para gerar o nosso vetor.

**[03:51]** São os textos que eu normalizei e que eu recebi via request agora aqui. E aí, para cada cara desse aqui, eu vou ter, no final das contas, o item desse embedding. Ou seja, eu tenho o texto, o texto normalizado, as dimensões do meu vetor e um preview desse vetor que foi gerado aqui, baseado nisso. E aqui, para cada um deles... ele vai preenchendo aqui. Então, basicamente, é uma sintaxe do Python. Ele fala que para cada item que eu tenho dessa forma, ele vai fazer um for e vai preencher cada um desses campos. E aqui eu tenho o meu log, que eu vou trazer essa informação para a gente olhar aqui no nosso log. Somente para você saber, aquele log block, eu criei aqui num arquivo log_helpers para não ficar meio que misturado dentro da nossa aplicação.

**[04:42]** Então, vamos rodar esse cara agora aqui. Então, vamos lá. Aqui. Está rodando. Vou aqui no meu teste.http e a primeira coisa que eu vou fazer, eu vou chamar a IA, a segunda vai retornar o cache e aqui a configuração atual do embedding que eu tenho e eu tenho aqui a opção de gerar embedding de textos, que é esse cara aqui que eu quero nesse momento. Então, eu vou dar um send request aqui para mim. E olha só o que aconteceu. Embeddings gerados. A contagem de textos foi três, as dimensões foram 1536, que é a dimensão ali do modelo da OpenAI, e o tempo que ele demorou aqui para gerar para a gente os nossos embeddings. E o resultado aqui foi basicamente isso. Ele trouxe o model, quais foram os itens, como calcula a minha assinatura, o texto normalizado, as dimensões do embedding e um preview de como que é o nosso vetor que ele foi gerado.

**[05:43]** E aqui, mesma coisa com o outro texto. Quero cancelar meu plano. E outra coisa aqui, não consigo acessar minha conta. Então, para cada item, para cada texto que eu mandei aqui, se você olhar, foram vários textos aqui que eu acabei enviando. Então, esses textos aqui foram os textos que eu acabei fazendo a geração desse embedding aqui. Lembrando que isso aqui teve uma camada de abstração do LangChain, mas eu poderia fazer uma chamada normal utilizando o SDK da OpenAI, que acaba sendo bem simples. Mas eu estou usando o LangChain para facilitar aqui a nossa vida. Fechou? Então, vamos para a próxima.

---

← [O que é um modelo de embedding](../m05-cache/fc11-m05-a10-o-que-e-um-modelo-de-embedding.md) · [Similaridade, distância e threshold](../m05-cache/fc11-m05-a12-similaridade-distancia-e-threshold.md) →
