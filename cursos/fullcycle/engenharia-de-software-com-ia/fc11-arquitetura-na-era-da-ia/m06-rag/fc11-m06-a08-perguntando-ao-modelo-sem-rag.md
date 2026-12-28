---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 8
titulo: "Perguntando ao modelo sem RAG"
duracao: "02:16"
status: transcrita
conteudo_id: 18409
video_id: "4aafdf38-3cc1-401c-9080-629b66ea0866"
temas: []
---

# Perguntando ao modelo sem RAG

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Criando a base de documentos em Markdown](../m06-rag/fc11-m06-a07-criando-a-base-de-documentos-em-markdown.md) · [Colocando documento inteiro no prompt e entendendo o limite](../m06-rag/fc11-m06-a09-colocando-documento-inteiro-no-prompt-e.md) →

## Transcrição

**[00:01]** Bom pessoal, e agora, indo devagar passo a passo, se você olhar aqui, eu tenho agora um arquivo chamado chat, e a ideia do chat é bem simples nesse momento. O que a gente vai fazer? Eu tenho um model aqui, que é init chat model, que eu estou utilizando o LangChain, onde eu falo qual é o meu chat model, então se você olhar, está nas minhas configurações e também vindo das minhas variáveis de ambiente. O meu provider aqui está como OpenAI. E aqui está a minha key da OpenAI. Então, aqui eu tenho a minha variável model. E aí, aqui embaixo eu coloquei print, no reg chat started, this chat does not use an internal knowledge base yet, e você pode digitar exit para sair. E aqui, no final das contas, o que acontece?

**[00:48]** Eu tenho um while True, onde eu faço uma pergunta, e toda vez que eu fizer uma pergunta, o que vai acontecer? Ele vai fazer um stream, e jogando essa pergunta aqui no nosso modelo utilizando o LangChain. E daí ele vai sempre ficar respondendo num loop. Se eu digitar exit ou quit, o que vai acontecer? Ele vai sair do programa. Então, basicamente, é um programinha muito simples, mas aqui a gente já começa a operar num modelo, vamos dizer, de chat. Então, se eu colocar um aqui, python -m app .chat, aqui. Aqui eu posso perguntar, qual é a capital do Brasil?

**[01:38]** E aí ele respondeu, a capital do Brasil é Brasília. Então, basicamente é isso, eu consigo ficar perguntando e ele responde em formato de stream, inclusive aqui. Se você perceber, ele saiu completando. E se eu der um quit aqui para mim, ele vai sair aqui do meu programa. Beleza? Então, somente para a gente ir bem passo a passo e ir entendendo que nesse momento eu não estou mexendo com nada de RAG. Eu posso simplesmente fazer uma pergunta comum e o modelo vai trazer as respostas que ele tem treinado. Não tem nada a ver com a nossa empresa fictícia que está no nosso Knowledge Base ainda. Tá bom? Então vamos nessa.

---

← [Criando a base de documentos em Markdown](../m06-rag/fc11-m06-a07-criando-a-base-de-documentos-em-markdown.md) · [Colocando documento inteiro no prompt e entendendo o limite](../m06-rag/fc11-m06-a09-colocando-documento-inteiro-no-prompt-e.md) →
