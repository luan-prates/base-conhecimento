---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 13
titulo: "Cache semântico não é RAG"
duracao: "04:20"
status: transcrita
conteudo_id: 18348
video_id: "4a4a187c-4f12-461b-9fb4-f91fdef9a7de"
temas: []
---

# Cache semântico não é RAG

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Similaridade, distância e threshold](../m05-cache/fc11-m05-a12-similaridade-distancia-e-threshold.md) · [Preparando pgvector e salvando embeddings](../m05-cache/fc11-m05-a14-preparando-pgvector-e-salvando-embeddings.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre similaridade, distância e threshold. A ideia principal foi entender que embedding não serve só para gerar um vetor bonito. Ele permite comparar textos por proximidade de significado. Agora, antes de entrar no PgVector, que é uma extensão do Postgres, para trabalhar com um banco de dados vetorial, vamos dizer assim, eu quero separar uma coisa que pode gerar bastante confusão. Cache semântico... Não é RAG, tá? E se você não sabe o que é RAG, RAG significa Retrieval Augmented Generation. A gente vai ver isso depois, tá? Essa confusão, ela é normal porque os dois assuntos usam algumas peças parecidas. Os dois podem usar embeddings, os dois podem usar busca vetorial, os dois podem usar bancos de dados como um PG Vector, por exemplo, só que a intenção arquitetural é completamente diferente.

**[00:56]** No cache semântico, a pergunta que a aplicação faz é, eu já respondi algo parecido antes? Já no RAG, a pergunta é, quais informações eu preciso buscar para gerar uma nova resposta agora? Percebe a diferença? No cache semântico, eu estou tentando evitar uma nova chamada para IA, eu tenho uma resposta anterior gerada em algum momento e eu quero saber se eu posso reaproveitar essa resposta com segurança. Então, eu pego uma nova mensagem, gero um embedding, procuro mensagens anteriores parecidas e aplico um threshold e vejo se aquela resposta cacheada ainda serve. Por exemplo, a aplicação já analisou antes a mensagem como que eu cancelo a minha assinatura e retornou uma classificação como cancellation.

**[01:41]** Depois chega uma outra mensagem dizendo, quero cancelar meu plano. O texto não é igual, então o cache exato não resolveria, mas semanticamente pode ser próximo o suficiente para eu reaproveitar a resposta. Então esse é o cache semântico. Agora o RAG, o motivo é outro. Imagina que um usuário pergunta, qual é a política atual de cancelamento? Nesse caso, eu não quero simplesmente reutilizar uma resposta antiga. Eu quero buscar trechos relevantes numa base de conhecimento, talvez documentos internos, páginas de ajuda, contratos, políticas atualizadas, e depois montar um contexto para o modelo gerar uma nova resposta. Então, o RAG normalmente usa a busca vetorial, na realidade. Mas ela não substitui a chamada para o modelo. Ela prepara a chamada.

**[02:32]** No cache semântico, a busca vetorial pode evitar a chamada. Então, essa distinção muda tudo. No cache semântico, o banco pode guardar entradas como mensagem original, embedding da mensagem, resposta gerada, versão do prompt, versão das regras e capacidades do modelo. A aplicação procura uma resposta parecida para reutilizar. No RAG, o banco normalmente guarda chunks de documentos. Embeddings desses chunks, metadados, fontes, a versão do documento e talvez até a permissão para acesso. E aí a aplicação procura conhecimento para montar o contexto. Então mesmo que a tecnologia seja parecida, o objetivo não é o mesmo. E isso é importante para a nossa sequência, porque na próxima prática a gente vai começar a usar o PG Vector, mas a gente ainda não vai entrar em RAG. A gente vai utilizar, vamos dizer assim, o PG Vector para uma coisa bem específica.

**[03:30]** Salvar embeddings de mensagens já analisadas e buscar respostas anteriores parecidas. A gente não vai falar ainda sobre chunking, ingestão de documentos, re-ranking, montagem de contexto ou respostas baseadas em fontes externas. Isso fica para um capítulo de RAG. O foco aqui continua sendo cache. A pergunta desse capítulo é, quando eu posso evitar chamar a IA de novo? E o cache semântico é uma resposta possível para essa pergunta, desde que a gente utilize esse cara com cuidado, porque parecido não significa automaticamente reutilizável. Então, na próxima aula, a gente vai preparar ali o Postgres com o PG Vector para começar a persistir esses embeddings e sair do conceito para uma estrutura mais próxima de uma aplicação real.

**[04:16]** Então, vamos nessa.

---

← [Similaridade, distância e threshold](../m05-cache/fc11-m05-a12-similaridade-distancia-e-threshold.md) · [Preparando pgvector e salvando embeddings](../m05-cache/fc11-m05-a14-preparando-pgvector-e-salvando-embeddings.md) →
