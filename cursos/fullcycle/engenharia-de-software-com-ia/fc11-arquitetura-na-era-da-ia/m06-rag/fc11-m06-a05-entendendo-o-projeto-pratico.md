---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 5
titulo: "Entendendo o Projeto Prático"
duracao: "05:25"
status: transcrita
conteudo_id: 18406
video_id: "09db4302-8f79-4e95-98c6-11cac2b6636d"
temas: []
---

# Entendendo o Projeto Prático

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [RAG vs outras estratégias arquiteturais](../m06-rag/fc11-m06-a04-rag-vs-outras-estrategias-arquiteturais.md) · [Estrutura dos arquivos iniciais](../m06-rag/fc11-m06-a06-estrutura-dos-arquivos-iniciais.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente comparou o RAG com outras estratégias como Long Context, Cache, SQL, API, Tool Calling e Fine Tuning. A ideia foi mostrar que RAG não é uma resposta automática para qualquer problema com IA. Ela faz sentido quando a aplicação precisa recuperar conhecimento externo, normalmente textual, e entregar esse contexto para o modelo responder melhor. Agora a gente vai apresentar o projeto prático que vai guiar esse capítulo. A gente vai construir um Knowledge Chat, ou seja, um chat que responde perguntas em uma base inteira de documentos. A ideia é simular um cenário bem comum em aplicações reais. A empresa tem documentos internos, políticas, regras, fax, documentação de produtos, informações de suporte, regras comerciais, e quer que o usuário consiga fazer perguntas em linguagem natural. Então, o usuário pode perguntar algo como...

**[00:57]** Qual é o prazo de reembolso para os alunos do plano Enterprise? Só que a aplicação não vai simplesmente mandar essa pergunta para o modelo e esperar ele responder com conhecimento geral. Ela vai primeiro buscar nos documentos internos quais trechos são relevantes para essa pergunta. Depois vai montar o contexto com esses trechos. Só então vai gerar uma resposta através do modelo. O resultado final que a gente quer é uma resposta mais ou menos assim. O prazo de reembolso para o plano Enterprise é de tantos dias de acordo com a política interna de reembolso. E junto com isso, a aplicação também pode mostrar a fonte usada. Por exemplo, o documento, a sessão e a versão daquela política. Isso é importante porque a gente não quer apenas uma resposta bonita.

**[01:44]** A gente quer uma resposta rastreável. O usuário, o desenvolvedor ou o time responsável precisa conseguir entender de onde aquela resposta veio. A base de dados do nosso projeto vai começar de forma simples. A gente vai usar documentos em Markdown. Não vamos começar com PDF, Crawler, Google Drive, Notion, Confluence ou qualquer integração mais pesada. Tudo isso existe no mundo real, mas se a gente começar por aí, a aula vai virar muito mais uma aula de extração de documentos e integração com ferramentas. O nosso foco agora aqui é a arquitetura de RAG. Então, vamos trabalhar com uma pasta de documentos internos. Por exemplo, uma política de reembolso, um SLA de suporte, acesso ao curso, plano Enterprise, certificado, pagamento e fax de produto.

**[02:34]** Cada arquivo vai ter o seu conteúdo textual e também alguns metadados como produto, plano, tipo de documento, versão, status e tenant. Esses metadados são importantes porque no mundo real o RAG não deveria sair buscando em tudo sem nenhum critério. Muitas vezes, a pergunta precisa considerar o plano do usuário, o produto, a versão do documento, se o documento está publicado ou não. Até o tenant daquele cliente. Na parte técnica, a gente vai usar Python com Langchain. Postgres e PG Vector. O Postgres vai ser o nosso banco de dados principal para armazenar os chunks e os embeddings. O PG Vector vai permitir fazer as buscas por similaridade dentro do próprio Postgres.

**[03:21]** E isso é interessante porque muita gente conhece o Postgres, já utiliza o Postgres no dia a dia e já consegue entender melhor como essa arquitetura se conecta com algo mais próximo da realidade. O projeto vai ter dois fluxos principais. O primeiro é o pipeline de ingestão. Esse pipeline vai ler os documentos do Markdown, extrair os metadados, quebrar o conteúdo em chunks, gerar embeddings e salvar tudo no Postgres. Essa etapa e essa parte acontecem antes da pergunta do usuário. É a preparação da base. O segundo é o pipeline de consulta. Esse acontece quando o usuário faz uma pergunta. A aplicação pega a pergunta, gera uma representação dela, busca os chunks mais relevantes no PG Vector, monta o contexto, chama o modelo e devolve a resposta com as fontes.

**[04:13]** A gente vai começar pelo terminal, isso é proposital. Nesse momento, eu não quero escolher o GUI atrás de uma interface bonita. Eu quero que a gente consiga enxergar o que está acontecendo. Eu quero mostrar quais chunks foram encontrados, quais metadados vieram, qual fonte foi usada e qual resposta foi gerada. Depois, quando o pipeline estiver claro, a gente transforma isso ali numa API simples com endpoint de chat. Aí fica mais próximo do que a gente trabalharia ali no dia a dia com uma aplicação real. O ponto principal é que esse projeto não existe só para fazer um chat com documentos. Ele existe para a gente enxergar as decisões arquiteturais do REG, como preparar uma base, como buscar contexto, como filtrar, como evitar a resposta sem fonte, como lidar quando não existe informação suficiente e como debugar quando uma resposta vem errada. Então, a partir do próximo vídeo, a gente começa a montar esse projeto do zero.

**[05:13]** Primeiro... Vamos preparar o ambiente, subir o Postgres com o PGVector e deixar a estrutura inicial pronta para a gente construir o nosso Knowledge Chat.

---

← [RAG vs outras estratégias arquiteturais](../m06-rag/fc11-m06-a04-rag-vs-outras-estrategias-arquiteturais.md) · [Estrutura dos arquivos iniciais](../m06-rag/fc11-m06-a06-estrutura-dos-arquivos-iniciais.md) →
