---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Data loading e RAG"
aula: 5
titulo: "Iniciando com PgVector"
duracao: "06:55"
status: transcrita
conteudo_id: 16550
video_id: "95766c34-98a4-46f9-b071-679906507dd4"
temas: []
---

# Iniciando com PgVector

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Data loading e RAG](fc18-m07-data-loading-e-rag.md)

← [Carregamento de PDF](../m07-data-loading-e-rag/fc18-m07-a04-carregamento-de-pdf.md) · [Enriquecendo documentos](../m07-data-loading-e-rag/fc18-m07-a06-enriquecendo-documentos.md) →

## Transcrição

**[00:01]** Bom, pessoal, agora chegou uma grande hora aqui pra gente, tá? O que a gente vai fazer, pessoal? Nós vamos fazer a ingestão daquele PDF com os pedacinhos dele dentro de um banco de dados, mas a gente vai fazer, vamos dizer assim, a vetorização. A gente vai gerar os embeddings desse cara. E, para isso, a gente precisa trabalhar com um banco de dados. Somente para vocês saberem, existem muitos bancos de dados vetoriais de mercado. Bancos de dados bem famosos, Pinecone, Weave8, tem Fuzz, e tem, obviamente, o PgVector. O que é PgVector na realidade, pessoal?

**[00:47]** PgVector é uma extensão do PostgreSQL. Então, muitas vezes, você já tem o PostgreSQL rodando na sua empresa e você quer fazer a vetorização de documentos e usar esse mesmo banco de dados com o IA. Então, isso acabou se tornando uma forma bem, como eu posso dizer, tentadora. Porque eu mantenho e não mudo nada na minha infraestrutura, não preciso adicionar um outro banco de dados no meio dessa história. Qual que é a grande questão? Normalmente, bancos de dados, por exemplo, como o Pinecone e etc., Eles são bancos de dados focados para trabalhar com vetores. Então, em tese, vamos dizer assim, esses bancos de dados conseguem performar melhor quando nós estamos falando em milhões e mais de milhões de vetores. Então, existem diversos estudos. Por outro lado, pelas últimas pesquisas que eu fiz, a UPG Vector conseguiu ter uma grande melhoria, tá? E eu posso dizer para você que, dependendo da situação, ele vai ser mais do que o suficiente para você conseguir trabalhar, tá? Qual que é o grande, entre aspas, problema de você trabalhar com o PostgreSQL para trabalhar dessa forma, né? É que você tem que manjar de gerenciamento de banco de dados, entendeu?

**[02:15]** Para trabalhar, por exemplo, com o Postgres em alta escala, em momentos você pode precisar fazer sharding e coisas desse tipo, você vai ter que trabalhar com sites, você tem que trabalhar de formas diferentes, como a gente não tem esse tipo de problema, por exemplo, se você for trabalhar com o Pinecone, porque é um sistema totalmente autogerenciável, tá? Então, você não se preocupa com isso. Agora, é aquela história de trade-off. Muitas vezes, para mim, sai mais barato trabalhar com PostgreSQL, desde que eu manje bem de PostgreSQL, para eu conseguir fazer esse cara escalar, porque se você fazer o PostgreSQL escalar, a forma mais fácil é escalar verticalmente, e daí você vai gastar uma tonelada de memória também. Então, assim, pessoal, a minha questão aqui não está em arquitetura de banco de dados, mas mostrando para você que existem diversas alternativas. Nenhuma das alternativas necessariamente é a mais correta. Depende do seu contexto, depende da quantidade de dados, depende da sua infraestrutura, depende do seu orçamento, depende do que os seus desenvolvedores manjam e não manjam. Então, eu não quero aqui, na realidade, levantar opções para vocês falando o que é melhor que o outro. Por exemplo, se você for no Vertex da Google, cara, tem os bancos de dados da Google, são fantásticos, entendeu? Então, a minha questão aqui não é levantar bandeira para banco de dados.

**[03:41]** Por outro lado, o que acontece? PostgreSQL é algo bem simples para você ter na sua máquina, instalando. Provavelmente, se você é desenvolvedor, você usa PostgreSQL no dia a dia, de alguma forma, e a gente consegue trabalhar com PostgreSQL, com Docker, facilmente. Então, o que eu fiz? Somente para facilitar a nossa vida. Eu tenho um Docker Compose aqui. Esse Docker Compose, o que ele tem no final das contas? Ele já tem o PostgreSQL com a extensão instalada do PgVector, para que você não tenha trabalho. Então, ele vai gerar um container name chamado PostgresReg, ele vai ter o username, password, o banco de dados que ele vai criar vai ser o reg, vai mapear minhas portas, vai guardar isso no meu volume, vai fazer um health check e eu criei aqui também um bootstrap, um container que ele vai subir e executar um comando. Qual o comando que ele vai executar aqui?

**[04:32]** criar a extensão Vector no PostgreSQL, caso ela não exista, apenas por precaução. Então, ele espera o serviço do PostgreSQL ficar healthy. Uma vez que ele ficar healthy, ele vai fazer essa execução aqui para garantir que a gente vai estar rodando com a parte do pgVector ativa ali no nosso banco de dados. Então, é basicamente essa pegada. Então, se você tem Docker, e eu recomendo que você tenha Docker, Você vai dar um docker compose app-d e ele vai subir aí o seu banco de dados, né? E a gente vai aguardar agora esse cara subir. Então, o primeiro passo que a gente vai fazer agora aqui é iniciar com a parte de banco de dados. Segundo ponto, somente para você lembrar, Estou adicionando mais três variáveis de ambiente. OpenAI model, aqui que estou trabalhando, que vai utilizar o modelo de embedding para ele fazer a transformação dos dados vetoriais no padrão desse modelo de embedding da OpenAI. Ele tem o small, ele tem o large, Cada provider tem o seu modelo de embedding, então é importante que você entenda aqui essas opções. E aqui, basicamente, eu tenho a string de conexão com o banco de dados. Perceba que eu estou trabalhando aqui no local host como docker, host.docker.internal, para que...

**[06:02]** ele consiga se comunicar com a minha máquina, mas como eu mapeei as portas, também o localhost ia dar bom aqui também. Não tem muita pegadinha aqui também. E aqui, pgVectorCollection, você vai perceber que para cada... ver se você faz a ingestão de documentos ou busca, o LangChain vai criar duas tabelas, uma tabela de collections para você saber a coleção de documentos que você tem. Então, eu posso separar essas coleções pelo nome que eu quiser dessas coleções e ele vai ter meio que uma chave estrangeira na tabela de documentos falando de qual collection ele faz parte, o collection ID ali para a gente. Então, é basicamente essa pegada aqui, não tem muito segredo aqui para a gente trabalhar.

**[06:48]** E no próximo vídeo a gente começa agora a codificar. Fechou? Então vamos nessa!

---

← [Carregamento de PDF](../m07-data-loading-e-rag/fc18-m07-a04-carregamento-de-pdf.md) · [Enriquecendo documentos](../m07-data-loading-e-rag/fc18-m07-a06-enriquecendo-documentos.md) →
