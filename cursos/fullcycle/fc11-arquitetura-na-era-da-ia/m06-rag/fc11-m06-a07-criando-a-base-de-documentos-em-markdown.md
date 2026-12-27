---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 7
titulo: "Criando a base de documentos em Markdown"
duracao: "02:17"
status: transcrita
conteudo_id: 18408
video_id: "cd0d87a6-2564-4365-94c5-1eb3263ef8e9"
temas: []
---

# Criando a base de documentos em Markdown

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Estrutura dos arquivos iniciais](../m06-rag/fc11-m06-a06-estrutura-dos-arquivos-iniciais.md) · [Perguntando ao modelo sem RAG](../m06-rag/fc11-m06-a08-perguntando-ao-modelo-sem-rag.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Estou gravando esse vídeo rápido aqui, porque o que acontece é o seguinte, o que eu fiz agora? Eu criei uma pasta chamada de Knowledge Base, tá? Essa pasta, basicamente, é onde vai ter o conteúdo onde a gente vai poder ler, extrair os dados, utilizando o RAG, etc. Então, somente para você saber o que eu fiz, e isso é importante que você entenda. Para cada arquivo desse Markdown, lembrando pessoal, você poderia estar pegando esses dados de um banco de dados, você poderia estar pegando esses dados de um Google Drive, de um Notion, de qualquer outro local. Eu estou criando localmente aqui com o Markdown para ficar mais fácil aqui para a gente. Mas o importante que vocês olhem aqui é o seguinte.

**[00:47]** Uma das coisas mais importantes que você pode ter quando você trabalha com RAG é basicamente metadados, tá? Porque os metadados vão permitir que você filtre... cada vez mais a informação para evitar que você fique navegando por muitos chunks de documentos no banco de dados. Então, de uma forma ou de outra, tudo que você for colocar, você vai ter que escolher muito bem os seus metadados. Seus metadados são como se fossem colunas no seu banco de dados que você fosse filtrar, além do conteúdo que você vai ter. Então, aqui se você olhar, eu tenho um title, o tenant, o produto, o plano, o doctype, policy, a versão, aqui status, published, visibility, internal, por exemplo. Perceba que eu estou trabalhando com diversos aspectos.

**[01:33]** Então, todo arquivo que eu tenho aqui, ele traz essas informações. O tipo de documento é de plano, o tipo de documento é de empresa, o tipo de documento aqui é produto, o tipo de documento aqui é na área de SLA. Então, se você perceber aqui, eu tenho diversos tipos de documento. Também fiz uma alteração aqui para ficar uma convenção um pouco mais comum para quem trabalhou com o Python, que é app.main para você rodar a aplicação, ao invés de digitar o main.py direto, tá? Então, somente para você saber que... A gente tem essas alterações e o ponto importante agora é que a gente tem uma base agora para a gente conseguir trabalhar. Fechou? Maravilha, pessoal.

---

← [Estrutura dos arquivos iniciais](../m06-rag/fc11-m06-a06-estrutura-dos-arquivos-iniciais.md) · [Perguntando ao modelo sem RAG](../m06-rag/fc11-m06-a08-perguntando-ao-modelo-sem-rag.md) →
