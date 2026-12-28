---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Data loading e RAG"
aula: 9
titulo: "Fazendo busca vetorial"
duracao: "09:26"
status: transcrita
conteudo_id: 16554
video_id: "c84e6a9a-393c-4a39-8f49-25511c6b22c2"
temas: []
---

# Fazendo busca vetorial

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Data loading e RAG](fc18-m07-data-loading-e-rag.md)

← [Fazendo a ingestão dos documentos](../m07-data-loading-e-rag/fc18-m07-a08-fazendo-a-ingestao-dos-documentos.md)

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior, a gente conseguiu com sucesso guardar os dados no banco de dados. Agora, a gente vai fazer outra coisa. A gente vai fazer a busca desses documentos no banco de dados. Então, eu vou colocar um documento chamado search vector.py aqui para mim e vamos começar a criar esse cara aqui para a gente. Bom, pontos importantes que eu sei que a gente vai precisar são Importar sistema operacional, .env, OpenAI Embeddings, porque a gente vai ter que transformar a nossa pergunta em embedding. Vou pegar aqui a nossa verificação para a nossa variável de ambiente. Aqui para mim. Beleza? E agora eu vou fazer a minha query, que eu vou fazer a pergunta no banco de dados. Então, eu vou colocar assim, query, eu vou colocar assim, tell me, More about the GPT-5 thinking, evaluation, and performance results comparing to GPT-4. Então, query é igual a esse cara aqui.

**[01:26]** Beleza? Ou seja, escrevi alguma coisa aqui e essa vai ser a minha pergunta que eu vou mandar pra onde? Eu não vou mandar isso pra IA, galera, só pra vocês entenderem. Eu vou fazer o embedding disso. e vou fazer a busca no Postgres que eu tenho para ver quais documentos prováveis que podem ter similaridade com essa pergunta que eu acabei de fazer. É basicamente isso que eu vou fazer agora. Então, basicamente, eu vou precisar de embeddings. Cadê aqui onde eu copiei, só para a gente não errar. Então, eu tenho esse cara aqui. Beleza? Igual que a gente fez no anterior. E agora, eu tenho que ter configurado o meu Store, mesmo esquema que a gente fez no outro. Então, para a gente não ficar passando perrengue, eu vou copiar o meu Store aqui também. Beleza? E agora, eu vou fazer uma busca. Eu vou colocar Results.

**[02:30]** é igual a store, aí tem várias formas de fazer busca, tá? Tem store, busca por similaridade, e tem busca por similaridade e score, com score, que ele vai trazer o score aquele resultado, ou seja, quanto maior o score, mais a chance daquele resultado ter muito a ver com o termo que você está buscando no banco, tá? Por isso que IA é complexo, porque a gente trabalha com probabilidades, a gente não trabalha ali com coisas tão exatas, né? Então, ele traz um score para a gente. Então, eu vou falar o seguinte, eu vou chamar de similar ret, mas eu vou querer com score, with score. E aí eu vou colocar minha query, eu vou colocar a quantidade de documentos que ele quer ou que ele traga. Vou pedir pra ele trazer 10 documentos aqui pra mim. Ou seja, ele vai pegar os 10 documentos que ele acha. Pra gente conseguir ver melhor isso aqui, eu vou fazer o seguinte, eu vou fazer um for i onde eu tenho o documento e o score que vem nesse documento, que vai ser enumerate dos meus resultados, e ele vai começar a partir do 1, só para ficar com aquele parado de 0. Bom, só para vocês entenderem, eu estou fazendo um loop nesses meus resultados, onde eu estou decompondo o documento e o score aqui para mim, basicamente é isso.

