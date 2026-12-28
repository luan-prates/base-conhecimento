---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 21
titulo: "Melhorando uma busca ruim"
duracao: "08:02"
status: transcrita
conteudo_id: 18441
video_id: "64690b23-5ba1-401d-a7ad-fb1946908957"
temas: []
---

# Melhorando uma busca ruim

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Por que RAG simples falha](../m06-rag/fc11-m06-a20-por-que-rag-simples-falha.md) · [Intenção da pergunta antes do retrieval](../m06-rag/fc11-m06-a22-intencao-da-pergunta-antes-do-retrieval.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora eu quero também trazer para vocês coisas que podem ser sutis, mas que vão fazer diferença radical, muito forte na hora de você trazer o contexto ali para ser enviado para o modelo. Principalmente em relação ao header e os metadados. Por que eu estou dizendo isso? Antigamente, o que a gente estava fazendo? A gente tinha a nossa coluna dos metadados e a gente deixava elas para a gente filtrar. Mas, de forma geral, a gente não estava colocando isso dentro do conteúdo em si, tá? E eu quero fazer aqui para você uma demonstração de antes e depois para que você consiga entender, tá? Então, aqui no meu ingest, se você olhar, eu fiz uma mudança nesse cara no final das contas. O que eu fiz?

**[00:46]** Eu adicionei um parâmetro, tá? Que chama no context header, tá? O que isso significa, esse parâmetro no context header? ele vai apenas colocar o conteúdo, mas não colocar o header com aquelas informações de contexto de onde ele vem. Ou seja, o conteúdo vai ser passado, mas ele não vai necessariamente trazer os pontos que podem ser relevantes para a gente trabalhar, que é basicamente aqui. Ele vai carregar os documentos e ele vai ativar ou não se ele vai trazer o header, aqueles headers dentro dos documentos para a gente fazer a busca vetorial para ver o tipo de resultado. Então, o que eu vou fazer aqui? Eu vou rodar primeiro, eu vou reindexar, olha só, eu vou dar um Python, python -m app.ingest, eu vou fazer a ingestão de novo, e eu vou colocar no --context --header aqui para mim.

**[01:49]** E aqui, ele fez a ingestão ali para mim. Agora, eu vou rodar um Python, "-m", app.index, aqui para mim, e ele está fazendo a indexação agora aqui para mim. Primeiro ele gerou o JSON, agora ele indexou. E agora, eu vou dar um Python, "-m", app.retrieve, e aqui eu vou colocar, sei lá, assim, quais são... os limites do plano Pro, certo? E eu vou colocar aqui, ó, menos --top-key, é 3. Olha só o que a gente recebeu agora aqui, ó.

**[02:41]** Vamos lá. Então eu recebi aqui do Billing, olha só, nos planos Pro, Enterprise, o volume de gestão, que ultrapassar o limite do plano é cobrado. Ele trouxe aqui, né, o Chunk ID, Source, Title e etc. e o preview aqui para a gente. E a gente tem esses scores aqui. Então, isso aí é a forma como a gente estava fazendo, vamos dizer, antes. Ou seja, onde nós tivemos somente esse tipo de informação. Então, aqui a gente tem esse tipo de resultado. Beleza? Então, essa foi a nossa query, o TopKey, sem filtros, e eu tive o total... de resultados que eu coloquei. Agora, o que eu vou fazer?

**[03:28]** Eu vou colocar com o ingest, trazendo os cabeçalhos. Mas, antes de eu colocar, eu quero que fique bem claro aqui para você. É questão de pensar em contexto. Vamos, inclusive, entender o conteúdo, porque agora não tem como não entender o conteúdo das nossas políticas comerciais, etc. Se você perceber, eu perguntei quais são os limites do plano Pró. Se você olhar no resultado, ele está trazendo aqui para mim coisas de cobrança. Se você perceber, nos planos Pró e Enterprise, o volume de ingestão que ultrapassar o limite do plano é cobrado, como consumo excedente e etc. Então, perceba esse tipo de pergunta.

**[04:22]** Ok? Então, aqui, no final das contas, ele está trazendo muita coisa referente à cota de utilização de cobrança em relação ao nosso plano. Outra coisa, ó, cálculo fictício. Outra coisa, tudo de cobrança, forma de cartão de crédito, recorrente e tudo mais. Então, a gente tem que pensar no REG agora com qualidade de conteúdo. Então, o que eu vou fazer agora? Eu vou rodar de novo o esquema do ingest, tá? Mas agora, o que eu vou fazer? Eu vou rodar aqui de novo o ingest com os headers. Então, ele gerou esses caras. Agora, eu tenho que fazer o índice para ele indexar de novo. E agora, eu vou fazer de novo a mesma pergunta que eu fiz antes.

**[05:13]** Quais são os limites do plano PRO? E agora, olha só a diferença da resposta. Olha só. Plano, Enterprise, diferença em relação aos planos Starter e Pró. Agora aqui, se você perceber, eu já tenho uma tabela de planos, falando o que tem em cada plano. Outra coisa, plano Enterprise, documento, o plano traz essas informações. Outra coisa no plano. Tem esses tipos de benefício em relação aqui. Mas o ponto principal aqui, na realidade, principalmente em relação à parte de plano, é o quê? É que, de uma forma ou de outra, principalmente nessa resposta, que seria um candidato bom de usar, porque quase tudo que a gente tem é do plano Enterprise, mas a gente tem uma tabela que tem um plano Pró. Então, nesse aspecto, o que acontece? Ele conseguiu trazer...

**[06:14]** Mesmo trazendo coisas em relação ao plano Enterprise, ele conseguiu achar aqui para mim uma tabela onde eu tenho informações também do plano Pró. E ele não ficou focando na parte de cobrança como ele ficou. Então, você consegue perceber que mudou radicalmente a resposta simplesmente pelo fato de eu adicionar ou não adicionar os headers. Então, perceba que quanto mais contexto você traz... mais acertado pode ser o resultado. Então, muitas vezes você pode considerar também trazer esses headers dentro do conteúdo do documento. Na prática, uma coisa que não sei se você percebeu, antes a gente estava trazendo o header colocando apenas no prompt.

**[07:02]** Agora, a busca semântica também é feita... batendo nesses headers. Ela não é só usada mais como filtro. Mas, novamente, fazer isso também vai trazer mais, Vai colocar mais dados dentro daquele chunk. Mas, por outro lado, esses dados vão poder ajudar a gente também no meio de toda essa história. Então, isso aí ajuda bastante a gente a conseguir... a deixar as respostas melhores. Então, novamente, são coisas que parecem bobas, mas elas são sutis, mas essas sutilezas fazem com que a resposta seja diferente. Novamente, aqui a questão de reg não é, não está em fazer o programa funcionar, está em trazer a resposta correta aqui para a gente.

**[07:55]** Fechou? Então, era isso aí que eu queria passar. Agora com headers dentro da nossa resposta.

---

← [Por que RAG simples falha](../m06-rag/fc11-m06-a20-por-que-rag-simples-falha.md) · [Intenção da pergunta antes do retrieval](../m06-rag/fc11-m06-a22-intencao-da-pergunta-antes-do-retrieval.md) →
