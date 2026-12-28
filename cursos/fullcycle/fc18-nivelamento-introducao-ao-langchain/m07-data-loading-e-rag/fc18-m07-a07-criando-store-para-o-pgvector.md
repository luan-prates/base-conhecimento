---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Data loading e RAG"
aula: 7
titulo: "Criando Store para o PGVector"
duracao: "04:23"
status: transcrita
conteudo_id: 16552
video_id: "afe86947-2080-4962-8ca4-e53987175553"
temas: []
---

# Criando Store para o PGVector

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Data loading e RAG](fc18-m07-data-loading-e-rag.md)

← [Enriquecendo documentos](../m07-data-loading-e-rag/fc18-m07-a06-enriquecendo-documentos.md) · [Fazendo a ingestão dos documentos](../m07-data-loading-e-rag/fc18-m07-a08-fazendo-a-ingestao-dos-documentos.md) →

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior aqui, a gente fez o enriquecimento dos nossos documentos. Agora, eu tenho aqui um monte de documento, aqui nessa minha variável, prontinhos, no formato que eu quero, com o conteúdo da página e com os metadados que eu preciso. Agora, o que eu vou fazer? Eu vou gerar um índice um ID para cada documento que eu quiser. Eu poderia deixar o banco de dados fazer isso automaticamente, mas eu prefiro sempre gerar os meus índices, principalmente porque, às vezes, nos índices eu posso colocar qual é o tipo de documento, qual é a fonte desse documento, qual é a página desse documento, para ficar um pouco mais fácil na hora que eu vou fazer busca e retornar os resultados, na hora que eu vou fazer filtros, fica mais fácil de entender, tá? Mas, no nosso caso aqui, eu vou apenas tirar uma lista de IDs, que no final das contas é... deixa eu colocar...

**[01:00]** doc-i, ou seja, o nome do nosso índice vai ser doc-pg, ou seja, o id desse documento enriquecido. Basicamente é isso que vai acontecer. E daí eu vou fazer um for i in range de LEM enriquecido. Então, basicamente, ele está pegando a quantidade de registros que tem de documentos enriquecidos, e eu criei, no final das contas, uma lista aqui de IDs nesse formato, até a quantidade de documentos que eu tenho. Então, eu fiz uma geração de IDs aqui para mim. E agora, a parada começa a ficar legal, porque eu vou fazer o seguinte, agora eu vou criar Embeddings é igual a OpenAI Embeddings. Mas, nesse OpenAI Embeddings, eu vou carregar qual modelo. Então, eu vou colocar model é igual a os.getEnv. E eu vou colocar aqui o OpenAI Model, que foi o que eu coloquei na minha variável de ambiente. E se ele não encontrar, na realidade ele vai dar erro, caso ele não encontrasse, ele vai pegar um modelo padrão ali, que é o TextEmbedding3Small. Ele tem o large, esse modelo da OpenAI, quanto maior a quantidade, o tamanho do vetor, mais nuances ele consegue pegar, mais caro, mais memória, mais processamento. Small, normalmente, para a gente, nesse caso aqui, está mais do que o suficiente.

**[02:40]** E agora, o que eu vou fazer? Eu vou fazer a inserção desses dados no banco de dados usando o pgVector da LangChain, que vai fazer as coisas automaticamente para mim. Automaticamente. Então, é mais simples do que parece para a gente fazer o armazenamento. Então, eu vou colocar assim, store é igual a pgVector aqui para mim, Aí, aqui dentro, eu vou colocar embeddings e eu vou passar esse cara aqui para mim, da OpenAI. Eu vou passar o collection name. E o meu collection name vai ser a minha variável de ambiente aqui. Vou colocar connection, que é o pgVectorURL.

**[03:35]** E eu vou falar para ele usar JSONB, Binary JSON, para fazer o armazenamento. Então, eu vou colocar use JSONB igual a true aqui para mim. Beleza? E agora, como é que eu faço para gravar os dados no banco? store.adddocuments, passo a lista dos documentos enriquecidos e passo os IDs que eu vou usar para cada um desses documentos. E aí, em tese, eu já tenho tudo aqui funcionando aqui para mim, tá? No próximo vídeo, a gente executa isso aqui, vê se tem algum erro, e a gente acessa o banco de dados e vê se deu tudo certo. Fechou? Então, vamos nessa!

---

← [Enriquecendo documentos](../m07-data-loading-e-rag/fc18-m07-a06-enriquecendo-documentos.md) · [Fazendo a ingestão dos documentos](../m07-data-loading-e-rag/fc18-m07-a08-fazendo-a-ingestao-dos-documentos.md) →
