---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 10
titulo: "Arquitetura do RAG - ingestão, índice, retrieval e geração"
duracao: "05:39"
status: transcrita
conteudo_id: 18411
video_id: "5cc2d5d1-9295-4fe6-a81f-d3c99a45bb20"
temas: []
---

# Arquitetura do RAG - ingestão, índice, retrieval e geração

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Colocando documento inteiro no prompt e entendendo o limite](../m06-rag/fc11-m06-a09-colocando-documento-inteiro-no-prompt-e.md) · [Pipeline de ingestão inicial](../m06-rag/fc11-m06-a11-pipeline-de-ingestao-inicial.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente fez um teste importante, a gente colocou um documento inteiro do prompt e pedimos para o modelo responder com base naquele conteúdo. Isso ajuda a gente a entender que bases pequenas, às vezes, a gente não precisa começar com uma arquitetura mais complexa, só que também deixa claro o limite dessa abordagem. Quando começam a existir muitos documentos, versões diferentes, filtros, permissões e custos de tokens, mandar tudo para o prompt deixa de ser uma boa solução. Agora, a gente vai entrar na arquitetura RAG de verdade. A primeira coisa que a gente precisa entender é que RAG não é uma única chamada ao modelo. RAG é um pipeline dividido em partes. E na prática, essas partes acontecem em momentos diferentes. A primeira parte é em gestão.

**[00:46]** Essa etapa acontece antes da pergunta do usuário. É onde a aplicação pega os documentos da base interna, lê o conteúdo, extrai os metadados, quebra esse conteúdo em pedaços menores e prepara tudo para a busca. No nosso caso, a fonte de dados vai ser a pasta Knowledge Base. Dentro dela, nós temos os conteúdos em Markdown sobre o produto, SLA de suporte, plano enterprise, cobrança política e etc. Esses documentos têm conteúdo em português, mas a estrutura da aplicação continua ali tudo em inglês. Então, a ingestão vai olhar para esses arquivos e transformar esses documentos em unidades menores que consigam ser buscadas depois. Depois vem o índice. O índice é a estrutura que permite encontrar rapidamente os trechos mais relevantes para uma pergunta. Então, no nosso projeto, esse índice vai ficar no Postgres utilizando o PG Vector.

**[01:42]** Ou seja, a gente vai gerar embeddings dos chunks. e salvar esses vetores no banco junto com o conteúdo do chunk e seus metadados. Chunk, somente para você saber, são pedaços daquele documento. Então somente eu tenho um documento, essas partes, esses pedaços são os chunks que a gente acaba fazendo. E esse ponto é importante, porque o Postgres não vai guardar só o texto, ele também vai guardar informações como o documento de origem. O tipo do contato, o plano, o produto, a versão, status, a visibilidade. Esses metadados vão ser essenciais mais para frente, porque uma busca em RAG não deve sair procurando, vamos dizer assim, tudo sem critério. Então, basicamente é essa a pegada.

**[02:34]** Depois disso, a gente vai ter a parte do retrieval. O retrieval é o momento que o usuário faz a pergunta e a aplicação busca no índice os trechos que parecem mais relevantes. Essa busca normalmente usa a similaridade entre o embedding da pergunta e os embeddings dos chunks salvos. Mas aqui tem uma virada importante. Retrieval não é resposta. Retrieval só encontra candidatos de contexto. Por exemplo, se o usuário pergunta sobre SLA de incidentes P1 no plano enterprise, O retrieval deveria trazer trechos do documento de suporte, talvez filtrando por produto, plano ou status publicado. Se esse trouxe um trecho genérico sobre a empresa ou cobrança, provavelmente a resposta final vai ficar ruim.

**[03:19]** Por isso, antes de chamar o modelo, a gente precisa inspecionar o retrieval isoladamente. Então, nas próximas aulas práticas, a gente vai fazer exatamente isso. Primeiro, a gente vai buscar chunks e imprimir no terminal quais foram encontrados, com os seus metadados, os seus scores. Só depois disso, a gente vai acoplar isso com a chamada ao modelo. A próxima parte vai ser a montagem do contexto. Depois que a aplicação recupera alguns chunks, ela precisa decidir o que vai entrar no prompt final. E não é simplesmente pegar tudo e jogar para o modelo. A aplicação precisa montar uma mensagem com instruções claras, incluir os trechos relevantes. Preservar as fontes e pedir para o modelo responder somente com base naquele contexto.

**[04:07]** Essa etapa é onde muita coisa pode dar errado. Contexto demais aumenta custo e pode confundir. Contexto de menos pode deixar a resposta incompleta. Contexto errado faz o modelo responder bem em cima de evidências erradas. E daí, a gente tem por último, que é a geração. A geração é a etapa em que o modelo finalmente responde. Repara que o modelo entra no final do fluxo. Antes dele, a aplicação já leu documentos, preparou chunks, indexou informações, buscou o contexto, montou o prompt e isso... é o que diferencia a RAG de uma chamada comum para o LLM. Então, quando a gente pensa na arquitetura, temos dois fluxos bem separados. O primeiro da ingestão de documentos, metadados, chunks, embeddings e índice. E o segundo é o fluxo de consulta, que é a pergunta do usuário, busca no índice, montagem do contexto, chamada ao modelo e resposta com fontes. Essa separação é fundamental.

**[05:06]** A ingestão não deve acontecer toda vez que o usuário perguntar algo. Ela é uma... preparação da base. Já a consulta acontece em tempo de uso, quando o usuário interage ali com o chat, por exemplo. Então, no próximo vídeo, a gente vai começar a implementar o pipeline de ingestão inicial. Ainda a gente não vai gerar embeddings, nem fazer retrieval. Primeiro, a gente vai ler os documentos, extrair os metadados e validar que a nossa base interna está pronta para ser processada. Então, vamos nessa.

---

← [Colocando documento inteiro no prompt e entendendo o limite](../m06-rag/fc11-m06-a09-colocando-documento-inteiro-no-prompt-e.md) · [Pipeline de ingestão inicial](../m06-rag/fc11-m06-a11-pipeline-de-ingestao-inicial.md) →
