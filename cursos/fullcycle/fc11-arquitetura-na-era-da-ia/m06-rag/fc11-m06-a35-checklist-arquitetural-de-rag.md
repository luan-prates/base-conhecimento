---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 35
titulo: "Checklist arquitetural de RAG"
duracao: "06:28"
status: transcrita
conteudo_id: 18455
video_id: "f7b270ea-4d64-45e2-b3d1-3e1be77cf9f4"
temas: []
---

# Checklist arquitetural de RAG

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Soluções prontas de providers e decisão build vs buy](../m06-rag/fc11-m06-a34-solucoes-prontas-de-providers-e-decisao-build-vs.md) · [O problema de operar sistemas com IA](../m07-observabilidade/fc11-m07-a01-o-problema-de-operar-sistemas-com-ia.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre soluções prontas de providers e sobre decisão entre construir o próprio pipeline ou usar uma solução gerenciada. Agora, para fechar esse capítulo, eu quero deixar uma checklist arquitetural simples para você usar antes de colocar um RAG em produção. Então vamos lá, a primeira pergunta é, o problema é realmente de recuperação de conhecimento? Se a resposta depende de documentos, políticas, manuais, PACs, contratos, documentação interna ou base de conhecimento, o RAG pode fazer sentido. Mas se a resposta depende do estado atual do sistema... como o último pagamento, o status da assinatura, o uso em tempo real ou dados transacionais, provavelmente o caminho é o mais padrão. O famoso SQL, fazer chamadas de API, trabalhar com tool calling.

**[01:01]** Segunda pergunta é, qual é a fonte da verdade? O modelo não deve ser a fonte de verdade. O Vector Store também não deve ser essa fonte. A fonte da verdade continua sendo sempre o documento, o banco, a API ou o sistema oficial ali da empresa. O índice vetorial é uma cópia preparada para busca. Se isso não estiver claro, o RAG vira uma caixa preta extremamente perigosa. Terceira pergunta. A base cabe no contexto? Se você tem um documento pequeno... estável e barato de mandar no prompt, talvez você não precise de RAG. Pode ser, vamos dizer assim, que a gente tenha o conceito de long context, ele vai resolver. Pode ser que cache vá resolver.

**[01:55]** O RAG começa a fazer mais sentido quando a base cresce, muda, precisa de busca muito seletiva, ponte, filtros, versões e permissões. Então, esse aí é um outro ponto que você tem que levar em consideração. A quarta pergunta é, quem pode acessar o quê? Antes de recuperar o contexto, a aplicação precisa saber o escopo do usuário, o tenant, o produto, o plano, o status, a visibilidade e a permissão. Elas não podem, vamos dizer assim, deixar para que o modelo decida. Então lembre-se, isso é responsabilidade da aplicação. Similaridade, ela não é autorização. Tome muito cuidado. A gente vê hoje em dia grandes problemas de vazamentos de informação, mesmo em empresas gigantes, porque provavelmente houve um problema de escopo do que o usuário podia acessar, mas na hora de bater nesse banco de dados, o modelo trouxe a informação e veio para quem não deveria. Esse é um outro ponto.

**[02:58]** A quinta pergunta é... Como a base muda? O documento muda, a política muda, o SLA muda, o status vai mudar. Então, se você não tem uma estratégia de reindexação, hash, versão ou manifest, uma hora o RAG vai responder com informação antiga. Então, o pipeline de ingestão precisa ser parte da arquitetura e não um script ali esquecido. Sexta pergunta é... Como que eu vou medir se o retrieval está bom? Não basta olhar a resposta final. Você precisa enxergar a pergunta normalizada, os filtros aplicados, os chunks recuperados, os scores, os chunks selecionados, as fontes usadas e o prompt final em ambiente de debug. Sem isso, você não sabe se o erro veio do documento, do chunking, do retrieval, do re -ranking ou do modelo.

**[03:54]** A sétima pergunta. O sistema sabe não responder? Um RAG confiável não é aquele que responde tudo. É aquele que responde quando tem evidência suficiente e recusa quando não tem. Uma recusa clara, ela sempre vai ser melhor do que uma resposta inventada com confiança. A oitava pergunta é, qual é o custo? O RAG adiciona custos de embedding, armazenamento, retrieval, re -ranking, tokens de contexto e geração. Se você recupera contexto demais, pode deixar a aplicação mais cara e mais lenta. Então, o pipeline precisa ser pensado também em termos de latência, tokens de entrada, tokens de saída e modelo utilizado.

**[04:41]** A nona pergunta. Eu preciso construir ou posso usar uma solução pronta? Se o caso é padrão, com documentos comuns e pouca customização, uma solução gerenciada pode acelerar muito. Mas você precisa ter controle fino sobre chunking, permissões, metadados, indexação e o prompt final. Então, se você precisa disso, talvez construir faça mais sentido. Em muitos cenários, o melhor caminho é o híbrido. E a última pergunta é, eu consigo explicar por que uma resposta foi dada? Se você não consegue rastrear... a resposta até os documentos usados, o sistema ainda não está maduro. O RAG em produção precisa de rastreabilidade, não necessariamente complexidade enorme, mas ele precisa ter clareza.

**[05:35]** Então, fechando esse capítulo, a ideia principal é que o RAG não é um banco vetorial com o LLM. RAG é uma arquitetura de recuperação de contexto. Ele envolve fonte da verdade, ingestão, metadados, permissões, retrieval, seleção de contexto, resposta, fontes, observabilidade e custo. Se você sair desse capítulo entendendo isso, já muda completamente a forma de você olhar para as aplicações que utilizam IA. Porque o objetivo não é... usar o RAG por moda ou porque é comum nos serviços, nos providers. O objetivo é entregar o contexto certo para o usuário certo, no momento certo, com rastreabilidade suficiente para confiar na resposta.

**[06:22]** Um grande abraço e espero que você tenha curtido.

---

← [Soluções prontas de providers e decisão build vs buy](../m06-rag/fc11-m06-a34-solucoes-prontas-de-providers-e-decisao-build-vs.md) · [O problema de operar sistemas com IA](../m07-observabilidade/fc11-m07-a01-o-problema-de-operar-sistemas-com-ia.md) →
