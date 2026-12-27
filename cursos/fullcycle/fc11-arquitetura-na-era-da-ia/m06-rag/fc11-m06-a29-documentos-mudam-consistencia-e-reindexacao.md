---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 29
titulo: "Documentos mudam - consistência e reindexação"
duracao: "05:41"
status: transcrita
conteudo_id: 18449
video_id: "0fdebbb8-41e6-477e-b830-4d67afea85ce"
temas: []
---

# Documentos mudam - consistência e reindexação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Reranking sem chamar o modelo novamente](../m06-rag/fc11-m06-a28-reranking-sem-chamar-o-modelo-novamente.md) · [Manifest, hash e reindexação idempotente](../m06-rag/fc11-m06-a30-manifest-hash-e-reindexacao-idempotente.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? Até aqui o nosso RAG já ficou bem mais completo. A gente criou a base de documentos, gerou os chunks com os metadados, indexou no Postgres com o pgVector, testou o retrieval, montou a resposta com as fontes, adicionou o query planner e depois colocou uma etapa de re-ranking para selecionar melhor o contexto final. Agora, falta olhar para um problema que aparece em qualquer RAG tem, vamos dizer assim, que ele tenta ser mais realista. Que é, os documentos mudam. E isso muda bastante a arquitetura. Quando a gente indexa os documentos de um banco vetorial, aquele índice passa a ser uma representação derivada da base original.

**[00:48]** A fonte da verdade ainda é o documento. Então, o índice existe para... Então, se o documento muda e o índice não acompanha, a aplicação pode responder com informação antiga. Esse é um dos erros mais perigosos quando a gente está falando em RAG, porque a resposta pode parecer correta. Ela pode vir com fonte, ela pode citar documento certo, pode ter um texto claro, mas está baseado em um chunk antigo que não deveria estar sendo mais usado. Então, a pergunta não é só... Como que eu gero embeddings? A pergunta é, como que eu mantenho o índice consistente com a base de conhecimento? Vamos pensar em alguns cenários. Um documento pode ser alterado. Por exemplo, o SLA de P1 no Enterprise muda de 1 hora para 30 minutos.

**[01:39]** Se eu não reprocessar esse documento, o RAG continua respondendo com a regra antiga. Um documento pode sair de Published para Draft. Nesse caso, ele não deveria entrar nas respostas, mas se os chunks antigos continuarem no banco, talvez a busca ainda encontre aquele conteúdo. Um documento pode ser removido. Se o arquivo não existe mais na base, mas os chunks continuam indexados, a aplicação ainda está utilizando um conhecimento que agora é órfão. E também pode surgir uma nova versão. Talvez exista uma nova política de, sei lá, 2026-01 para 2028-01. Ou seja, a arquitetura precisa deixar claro qual versão está ativa, qual está publicada e qual pode ser usada ali na resposta. Por isso, em RAG, a indexação não pode ser tratada como um script que roda uma vez e pronto.

**[02:38]** Ela precisa ser pensada como um pipeline idempotente. E, de fato, quer dizer que eu posso rodar o processo várias vezes e o resultado final continua consistente. Se nada mudou, ele não deveria duplicar os chunks. Se algo mudou, ele deveria atualizar somente o que precisa. Se algo foi removido, ele deveria limpar o índice. Uma forma simples de fazer isso é usar um manifest. O manifest é um arquivo ou uma tabela que registra o estado dos documentos processados. Para cada arquivo, a gente pode guardar informações como caminho, hash do documento, versão, status e quantidade de chunks gerados. O hash é importante porque ele permite detectar a mudança.

**[03:26]** Se o conteúdo do documento mudou, o hash muda. Se o hash mudou, aquele documento precisa ser reprocessado. É como se fosse... a nossa famosa fingerprint. O fluxo fica mais ou menos assim. A ingestão lê os documentos atuais. Para cada documento, calcula um hash. Depois, compara esse hash com o que foi registrado no manifesto anterior. Se é um documento novo, indexa. Se é um documento alterado, remove os chunks antigos e indexa os novos. Se o documento existia no manifesto, mas não existe mais na pasta, ele remove os chunks dele do índice. Esse processo, ele evita duplicidade e evita respostas com conhecimento antigo.

**[04:12]** Agora, um cuidado. Reindexação... Não é só um problema técnico, ele também é uma decisão de produto e de operação. Em alguns sistemas, uma alteração de documento pode atualizar o índice imediatamente. Em outros, pode existir um processo de aprovação. Em outros, a indexação roda de tempos em tempos por job. Em sistemas maiores, isso pode vir através de eventos. Um documento foi publicado, uma política mudou, uma página atualizada, um arquivo entrou novo no storage, disparou um evento e aí esse pipeline roda. No nosso projeto, a gente vai manter isso mais simples. A gente vai fazer um pipeline manual, executando o comando, mas com um comportamento idempotente. A ideia não é montar uma plataforma de ingestão inteira. A ideia é que você possa entender o princípio arquitetural que está por trás. Então, a mensagem principal dessa aula aqui é que o vector store não é fonte de verdade.

**[05:09]** Ele é um índice derivado. Se a base muda, o índice precisa acompanhar. Caso contrário, o REPL pode responder com informação errada, mesmo parecendo que está funcionando. No próximo vídeo, a gente vai implementar isso. A gente vai criar um manifesto simples, calcular o hash dos documentos, evitar duplicidade e preparar o pipeline para remover e indexar chunks quando a base de conhecimento mudar. Então, vamos nessa.

---

← [Reranking sem chamar o modelo novamente](../m06-rag/fc11-m06-a28-reranking-sem-chamar-o-modelo-novamente.md) · [Manifest, hash e reindexação idempotente](../m06-rag/fc11-m06-a30-manifest-hash-e-reindexacao-idempotente.md) →
