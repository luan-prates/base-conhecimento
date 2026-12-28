---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 34
titulo: "Soluções prontas de providers e decisão build vs buy"
duracao: "08:50"
status: transcrita
conteudo_id: 18454
video_id: "a87db4af-32ba-4b00-91d3-717124a380a8"
temas: []
---

# Soluções prontas de providers e decisão build vs buy

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Logs, tempos e resposta auditável](../m06-rag/fc11-m06-a33-logs-tempos-e-resposta-auditavel.md) · [Checklist arquitetural de RAG](../m06-rag/fc11-m06-a35-checklist-arquitetural-de-rag.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Até aqui a gente construiu um RAG praticamente de ponta a ponta. A gente preparou documentos, gerou chunks, colocou metadados, indexou no post o grafo com o pgVector, fez o retrieval, criou o query planner, adicionou o re-ranking, expôs uma API e colocou logs, tempos, tokens, informações do modelo no pipeline. Agora faz sentido fazer uma pergunta arquitetural aqui. Eu preciso construir isso sempre? Eu preciso construir tudo isso, tá? E a resposta é não. O objetivo de construir esse projeto foi entender o que acontece por dentro. Porque quando você entende o pipeline, você consegue avaliar a melhor solução pronta que pode existir no mercado.

**[00:47]** Sem isso, qualquer ferramenta vai parecer muito mágica. E quando algo dá errado, você não sabe se o problema está na ingestão, no chunking, no índice, no retrieval, no re-ranking, no prompt ou até mesmo no modelo. Hoje, os providers já têm soluções prontas ou semi-prontas para esse tipo de problema. No Google Cloud, por exemplo, existe o Reg Engine dentro do Gemini Enterprise Agent Platform. A documentação posiciona o Reg Engine como um componente para construir aplicações com LLM usando o contexto aumentado com dados da empresa, incluindo etapas de ingestão, transformação, embedding, indexação, retrieval e geração. A própria documentação, depois se você dá uma olhada, mostra diversas fontes que você pode utilizar como arquivos locais, você pode pegar dados do Cloud Storage, dados do Google Drive, tudo isso colocar como fluxo de ingestão ali no seu pipeline.

**[01:51]** Falando de AWS, Amazon, ela tem o Amazon Bedrock Knowledge Basis. Então, ele permite integrar dados proprietários em aplicações generativas e recuperar informação relevante para responder às perguntas. A documentação, inclusive, atual, separa o Knowledge Basis em opções gerenciadas e Customer Managed. Na versão gerenciada, a AWS assume partes como injeção, Ingestão, indexação, armazenamento, retrieval, embedding, re-ranking e conectores para fontes como o S3, o SharePoint, o Confluence, o Google Drive, o OneDrive e também o Web Crawlers. Já na Azure, a Azure AI Search é uma peça muito forte se você quer utilizar a RAG.

**[02:43]** Por quê? Porque a documentação, inclusive, dá dois caminhos ali para a gente. O reg clássico, usando uma busca híbrida e uma parte de semantic ranking. E o agentic retrieval, que adiciona uma query planning com LLM, com múltiplas fontes, respostas estruturadas, citações e metadados ali na execução. Ela também tem um ponto ali em relação ao Azure AI Search, que ele serve como base, tá? para um outro serviço ali, que é o Foundry IQ, que é uma camada gerenciada de conhecimento para agentes. Então, a gente também tem aí, no caso, OpenAI. Na OpenAI, existe o File Search na Responsys API. Ela é uma ferramenta que é hospedada, que permite o modelo a buscar arquivos antes de gerar a resposta.

**[03:35]** Então, a documentação, se você olhar mesmo, ela fala o seguinte, tá? que em vector stores, onde você precisa de busca semântica e também keyword search sobre os arquivos que são enviados, você não precisa fazer essa implementação, vamos dizer, por conta própria. Então, existe isso no file search, nas responses APIs ali. Não sei se você conseguiu perceber o padrão, tá? O que a gente construiu manualmente, tá, nesse capítulo, vários providers tentam abstrair. Eles cuidam de partes do pipeline para você. Em alguns casos, eles cuidam da gestão, em outros cuidam do Vector Store, em outros oferecem uma busca híbrida, permissão, citação, ranking, etc. Isso, assim, é super ótimo para a produtividade.

**[04:23]** Se você precisa validar uma ideia rápida, talvez uma solução gerenciada faça muito mais sentido. Se, inclusive, por exemplo, a empresa já está toda na AWS, na Azure, no GCP, no Google Cloud, também pode fazer sentido aproveitar todo esse ecossistema. Agora, se o time também, inclusive, não quer operar um vector store, um pipeline de gestão, parsing... reindexação, conectores, o provider também pode reduzir muito, muito esse trabalho. Por outro lado... Quando você usa uma solução pronta, você ganha velocidade, mas pode perder um pouco de controle. Talvez você não consiga definir exatamente como o chunk é criado. Talvez você não consiga aplicar exatamente a lógica de query planner que a sua aplicação precisa.

**[05:11]** Talvez o debug seja um pouco mais limitado. Talvez o custo seja menos previsível. Talvez a gente tenha um lock-in forte. Ou seja, a gente fica ali preso, entre aspas, dentro daquela solução. Então, talvez a solução, inclusive, ela funcione muito bem no caso padrão, mas que fique muito difícil quando o seu domínio tem muitas regras específicas. Então, eu diria que esse tipo de coisa são soluções 80-20, que 80% das vezes essa parada vai funcionar, mas tem os 20% que o seu caso é tão específico que eventualmente essas ferramentas não vão atender você 100%. Então, a decisão não é simplesmente build é melhor ou buy é melhor, porque a gente sempre tem essa, build ou buy. Então, a decisão é quanto controle eu preciso, quanto tempo eu tenho, qual é a maturidade do time, qual é o risco do meu domínio, quanto eu preciso para debugar e quantas customizações o pipeline vai exigir.

**[06:18]** O RAG é uma feature auxiliar, uma solução pronta pode ser super suficiente. Agora, se o RAG for o coração do produto, talvez você queira mais controle. Se a base é simples, o provider pode acelerar. Se a base tem muita regra de permissão, versionamento, metadados específicos e diversos fluxos de aprovação, talvez uma implementação própria ou híbrida faça mais sentido. E existe também o meio termo. Você pode usar o provider para parte da solução e manter outra parte ali sob o seu controle. Por exemplo, você pode usar um search gerenciado, mas controlar o prompt final. Você pode usar conectores prontos, mas ter a sua própria camada de autorização. Você pode usar um vector store gerenciado, mas manter os logs e métricas do pipeline na sua aplicação.

**[07:09]** O ponto principal é que agora você consegue fazer essa avaliação com mais clareza. Porque a gente não está mais falando de RAG como uma buzzword. A gente viu as peças. A gente viu onde... a gente tem problemas de falha, a gente entendeu um pouco mais sobre custo, latência, tokens, filtros, reindexação, query planning, re-ranking. Então, quando você vai, por exemplo, para o Vertex AI Reg Engine, o Bedrock Knowledge Basis, o Azure AI Search, o OpenAI File Search ou qualquer outra solução, a pergunta não é, essa ferramenta faz RAG? A pergunta é, quais partes do pipeline ela resolve? Quais partes ela esconde? E quais partes eu ainda preciso controlar?

**[07:55]** Essa eu acho que é a mentalidade quando a gente está pensando em fazer arquiteturas de aplicações, por exemplo, nesse tipo de caso. Por quê? Porque quando a gente entende a ideia de forma geral, como você viu agora, o processo de implementação e quem você vai utilizar para fazer, daí já vai ser uma decisão, tanto técnica, mas também grande parte das vezes de negócio, de acordo com os contratos que a sua empresa tem com o provedor e coisas desse tipo. Então, no próximo vídeo, a gente vai fechar esse nosso capítulo com um checklist. A ideia é transformar tudo o que a gente viu em uma lista prática para decidir quando usar a RAG, quando não usar, quando construir, quando comprar.

**[08:41]** Quais perguntas precisam ser respondidas antes de levar isso aí para a produção? Então, vamos nessa.

---

← [Logs, tempos e resposta auditável](../m06-rag/fc11-m06-a33-logs-tempos-e-resposta-auditavel.md) · [Checklist arquitetural de RAG](../m06-rag/fc11-m06-a35-checklist-arquitetural-de-rag.md) →
