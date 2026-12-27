---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 28
titulo: "Reranking sem chamar o modelo novamente"
duracao: "05:16"
status: transcrita
conteudo_id: 18448
video_id: "0cef1be7-c213-4d8f-bafa-1ec1afeda5c9"
temas: []
---

# Reranking sem chamar o modelo novamente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Entendendo o código do Rerank](../m06-rag/fc11-m06-a27-entendendo-o-codigo-do-rerank.md) · [Documentos mudam - consistência e reindexação](../m06-rag/fc11-m06-a29-documentos-mudam-consistencia-e-reindexacao.md) →

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior, o que aconteceu que eu falei para vocês e eu queria deixar mais claro, como se fosse um parênteses aqui, é falar sobre re-ranking chamando o modelo. O que significa, pessoal? Toda vez, nesses exemplos que a gente fez de forma didática, a gente está chamando o processo de re-ranking. Ou seja, esse processo de re-ranking está chamando o modelo. Mas essa, de forma geral, não é a única forma de fazer. Na prática, re-ranking significa simplesmente reordenar ou selecionar melhor os candidatos depois da primeira busca. Isso pode acontecer de várias maneiras. A forma mais simples é usar o próprio score da busca vetorial.

**[00:48]** A gente busca, por exemplo, 20 chunks mais parecidos e pega os quatro primeiros. Isso é fácil, barato e rápido, mas tem uma limitação. Se a busca vetorial já trouxe resultados genéricos no topo, a gente só está confiando mesmo no ranking inicial. Agora, uma outra alternativa é usar algo chamado de MMR, que é Maximal Marginal Relevance. A ideia do MMR é equilibrar a relevância e diversidade. Então, em vez de eu trazer quatro chunks praticamente iguais sobre o mesmo ponto, ele tenta trazer quatro chunks, por exemplo, relevantes, mas menos repetidos entre si. Então, isso ajuda quando a pergunta precisa de um contexto mais amplo. Por exemplo, suporte enterprise envolvendo P1, canais, escalonamento e gerente de conta.

**[01:47]** Também dá para a gente fazer o re-ranking utilizando busca lexical. Ou seja, nesse caso, a gente usa uma busca... textual tradicional, como um full text search, por exemplo, no Postgres, para valorizar os termos exatos. Então, isso é muito útil em bases como a nossa, que tem termos como P1, P2, P3, SSO, SCIM, Open Telemetry, 99%, PRO, Starter, Enterprise. Às vezes, o termo literal... é mais importante do que a similaridade semântica. E uma evolução natural disso é a busca híbrida. A aplicação roda uma busca vetorial e uma busca textual.

**[02:36]** Depois combina os rankings. E um método comum para isso é chamado de RRF, que significa Reciprocal Rank Fusion. Onde os documentos bem posicionados em diferentes buscas ganham mais relevância. Isso costuma ser muito forte em RAG real, porque une o significado com a precisão do termo. E outra opção simples também é aplicar boosts por metadados. Então, se o query planner, por exemplo, identificou que a pergunta é sobre SLA e plano enterprise, a aplicação pode aumentar a prioridade de chunks com doc type SLA e plan interface ou plan igual a all, por exemplo. Isso não usa o outro modelo.

**[03:31]** É uma regra arquitetural em cima dos metadados que a gente já tem. E também existe ainda o cross encoder re-ranking. Aqui a gente não chama o modelo de chat, Mas a gente usa um modelo especializado em relevância. Ele recebe a pergunta de cada chunk candidato e devolve uma pontuação. Normalmente ele é mais preciso, mas adiciona custo e latência. Esse re-ranker pode ser uma API externa ou até um modelo local, dependendo da arquitetura. Então, quando eu digo re-ranking, eu não quero que você pense apenas em chamar LLM novamente. Esse é um caminho possível, mas não é obrigatório.

**[04:19]** A ideia principal é separar duas etapas. Primeiro, a busca inicial e encontro dos candidatos. Depois, uma segunda estratégia é escolher quais candidatos realmente merecem entrar no contexto final. No nosso projeto, usar... o modelo para re-ranking é didático, porque a gente já está trabalhando ali com structured output e a gente consegue visualizar a decisão. Mas em produção, essa etapa poderia ser substituída por MMR, busca lexical, busca híbrida, boosts por metadados ou um re-ranker especializado. O ponto arquitetural é esse. O retrieval inicial não precisa ser a última palavra. A aplicação pode buscar mais, selecionar melhor e mandar menos contexto para o modelo final.

**[05:08]** Isso melhora a qualidade, reduz o ruído e ajuda a controlar o custo.

---

← [Entendendo o código do Rerank](../m06-rag/fc11-m06-a27-entendendo-o-codigo-do-rerank.md) · [Documentos mudam - consistência e reindexação](../m06-rag/fc11-m06-a29-documentos-mudam-consistencia-e-reindexacao.md) →