**[04:08]** Agora eu vou dar um print e esse print eu vou colocar tipo 50 para ele fazer os tracinhos, aí eu vou colocar um print document, mas é melhor eu colocar o seguinte, resultado de i e aqui do lado eu vou colocar o score do cara aqui para mim. Beleza? E depois do score do cara, eu vou simplesmente colocar mais essa separação. Depois eu vou dar um print, dar um barra N para ele pular a linha, o texto que ele viu do documento. Depois disso, eu vou colocar o print doc.page content que ele retornou para mim, mas eu vou dar um strip no final para ele não trazer as coisas. Então, vamos lá. E agora, depois disso, eu quero imprimir também os metadados. Então, eu tenho os metadados, e aí eu vou fazer um for, Deixe-me ver se ele não está me entendendo ao erro. Então, K, V, dentro dos metadados dos itens. Então, eu tenho o key e o value dos metadados. Então, eu vou dar um print. Key e value dos meus metadados. E depois disso, simplesmente... Está bom aqui para mim. Eu acho que está de boas. Será que vai funcionar? Bom, pelo menos demos uma formatação, pelo menos para trazer uma ideia um pouco melhor aqui para a gente.

**[05:58]** Então, agora eu vou dar um python, vou dar um 4searchVector aqui pra mim. E vamos ver o que ele trouxe. Opa! Trouxe aqui pra gente. Fiquei feliz, galera. Acertamos de primeira. Não tamamos coro igual da última vez. E ele trouxe bastante dados aqui pra gente. Eu vou fazer o seguinte, galera. Ao invés de trazer 10, eu vou trazer 3, tá? Pra gente não ficar morrendo com um monte de quantidade de dados aqui pra mim. Beleza! Então, olha só, galera... Um resultado com score 0.37, é um score bem sem vergonha, onde o texto foi aqui que ele buscou, ou seja, foi esse texto que ele achou no banco de dados aqui para a gente. É basicamente isso que ele encontrou no banco de dados, onde tem o vetor desse conteúdo aqui que a gente buscou. Então, a gente buscou no vetor, e o vetor que a gente buscou tinha esse conteúdo em texto aqui para a gente. Metadados.

**[07:00]** Basicamente, página 26, porque ele separa, o source, o conteúdo, o endereço de onde estava esse documento, o criador, MODDATE, TRAPPED, PRODUCER, PAGE LABEL, TOTAL PAGES, CREATION DATE aqui pra gente, FULL BANNER. Então, cara, perceba, são dados que vêm ali do PDF, da exportação do PDF e ainda dados que o próprio lang chain acaba colocando pra facilitar a nossa vida na hora que a gente faz o split do documento aqui pra gente. Então, no final das contas, galera, é assim que a gente faz uma busca vetorial. Com o resultado dessa busca, eu posso...

**[07:49]** concatenar, eu posso fazer um re-rank, ou seja, eu posso pedir para a IA pegar esses conteúdos e ordenar esses conteúdos de acordo que faça mais sentido com a pergunta inicial colocada. Entendeu? E daí, nesse momento do re-rank, ele ordena isso aí para mim. Então, tem diversos mecanismos porque, a partir dessa busca agora, eu posso fazer aquilo que eu falei, colocar isso dentro de um prompt e pedir para o IA responder baseado nesse contexto que eu trouxe ali para ela. Então, com isso, galera, eu acho que a gente termina uma parte bem importante aqui para que você consiga realmente ter essa base do lang chain desde os fundamentos, das coisas básicas, mas também até a gente carregar dados, fazer buscas nos bancos de dados, que são recursos bem comuns na hora que a gente está trabalhando com banco de dados, a gente está trabalhando com IA e etc. Eu acredito que se você pegar e juntar todos esses conceitos que a gente acabou colocando, Claramente, você consegue criar um agente que consegue guardar o histórico de memória desse agente, que você consegue, de acordo com uma pergunta que for feita, é consulta o banco de dados e traz esse resultado, porque você consegue adicionar isso no prompt, porque a gente aprendeu a trabalhar com prompt template. Então, eu acredito que tem bastante conteúdo bem útil para você também aí que está começando com lang chain. Fechou?

---

← [Fazendo a ingestão dos documentos](../m07-data-loading-e-rag/fc18-m07-a08-fazendo-a-ingestao-dos-documentos.md)
