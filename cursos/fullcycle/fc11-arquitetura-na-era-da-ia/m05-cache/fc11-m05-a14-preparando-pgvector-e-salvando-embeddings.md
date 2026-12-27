---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 14
titulo: "Preparando pgvector e salvando embeddings"
duracao: "08:12"
status: transcrita
conteudo_id: 18349
video_id: "aa5acdae-ec89-417d-8243-7f8e92c554ee"
temas: []
---

# Preparando pgvector e salvando embeddings

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Cache semântico não é RAG](../m05-cache/fc11-m05-a13-cache-semantico-nao-e-rag.md) · [Buscando respostas parecidas com pgvector](../m05-cache/fc11-m05-a15-buscando-respostas-parecidas-com-pgvector.md) →

## Transcrição

**[00:01]** Bom, pessoal, a gente estava falando sobre embedding, correto? Então, quando a gente gera o embedding, a gente acaba tendo essa experiência de pegar o nosso texto e transformá-lo em um vetor. Agora, a gente vai fazer isso de uma forma manual, de propósito, principalmente para você entender como que isso funciona quando nós trabalhamos no banco de dados. Para a gente fazer uma busca de similaridade e entender a distância em relação a um registro e outro, a um vetor e outro. Então, o que acontece aqui? Somente para a gente se localizar aqui no nosso programa novamente. Eu tenho aqui o normalize_text, builder_fingerprint, build_cache_key, que é o que a gente já estava acostumado, nosso prompt e etc.

**[00:51]** Até aqui não mudou absolutamente nada em relação ao que a gente está fazendo. Porém, o que acontece aqui? Nós adicionamos os seguintes endpoints. Esse generate nós já tínhamos, que é o que a gente testou na última vez prática que a gente estava trabalhando. Mas agora eu tenho esse cara, que é o semantic_cache/items. Qual que é a ideia aqui? Eu vou pegar um request, que eu vou receber, que é o semantic_cache_create_request. Se eu for aqui nos meus models, a gente vai ver semantic_cache_create_request, onde eu tenho um texto aqui para mim e uma resposta aqui em JSON. Por que eu estou dizendo isso?

**[01:36]** Porque isso vai fazer eu criar essa informação no meu banco de dados. E aqui a response é onde ele vai retornar toda a informação. E aqui são os textos do embed_request, que é o que a gente utilizou antes. Qual é a nossa ideia aqui? E o meu ponto aqui, pessoal, não é você aprender Python e aprender Langchain. É para que você entenda a ideia do que a gente está fazendo agora aqui. Quando eu recebo uma entrada de informação, o que eu faço? Eu gero o fingerprint, verifico se esse fingerprint pode ser utilizado por conta da normalização. E aí... eu tenho o meu embedding, tá? Aqui no meu caso, o meu embedding, eu dou lá embedding_query, tá? E eu passo o meu texto normalizado. E agora eu consigo ver, inclusive, a dimensão do meu vetor aqui.

**[02:26]** Então, eu dou um len(embedding) aqui para mim. E agora, aqui que está a grande sacada. Eu tenho aqui um item_id, onde eu vou executar uma função chamada insert_semantic_cache_item, onde eu passo o fingerprint. O que entrou como texto, a response que aconteceu aqui no meu JSON, que eu recebi, e o resultado do embedding que eu acabei fazendo aqui. De onde que vem essa função insert_semantic_cache_item? Eu tenho um arquivo agora que eu chamo de db.py. E somente para você entender esse db.py, eu falo qual é a tabela que eu vou usar, que é AICacheResponse. Você vai ver que eu tenho uma função que é pra ajudar a transformar esse cara próprio pra trabalhar com o PG Vector.

**[03:13]** O que é o PG Vector? É uma extensão... do Postgres para a gente trabalhar de forma vetorial. Ou seja, eu consigo fazer buscas em vetores utilizando o Postgres. Lembrando que no mercado a gente tem diversas outras opções também, como o Pinecone, que é um super banco de dados específico para fazer esse tipo de busca. Quando o meu banco de dados inicia... O que eu estou fazendo? Eu estou executando um CREATE EXTENSION IF NOT EXISTS pgvector, para ele poder ter essa extensão ativa do vetor, e crio a minha tabela aqui. id, prompt version, rules version, module capability, input text, normalized, o response que a gente tem, e o vetor embedado aqui. Por isso que ele está aqui do tipo vector.

