---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 25
titulo: "Reranking e seleção final do contexto"
duracao: "05:55"
status: transcrita
conteudo_id: 18445
video_id: "c644bee2-6b25-4f81-9efa-bb90109ef4c5"
temas: []
---

# Reranking e seleção final do contexto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Entendendo o Código do Query Planner](../m06-rag/fc11-m06-a24-entendendo-o-codigo-do-query-planner.md) · [Aplicando reranking simples nos chunks recuperados](../m06-rag/fc11-m06-a26-aplicando-reranking-simples-nos-chunks-recuperados.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente colocou uma etapa nova antes do retrieval, o query planner. Agora a pergunta do usuário não vai ser mais crua direto para o banco vetorial. Primeiro a aplicação tenta entender a intenção, normaliza a pergunta, identifica o tipo de documento, plano, termos exatos e também detecta se precisa pedir esclarecimento. Isso já melhora bastante o nosso RAG. Mas ainda falta um ponto importante. Mesmo com uma pergunta melhor, mesmo com filtros melhores e mesmo com chances mais contextualizadas, o retrieval ainda devolve candidatos. Ele não devolve necessariamente o contexto final perfeito. E esse é o tema desse nosso bate-papo agora aqui, que é re-ranking e seleção final do contexto.

**[00:51]** No nosso código, a gente aumentou inclusive o top K para 8. O motivo foi bem prático. Com cinco resultados, às vezes o chunk certo ficava de fora por duas ou mais posições. Isso é muito comum em retrieval. Às vezes a resposta está na base, o documento foi indexado, o chunk existe, mas ele não aparece alto o suficiente no ranking inicial. Só que aumentar o top K resolve um problema e cria outro. Se eu trago mais chunks, eu aumento a chance de trazer o trecho certo. mas eu também aumento a quantidade de ruído. Mais chunks significa mais tokens, mais custo, mais latência e mais informações competindo dentro do prompt. Então, o fluxo começa a ficar mais maduro quando a gente separa duas coisas. Primeiro, buscar os candidatos. Segundo, escolher quais candidatos realmente vão para o contexto final.

**[01:49]** E essa etapa a gente chama de re-ranking. O re-ranking é basicamente reordenar os resultados depois da primeira busca. A busca inicial pode trazer, por exemplo, 8, 10 ou 20 chunks candidatos. Depois, uma segunda etapa analisa esses chunks com mais cuidado e decide quais são os mais relevantes para a pergunta. A diferença é sutil, mas é importante. A busca vetorial responde algo como... Quais trechos são semanticamente parecidos com essa pergunta? O re-ranking tenta responder algo mais direto. Quais desses trechos realmente ajudam a responder essa pergunta? Essa diferença muda bastante a qualidade do RAG. Imagina que um usuário pergunta, qual é o tempo de resposta para incidentes P1 no plano Enterprise?

**[02:39]** A busca pode trazer um chunk sobre P1, outro sobre Enterprise, outros sobre canais de suporte, outros sobre crédito de SLA e outros sobre disponibilidade. Todos têm uma relação com o tema, mas nem todos respondem diretamente à pergunta. O ranking tenta priorizar o chunk que fala exatamente sobre o tempo de resposta P1 no Enterprise. Existem várias formas de fazer isso. Uma solução é usar um re-ranker próprio, normalmente um modelo treinado para comparar perguntas do documento e dar uma nota de relevância. Alguns providers e engines de busca já oferecem isso. Outra opção é usar o próprio modelo para avaliar os chunks candidatos e selecionar os melhores. Isso é mais simples para a nossa aula e entender melhor essa lógica, mas tem custo, latência e precisa de cuidado para não virar mais uma caixa preta.

**[03:33]** Também existem técnicas chamadas de contextual comprehension, onde a aplicação tenta reduzir o contexto antes de mandar para o modelo final. Em vez de mandar chunks inteiros, ela seleciona e comprime apenas as partes que realmente importam. Mas o ponto arquitetural é o mesmo. A gente não precisa mandar para o modelo final tudo o que o retrieval encontrou. A aplicação pode buscar mais candidatos e depois ser mais criteriosa na montagem do contexto. Isso ajuda em três coisas. Primeiro, melhora a qualidade, o modelo recebe menos ruído. Segundo, reduz custo, menos contexto no prompt, significa menos input tokens. Terceiro... melhora a rastreabilidade. As fontes finais ficam mais próximas da resposta real e não apenas dos chunks que pareciam estar relacionados.

**[04:23]** Agora, tenha um cuidado importante. O re-ranking não substitui filtro de segurança. O re-ranker só deve trabalhar em cima de chunks que a aplicação já pode usar. Ou seja, o tenant, o produto, o status, as permissões, a visibilidade continuam sendo a responsabilidade da aplicação. O modelo pode ajudar... ordenar a relevância, mas ele não deve decidir ali a alteração, quer dizer, a autorização. No nosso projeto, isso se encaixa muito bem com o que a gente já tem. O query planner melhora a pergunta, o retrieval busca candidatos. Agora, o re-ranking, ele pode selecionar os melhores chunks antes do prompt final. Então, a partir daqui, no nosso pipeline, vai começar a ficar assim. Pergunta do usuário, query planner, filtros seguros, retrieval de candidatos, re-ranking, montagem do contexto e resposta final com as fontes.

**[05:18]** Esse aí já é um fluxo muito mais próximo do que um RAG real. A mensagem principal dessa aula é... Retrieval não precisa ser a última decisão antes do modelo. Em arquiteturas mais maduras, a primeira busca encontra candidatos, mas a aplicação ainda pode reordenar filtros e selecionar o contexto final com mais cuidado. No próximo vídeo, a gente vai implementar uma versão simples disso, vamos buscar mais chunks, mais candidatos, pedir uma etapa de re-ranking, escolher os mais relevantes e mandar para o modelo final apenas os chunks selecionados. Então, vamos nessa!

---

← [Entendendo o Código do Query Planner](../m06-rag/fc11-m06-a24-entendendo-o-codigo-do-query-planner.md) · [Aplicando reranking simples nos chunks recuperados](../m06-rag/fc11-m06-a26-aplicando-reranking-simples-nos-chunks-recuperados.md) →
