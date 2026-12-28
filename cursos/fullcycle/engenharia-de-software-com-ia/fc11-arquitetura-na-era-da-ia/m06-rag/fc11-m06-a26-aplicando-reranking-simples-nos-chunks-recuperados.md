---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 26
titulo: "Aplicando reranking simples nos chunks recuperados"
duracao: "09:27"
status: transcrita
conteudo_id: 18446
video_id: "993d1c2a-20a8-4ac4-a513-2e5ae9943859"
temas: []
---

# Aplicando reranking simples nos chunks recuperados

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Reranking e seleção final do contexto](../m06-rag/fc11-m06-a25-reranking-e-selecao-final-do-contexto.md) · [Entendendo o código do Rerank](../m06-rag/fc11-m06-a27-entendendo-o-codigo-do-rerank.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou sobre re-rank, correto? Então, qual que é o nosso objetivo aqui? Eu tenho uma implementação que se você for olhar no re-rank.py, depois a gente olha com calma, tá? Mas o ponto aqui é a gente conseguir simular e trazer para vocês o quão importante o re-rank é. Lembrando que tem duas vertentes aqui que a gente pode pensar no re-rank. Uma, tá? É ele escolher os melhores resultados, tá? E a outra coisa é escolher os melhores resultados diminuindo a quantidade de dados que a gente vai mandar para o modelo. No nosso caso aqui, quando a gente não tem um conteúdo muito grande, a gente não vai ver expressivamente a melhora super no resultado. Mas claramente a gente vai ver quantos candidatos a gente tinha e quantos realmente foram enviados para o modelo.

**[00:52]** Então, o que eu vou fazer aqui? Eu vou rodar o nosso... Cat com debug normal, certo? E agora eu vou fazer uma pergunta do tipo, qual é o e-mail de suporte? Certo? Então, quando eu fizer essa pergunta, ele vai buscar os chunks ali que ele quer. Legal? Então vamos ver o que vai acontecer aqui, somente para você dar uma olhada. Bom, se você olhar, vamos entender o que aconteceu aqui. Eu fiz a minha pergunta. O que aconteceu? Ele fez aquele query plan aqui para a gente. Não precisou de clarification. Ele escreveu o search term melhor aqui também, certo? E aqui ele trouxe os chunks.

**[01:40]** Então, ele trouxe oito chunks aqui para a gente, certo? E aí, o que acontece? Acabaram os chunks. Aqui eu tenho o debug do re-rank result, tá? O que acontece? O re-rank, ele selecionou... O Chunky, Company Info, Product Support SLA e Company Info, o Chunky 20 dele, tá? Ou seja, ele escolheu três itens para fazer o re-rank. Então, o que acontece aqui? Ele trouxe a resposta aqui para a gente, certo? Porém, ao invés de ele enviar oito... perguntas, oito chunks para fazer uma resposta desse tipo, ele acabou enviando apenas três.

**[02:26]** Outra coisa que dá para fazer, por exemplo, sei lá, como funciona o programa de, sei lá, um programa de, uma coisa que não sei, indicação. Vamos lá. Como funciona o programa de indicação? Vou dar um enter aqui e olha só o que vai acontecer agora aqui para a gente. Olha só que interessante. Eu trouxe aqui, ou seja, ele normalizou a questão, como funciona o programa de indicação da FCI, não tem plano, os termos exatos são programa e indicação, não precisa de clarificação, e aqui tem a pergunta, como funciona o programa de indicação da FCI, programa, indicação, indicação, ele trouxe aqui. E o tenant aqui tem os filtros, isso que a gente viu. Agora sobre chunks, olha o que ele trouxe, ele trouxe esse chunk, que é a company info. Segurança e conformidade, Perguntas frequentes, company info, ou seja, Ele trouxe oito caras aqui para mim, Tá? Mas, quando eu vou olhar o meu re-rank, re-rank, na realidade, É, ele não selecionou nenhum chunk e ele deu zero resultados trazidos.

**[03:40]** Então... A A que já responde para mim, Não encontrei informação suficiente na base de conhecimento. Então, Perceba que, apesar de eu receber dados do banco de dados vetorial, O que acontece é que, na hora que eu for fazer um re-rank, Eu consegui perceber que nenhum daqueles chunks, na realidade, Iriam ser úteis o suficiente para eu conseguir re-ranquear. Então, se eu quiser depois, inclusive, comparar isso aí com a mesma coisa, Eu posso dar um exit e posso fazer o seguinte. Deixa eu aqui colocar com o fluxo antigo, eu coloquei um "--no rerank", Aqui para mim, certo? E vou dar um enter aqui, beleza? E agora eu vou perguntar de novo, como que é a pergunta? Como, Deixa eu perguntar igual para garantir que não tem diferença, Como funciona o programa de indicação, tá?

**[04:37]** E o que vai acontecer aqui? Ele vai trazer que, olha, não encontrei nenhuma informação, Mas os quatro chunks de ruídos, eles foram para o modelo. Deixa eu colocar um --debug aqui para a gente colocar, --debug. Vamos lá. Como funciona o programa de indicação? Vamos lá. Perceba que ele não encontrou a resposta. Mas o grande ponto é que os chunks que ele encontrou aqui, Ele enviou para o modelo. E aí que é o grande ponto. Por quê?

**[05:28]** Porque antes, quando eu fiz o re-rank, Ele eliminou os candidatos porque nenhum servia. Aqui, como ele não eliminou, ele fez a consulta enviando... Esses chunks, ou seja, Foram um modelo de ruído que, no final das contas, não resolveu o meu problema. Então, imagina que você nem tem informação, Você manda oito chunks desses caras e ainda Depois disso, você não tem informação suficiente. Eu consigo abreviar isso por conta, nesse caso, do re-rank. E aqui somente para nível de curiosidade, eu posso colocar --menos, --show. Prompt aqui para mim. E eu vou colocar aqui, ó.

**[06:17]** Quanto custa o plano pro? E aqui, o que acontece? Eu trouxe os prompts, Somente para que você consiga ver o que aconteceu aqui que vai ser enviado. Tem bastante informação, né? Então, o que acontece? Quanto custa o plano pro? Aqui eu tenho o prompt do query planner que a gente precisa. Ou seja, aqui tem o System Prompt, As regras que foram feitas para gerar os exemplos que A gente trouxe para ele conseguir fazer o planner. Aqui tem a pergunta do humano, quanto custa o plano pro? Então, Acabou o nosso prompt de sistema. Agora aqui... De sistema não, de query. Aqui eu tenho o re-ranker prompt, ou seja, você é um sistema de re-rank aqui, De um assistente de reg, você nunca vai responder perguntas, Analise somente os candidatos de chunks abaixo.

**[07:13]** E selecione somente os que são realmente dignos, Realmente que valem a pena enviar para o modelo. Regras. Selecione no máximo quatro chunks IDs, os primeiros quatro primeiro. Depois, Somente os chunks que têm resposta, ajuda direta para a questão. Prefira especificamente os chunks Específicos em relação aos genéricos. E prefira chunks que tenham palavras e termos exatos quando forem passados. Retorne uma lista em branco se nenhum... Chunk suportar a resposta. E use somente o chunk ID presente para os candidatos.

**[07:59]** Então, aqui eu tive os candidatos, Que é candidatos, chunk ID, pro plan, aqui para mim, o source, O content, etc. Está vendo? Então, e aqui o conteúdo desse cara. O outro chunk ID que foi enviado ali para o modelo. O outro chunk ID que foi enviado para o modelo ali para mim. O outro chunk ID. Então, ele trouxe aqui, basicamente, Todos os chunks que foram pedidos para o modelo fazer o quê no final das contas? Escolher os melhores candidatos dentre desses caras. E depois, A gente tem o Final Answer Prompt. Então, Você é um cara de suporte, as suas regras são essas. O contexto. Você tem esse chunk ID, o conteúdo, o plano, A sessão de perguntas e respostas. Esse cara do ProPlan. E acabou.

**[08:51]** Ele trouxe apenas dois itens, basicamente, Para responder à pergunta. Lembrando que antes nós tínhamos oito caras aqui que seriam candidatos. Então, Esses prompts conseguem mostrar para a gente aqui como foi o Histórico desde o início até o fim em relação a tudo isso. Está aqui um exemplo que eu trouxe de re-rank, A gente vai falar sobre código e também eu quero falar sobre alguns outros Aspectos também e trade-offs quando a gente está falando de re-rank.

---

← [Reranking e seleção final do contexto](../m06-rag/fc11-m06-a25-reranking-e-selecao-final-do-contexto.md) · [Entendendo o código do Rerank](../m06-rag/fc11-m06-a27-entendendo-o-codigo-do-rerank.md) →