**[04:01]** E também ele cria um índice aqui para a gente. Perceba, pessoal, eu estou fazendo isso manual, porque a ideia aqui é mostrar... essa parte em relação a quando os dados são vetorizados e etc. O meu grande questão aqui não está em fazer tudo automático, está em fazer isso de forma manual para você entender que o dado que a gente vai colocar, ele está entrando no banco de dados num formato vetorizado aqui para mim. Então, quando eu dou aqui para a gente o insert semantic cache, o que ele está fazendo? Eu estou dando o insert no meu Postgres com SQL puro aqui para mim. E se você olhar aqui, eu tenho um pgvector que basicamente ele só está preparando o meu campo aqui para ele conseguir grudar os dados do meu vetor aqui.

**[04:47]** Na realidade ele está formatando simplesmente a entrada. Beleza? E então, aqui ele está inserindo essa versão. Então, quando eu chegar aqui no meu main.py, eu tenho o semantic cache items. Então, esse cara aqui, eu consigo fazer essa inserção. Então, vamos fazer o teste e rodar. Somente para você saber, eu estou utilizando o Docker Compose, tá? Então, eu dei um docker-compose up -d e ele subiu o Postgres aqui para mim, somente para você utilizar. Eu tenho ele aqui para você baixar depois. Tudo isso aí fica disponível para você. Beleza? Então, eu vou dar aqui um Python. Aqui, main.py. Subiu a minha aplicação. Eu vou ver o meu arquivo de teste aqui.

**[05:35]** E agora, eu quero chamar o meu camarada do Semantic Cache Items. Então, o texto que eu vou entrar é como eu cancelo a minha assinatura. E a resposta... que eu já estou esperando, ou seja, eu estou simulando como se eu tivesse chamado a IA, categoria cancellation, confidence 0.92, reason, usuário quer cancelar assinatura. Ou seja, esse cara aqui, eu já estou simulando como se ele tivesse feito a chamada para a IA e já está retornando esse resultado aqui para ele transformar tudo isso em vetor. Então eu vou dar um send request aqui para a gente. E espera um pouquinho, porque ele deu um timeout aqui, falou que... Ele não conseguiu chamar a minha aplicação.

**[06:26]** Acho que o meu Postgres não estava no ar ainda direito. Deixa eu rodar. Agora sim foi aqui. Porque ele iniciou o banco de dados aqui para a gente com o pgVector. Agora deixa eu dar um sendRequest aqui para a gente. E prontinho. Então, se a gente olhar aqui, o cache semântico criado. Então, eu tenho o ID no nosso banco de dados, o input, o normalize de texto, o tamanho da dimensão e se ele foi criado igual a true. E aqui, eu tenho esse registro lá para mim. Então, eu tenho o ID, o prompt, as rules, o model, o normalized text, o embedding, aqui o preview que eu tenho e a minha response aqui. Então, esse endpoint agora, no final das contas, o que ele está fazendo?

**[07:13]** Ele está criando esses itens no meu banco de dados. Ou seja... Isso aí já facilita bastante a minha vida, porque em seguida a gente vai começar a perceber como que, utilizando essas informações, eu consigo fazer uma busca para ver quais vetores estão próximos ou na mesma direção, para que a gente consiga entender todo esse processo de verificação com similaridade. Então, essa é a ideia. Então, nesse caso aqui, a gente inseriu... o item aqui no banco de dados. A gente não fez busca, nada disso por enquanto, que a gente foi simplesmente subir o banco de dados e fazer a inserção. Aí, no próximo vídeo, a gente vai seguir um pontinho de cada vez.

**[08:00]** Então, primeiro a gente aprendeu a criar um embedding, agora a gente aprendeu a inserir um embedding no banco de dados com Postgres com PG Vector, e depois a gente vai para o próximo passo.

---

← [Cache semântico não é RAG](../m05-cache/fc11-m05-a13-cache-semantico-nao-e-rag.md) · [Buscando respostas parecidas com pgvector](../m05-cache/fc11-m05-a15-buscando-respostas-parecidas-com-pgvector.md) →
