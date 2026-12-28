---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 11
titulo: "Pipeline de ingestão inicial"
duracao: "06:17"
status: transcrita
conteudo_id: 18412
video_id: "e7abffb6-07b4-4bf4-8d22-cdf5c6a157e5"
temas: []
---

# Pipeline de ingestão inicial

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Arquitetura do RAG - ingestão, índice, retrieval e geração](../m06-rag/fc11-m06-a10-arquitetura-do-rag-ingestao-indice-retrieval-e.md) · [Chunking, metadados e versionamento](../m06-rag/fc11-m06-a12-chunking-metadados-e-versionamento.md) →

## Transcrição

**[00:01]** Bom pessoal, agora a gente está numa parte que é importante, que é a parte do ingeste que eu falei para vocês. Por enquanto a gente não está gravando ali nada em banco de dados ou coisa desse tipo. Mas aqui eu quero trazer algumas coisas que são muito importantes, que mudam o jogo completamente. quando você vai trabalhar com reggae. E é aí que eu acho que a maioria das pessoas acabam errando e simplesmente tendo um resultado muito ruim. Muita gente fala que fazer reggae é fácil, mas no final das contas, o que normalmente eu digo, fazer um reggae é fácil, agora fazer o resultado do reggae sair do jeito que você quer. da forma como você quer, com as informações corretas, é muito difícil, tá? De forma geral.

**[00:47]** A gente não pode necessariamente gerar uma simplificação disso e falar que tudo é simples. Não é. Fazer o resultado sair do jeito que você quer é mais difícil do que parece. Uma das coisas que vão ajudar muito, muito mesmo você conseguir fazer isso, é organizar os seus metadados. Então, se você olhar aqui nesse arquivo, eu tenho aqui Required Metadata. O que aqui, no final das contas, eu tenho? No meu banco de dados, vamos imaginar que tudo isso aqui vão ser colunas do meu banco de dados. Ou seja, cada dado, cada metadado, basicamente, o que vai me ajudar? Se eu fizer uma pergunta específica sobre tal assunto, ao invés de eu buscar o banco de dados inteiro, eu posso pedir para ele fazer where, assunto é product, tá? Where não sei o que é isso.

**[01:35]** Ou eu quero ver somente documento com status publicado. Ou eu só posso mostrar para aquele tipo de chat, para aquele agente, documento que a visibilidade esteja para o usuário final e não para um usuário admin. Ou para determinado tenant, imagina que eu tenho, sei lá, um SaaS, uma aplicação multi -tenant, multi -usuário, etc., multi -empresa, eu posso ter aqui o tenant ID, por exemplo. Ou seja, sempre quando você for fazer qualquer coisa de RAG e nesse estágio de ingestão, toma muito cuidado. Realmente pense muito, mas muito mesmo quais são os metadados que você vai querer. Como que você pode categorizar isso? Porque quanto mais você consegue categorizar e organizar, melhor é a forma que você tem para filtrar a informação, para trazer os documentos e fazer a busca somente naqueles documentos que fazem sentido.

**[02:31]** Para você não fazer, vamos dizer, um select asterisco. Então, você vai ter vários URs para ajudar você no meio do caminho. Então, por isso que eu estou pegando bem forte nessa parte do metadados. Eu digo isso porque eu já caí muito nessa pegadinha de não estruturar direito. E quando eu fui ver, eu estava fazendo consulta demais, trazendo dados errados, dados que não precisavam vir e etc. E aqui, basicamente, tem uma função ali de Part Document. Por quê? Porque eu estou usando o YAML. Então, basicamente, O que ele está fazendo é, ele pega, sei lá, billing aqui. Ele tem que processar isso aqui como um YAML. Então, basicamente, eu estou pegando os tracinhos do YAML aqui e tratando essa informação para ele conseguir parsear o documento e pegar os índices que eu estou precisando.

**[03:16]** Então, aqui ele consegue trazer aqui para mim. E aqui eu tenho o caminho, o nome do arquivo, os metadados, o conteúdo e o tamanho do conteúdo. E aí, finalmente, eu tenho uma função de Load Documents. E aí, no final das contas, o que ele vai fazer? Ele vai buscar dentro do diretório todos os arquivos Markdown, vai fazer um parse e retornar ali para a gente. E no final das contas, eu tenho o meu print summary que ele vai pegar ali e resumir tudo o que aconteceu ali de todos os documentos. E depois disso, no meu método, na minha função main, é somente a execução que eu vou dar o print summary aqui para a gente. Então, se eu chegar agora aqui, vamos sair desse cara e vou entrar no ingest, Vamos lá, ingest aqui para mim.

**[04:05]** O que vai acontecer se a gente olhar nesse momento? Ele vai mostrar que eu tenho aqui esses documentos carregados. Eu tenho o billing policy, que é o título, o tenant FCAI, o product FCAI Cloud, o plano são todos. O tipo é policy, a versão, se está publicado, o tamanho do conteúdo, a quantidade de caracteres que eu tenho em cada um desses conteúdos aqui para mim. Então, basicamente, o que eu fiz agora foi carregar e conseguir separar esses documentos, tanto pelo seu conteúdo, mas principalmente aqui com os seus metadados. Então, entenda, se você tiver que tirar algo bem importante dessa aula é... Tome cuidado com os metadados, tá? Os metadados são os pontos super importantes. Somente para você ficar ligado, por exemplo, é muito comum, às vezes, nos metadados, ter também um source.

**[04:58]** Por exemplo, ah, esse documento veio do site, esse documento veio do Google Docs, esse documento veio de um PDF, esse documento veio dali, esse documento veio dali, entendeu? Então, é muito importante também você saber o tipo de documento, principalmente se você está trabalhando numa empresa que pega os documentos de diversos lugares. Então, tente trazer... essas informações. Quando você trabalha, inclusive, com Langchain ou Frameworks ou coisas desse tipo, às vezes você tem plugins de, sei lá, importar PDF, e ele já traz ali os metadados daquele PDF para ajudar a complementar coisas. Mas tome cuidado, porque às vezes vem lixo demais que você não precisa, e às vezes tem alguma informação que realmente é útil. Então, revise todos os metadados, porque um documento, um arquivo, sei lá, doc, Tem metadados que podem ser úteis, mas não necessariamente ele vai ter todos os metadados que um PDF tem ou que um Markdown tem.

**[05:55]** Então, você tem que realmente entender o negócio, você tem que entender as regras de negócio, você tem que entender realmente o que vai ser buscado para Saber o que vai entrar ou não nos metadados. Porque nem todos os documentos, nem todas as linhas do banco de dados, necessariamente vão ter todos os metadados preenchidos. Então, toma muito cuidado com isso aí. Vamos seguindo, galera.

---

← [Arquitetura do RAG - ingestão, índice, retrieval e geração](../m06-rag/fc11-m06-a10-arquitetura-do-rag-ingestao-indice-retrieval-e.md) · [Chunking, metadados e versionamento](../m06-rag/fc11-m06-a12-chunking-metadados-e-versionamento.md) →
