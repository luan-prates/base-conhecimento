---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 2
titulo: "O que é RAG"
duracao: "05:50"
status: transcrita
conteudo_id: 18404
video_id: "24289024-28ad-450a-9c84-f3608b8ff3f8"
temas: []
---

# O que é RAG

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Código-fonte](../m06-rag/fc11-m06-a01-codigo-fonte.md) · [O que RAG não resolve](../m06-rag/fc11-m06-a03-o-que-rag-nao-resolve.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? Nesse capítulo a gente vai começar a falar sobre RAG. E se você nunca ouviu esse termo, não tem problema, porque a ideia aqui é construir o raciocínio do zero. Antes de falar o nome técnico, vamos pensar em um problema bem comum. Imagine que você tem uma aplicação com IA... Pode ser um chat de suporte, um assistente interno para funcionários, uma ferramenta para responder dúvidas, qualquer coisa, uma base de conhecimento de um produto, por exemplo. Agora, o grande ponto é o seguinte, imagine que um usuário pergunta, qual é o prazo de reembolso para o plano Enterprise? A primeira reação pode ser, bom, eu mando essa pergunta para o modelo e ele vai responder. Só que a gente tem um problema muito claro. O modelo não conhece a regra de negócio especificamente da sua empresa.

**[00:47]** Ela sabe o que é um plano, ela sabe o que é Enterprise, mas ela não sabe qual é a política específica da sua empresa. E talvez essa regra esteja num documento interno, ela pode estar numa página de FAQ, num banco de dados, numa política comercial no Notion. Não interessa. O grande ponto é que essa informação existe e ela está fora do modelo. O modelo não foi treinado com essa informação. E esse é o ponto onde o RAG começa a fazer sentido. RAG significa Retrieval Augmented Generation. Traduzindo de uma forma simples, é uma geração aumentada por recuperação de informação. Vamos lá, vamos quebrar isso. Retrieval é a parte de recuperação da informação. A aplicação recebe uma pergunta e antes de pedir para o modelo responder, ela procura em uma base externa quais os documentos, trechos ou informações parecem relevantes para aquela pergunta.

**[01:42]** O augmented significa que a resposta do modelo vai ser aumentada com esse contexto externo. O modelo não vai responder só com o conhecimento geral que ele tem. Ele vai receber informações específicas que a aplicação encontrou. E o generation é a parte final onde o modelo gera a resposta para o usuário. Então, em vez de a gente simplesmente fazer isso, o usuário pergunta, o modelo responde, a gente passa a ter algo mais ou menos assim. O usuário pergunta, a aplicação busca o contexto relevante, a aplicação monta um prompt com esse contexto e o modelo responde com base nesse contexto. Essa é a ideia central do RAG. O modelo não está aprendendo. Aqueles documentos de forma permanente estão sendo montados...

**[02:33]** ali em tempo real na hora que a pergunta, entre aspas, foi feita. Então, a gente não está fazendo ali um fine tuning do modelo. A gente apenas está recuperando as informações no momento da pergunta e entregando essas informações para o modelo usar na resposta. É como se a aplicação dissesse para o modelo, olha, antes de responder... Considere esses trechos aqui porque eles são os trechos mais relevantes que eu encontrei na nossa base interna. E isso muda bastante a arquitetura da aplicação, porque agora não basta mais chamar o modelo. A aplicação precisa ter uma base de conhecimento, precisa preparar essa base. E a gente precisa também dividir esses documentos, a gente precisa criar uma forma de buscar os trechos certos, a gente também precisa selecionar o que vai entrar no contexto e também decidir como o modelo deve responder.

**[03:31]** Então o RAG não é simplesmente uma feature, RAG é um pipeline. Existe uma parte que acontece antes da pergunta do usuário, essa parte prepara os documentos, a gente chama isso de ingestão. É onde a aplicação lê os arquivos, extrai conteúdo, quebra em pedaços menores, guarda os metadados e indexa essas informações para a busca. E existe uma parte que acontece na hora da pergunta. A aplicação recebe a pergunta, busca os trechos relevantes, monta o contexto, chama o modelo e devolve a resposta. Essa separação é muito importante, porque muita gente pensa que RAG é só colocar dados num banco vetorial no meio da aplicação. Mas o banco vetorial é apenas uma peça. O mais importante é entender o fluxo arquitetural. Se a ingestão for ruim...

**[04:19]** a busca tende a ser ruim. Se a busca for ruim, o contexto enviado ao modelo também tende a ser ruim. E se o contexto também for ruim, a resposta final pode sair errada, mesmo usando um modelo excelente. Então, a qualidade do RAG não depende só do modelo, depende de como a aplicação recupera o contexto. E nesse capítulo, a gente vai começar a construir um projeto prático para enxergar tudo isso. Vai ser uma espécie de um chat com uma base interna. No começo, a gente vai perguntar para o modelo sem RAG para ver o problema e depois a gente vai colocar um documento inteiro no prompt para entender como isso funciona. E quando começar a ficar mais limitado, a gente vai criar um pipeline de RAG utilizando documentos ali em Markdown.

**[05:07]** Usando o Langchain, Postgres, PG Vector. E, no final das contas, o nosso objetivo é ter uma aplicação onde o usuário faz a pergunta, o sistema busca os trechos relevantes dos documentos, responde com base nesses trechos e mostra ali as fontes usadas. Então, nessa primeira aula, guarda a ideia principal. RAG é uma arquitetura para conectar um modelo de linguagem a conhecimento externo. Ele permite que a aplicação recupere informações relevantes e entregue... esse contexto para o modelo responder melhor. No próximo vídeo, a gente vai aprofundar o problema que o RAG resolve e por que isso virou uma peça tão importante nas aplicações com IA. Então, vamos nessa!

---

← [Código-fonte](../m06-rag/fc11-m06-a01-codigo-fonte.md) · [O que RAG não resolve](../m06-rag/fc11-m06-a03-o-que-rag-nao-resolve.md) →
