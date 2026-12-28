---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 15
titulo: "Retrieval onde o RAG ganha ou perde"
duracao: "05:33"
status: transcrita
conteudo_id: 18416
video_id: "217270f2-0c92-488f-a86e-981623b8424a"
temas: []
---

# Retrieval onde o RAG ganha ou perde

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Indexando chunks no Postgres com pgvector](../m06-rag/fc11-m06-a14-indexando-chunks-no-postgres-com-pgvector.md) · [Testando retrieval isolado](../m06-rag/fc11-m06-a16-testando-retrieval-isolado.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente indexou os chunks no Postgres usando o PG Vector. Ou seja, agora a nossa base de conhecimento já deixou de ser apenas um conjunto de arquivos Markdown e passou a existir também como um índice semântico dentro do banco. Mas ainda tem um ponto importante, indexar não significa que o RAG já está pronto. A partir de agora, entra uma das partes mais críticas de qualquer arquitetura RAG, que é o retrieval. E retrieval, basicamente, é a etapa de recuperação. É quando o usuário faz uma pergunta e a aplicação tenta encontrar, dentro da base indexada, quais chunks são os mais relevantes para aquela pergunta. Só que aqui tem uma armadilha.

**[00:47]** Muita gente trata o retrieval como se fosse uma etapa automática e confiável. Tipo assim, gerei um embedding, salvei no banco, agora é só buscar o mais parecido e pronto. Mas na prática não é tão simples. Do retrieval é onde o RAG começa a ganhar ou perder qualidade. Se a busca trouxer o contexto certo, o modelo tem uma chance muito maior de responder bem. Mas se a busca trouxer o contexto errado, o modelo pode gerar uma resposta bonita em cima de... evidências ruins. E isso é um problema muito perigoso, porque a resposta pode parecer muito convincente, inclusive. Então, antes de ligar o retrieval com o modelo, a gente precisa testar o retrieval sozinho. Essa aí é uma prática muito importante.

**[01:33]** Antes de perguntar por que o modelo respondeu errado, a gente precisa perguntar, será que a aplicação encontrou o contexto certo? É por isso que no próximo passo, ainda a gente não vai mostrar a resposta final com o RAG. Primeiro, a gente vai criar um script para fazer as perguntas, buscar os chunks no PGVector e imprimir o que foi encontrado. A gente vai olhar para os documentos retornados, as sessões, os metadados e os scores. Aqui entram alguns parâmetros que parecem pequenos, mas fazem muita diferença. Eu faço uma busca, eu posso pedir os três chunks mais relevantes, os cinco mais relevantes, os dez mais relevantes.

**[02:19]** Se eu trago poucos chunks, talvez falte contexto. Se eu trago chunks demais, talvez eu comece a colocar ruído na resposta. Um outro ponto é o threshold. Nem todo resultado parecido é bom o suficiente. Às vezes o banco retorna chunks mais próximos, mas isso não quer dizer que eles realmente respondem à pergunta. Eles são apenas os melhores dentro do que foi encontrado. Se todos forem ruins, ainda assim existe um melhor resultado. Por isso, em muitos casos, a gente precisa definir um limite mínimo de similaridade para aceitar aquele contexto. E também tem os filtros por metadados. Esse ponto é arquitetural. A busca não deve sair procurando tudo sempre. Se a pergunta é sobre produto, FC... AI Cloud, por exemplo, não faz sentido recuperar os documentos de outro produto.

**[03:13]** Se o usuário está em um tenant específico, não faz sentido buscar documentos de outro tenant. Se o documento está em draft, não faz ou não deveria entrar na resposta final. Se existe uma versão publicada, a aplicação precisa priorizar a versão correta. Então, o retrieval não é só similaridade vetorial. O retrieval é similaridade mais filtro, mais contexto de negócio. E aqui, a diferença entre um reg de exemplo e um reg mais próximo do mundo real. No exemplo simples, a gente faz uma pergunta e busca os chunks mais parecidos. Em uma arquitetura real, a gente precisa considerar produto, plano, tenant, versão, status, visibilidade, permissão e, às vezes, até data de validade daquele documento. Uma outra coisa importante é que similaridade não significa verdade.

**[04:00]** Similaridade quer dizer que aquele trecho parece semanticamente próximo da pergunta, mas ele pode ser antigo, ele pode estar fora do escopo, ele pode ser de outro plano, pode faltar um conceito parecido, mas não responder exatamente o que o usuário perguntou. Por isso, o retrieval precisa ser... A gente precisa conseguir ver o que foi buscado, o que foi retornado, quais filtros foram aplicados e quais chunks foram usados depois nas respostas. Se essa resposta vira uma caixa preta, fica muito difícil melhorar o RAG. O time começa a ajustar o prompt, trocar modelo, mudar a temperatura, mas o problema real pode estar antes. O contexto errado está chegando no modelo. Então, guarda essa ideia. O reg, o modelo, gera a resposta. Mas o retrieval escolhe a evidência.

**[04:54]** Se a evidência está errada, a resposta tende a nascer comprometida. No próximo vídeo, a gente vai implementar essa inspeção. A gente vai criar um script simples para fazer uma pergunta, buscar os chunks do Postgres com o pgVector e imprimir os resultados no terminal. Ainda... Vamos ainda chamar o modelo para responder. Quer dizer, a gente não vai chamar o modelo para responder. A ideia é primeiro enxergar se o nosso sistema consegue encontrar o contexto certo. Então, vamos nessa.

---

← [Indexando chunks no Postgres com pgvector](../m06-rag/fc11-m06-a14-indexando-chunks-no-postgres-com-pgvector.md) · [Testando retrieval isolado](../m06-rag/fc11-m06-a16-testando-retrieval-isolado.md) →
