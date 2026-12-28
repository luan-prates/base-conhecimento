---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 10
titulo: "Postmortem Automático"
duracao: "08:30"
status: transcrita
conteudo_id: 18552
video_id: "f6ea0618-44fb-4de8-ac8a-b908f31e738a"
temas: []
---

# Postmortem Automático

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Kill Switch + Governance Cycle pt3](../m06-encerramento/fc15-m06-a09-kill-switch-governance-cycle-pt3.md) · [CleanUp (Removendo as faults)](../m06-encerramento/fc15-m06-a11-cleanup-removendo-as-faults.md) →

## Transcrição

**[00:00]** Vamos lá, pessoal. Agora vamos gerar aqui o nosso pós -mortem. Basicamente, o modelo de pós -mortem de direito consome audit logs, que os dados serão construídos. Incidente MCP audit log, timeline completa do incidente, prometer os MCP, métrica de impacto, error rate, calendário, ele vai inserir no calendário aqui algumas coisas para a gente com as datas do incidente, alguma coisa, e com a 8S MCP, que é o status atual do pod. Legal? O incidente aqui é só um exemplo de um pós -morte draft. E vamos lá fazer os nossos testes aqui para a pós -morte. Antes de iniciar, vamos dar uma olhada aqui no LingFuse, que estava dando problema na primeira demo. Agora a gente tem aqui tudo o que aconteceu naquele chat que a gente falou.

**[00:49]** Até a última parte aqui que eu pedi para ele gerar uma nota de documentação completa. Legal? Então a gente consegue ter um... um audit de ponta a ponta, o que o usuário fez, o que ele pediu, quais foram as tasks chamadas. A gente tem aqui, ó, quais foram as tasks que ele chamou. Então, temos tudo detalhado aqui do Endoleng Fuse. Isso é muito importante para a gente conseguir fazer auditoria, verificar quem que fez o quê e assim por diante, entendeu? Inclusive, a gente tem até identificado aqui quem que é o nome do nosso serviço que está rodando. Legal? Então, a gente tem isso tudo bem definido aqui. Combinado? Então, vamos voltar lá. Trocar o nosso agent aqui para o pós -mortem generator. Abrir uma nova abinha aqui, um novo chat. E vamos começar aqui.

**[01:34]** O objetivo nosso aqui é gerar um blameless aqui completo, baseado nos dados reais dos acidentes que acabamos de simular aqui. Legal? Então vamos lá. Gere um pós -mortem. Blameless para o incidente que acabamos de... Na verdade, vou pegar o chat antigo. Vamos pegar esse chat aqui. Vamos trocar aqui dentro do próprio chat para o Postmortem Generator.

**[02:24]** Vamos digitar aqui, nesse mesmo chat. Então, gere um post -mortem blameless para o incidente que acabamos de resolver. Use o audit log do incidentes MCP para construir a TimeLine Consulting o Prometheus para métricas de impacto e gere o pós -mortem completo com as nove ações.

**[03:24]** Nove ações. Obrigado. Obrigado. Vitórias. Vamos embora. Vamos ver o que ele vai fazer aqui pra gente agora. O bom é que a gente vai conseguir usar até o próprio histórico. Por que eu mudei pro chat, tá, gente? A gente consegue usar o próprio histórico do chat com o insumo de dados pra ele conseguir gerar esse pós-mortem. Entendeu? Então, basta trocar o agent ali em cima, ele vai continuar no mesmo chat, com o mesmo histórico de chat, para fazer a melhoria aí do pós-mortem. Pra fazer a melhoria não, né? Pra fazer a geração do pós-mortem pra gente. Combinado? Então isso é bem legal aí pra gente conseguir gerar um documento bem completo.

**[04:14]** Tá iniciando aqui a geração. Vou gerar um audit log, incidentes. Então aqui, ó. Primeiro a gente tá fazendo algumas coisas lá dentro do MCP get audit log. Ele já pegou um get audit log lá dos nossos incidentes. Incidentes MCP. Então ele pegou aqui um calendário. Search. Calendário event. Então ele está olhando aqui o calendário. Query range, query range. Ele está pegando algumas coisas aqui dentro do nosso Prometheus. Get Prometheus status post. Está pegando aqui algumas coisas do Prometheus. Está puxando aqui mais dados. Vamos esperar para ver o que ele está puxando. Não há alerta configurada no Prometheus. A gente não tem nenhum alerta configurado.

**[05:04]** Vou consultar o Homebook. Ele está consultando o Homebook lá. Os alertas parecem que não se aplicaram ali para o nosso API. Mas não tem problema. Ele consegue puxar outras coisas aqui para ele construir esse pós-mortem. No melhor dos mundos, esses alertas aplicados, ele conseguiria puxar e trazer esses dados lá pra gente. Entendeu? Então foi um incidente de P2. Crash no... Backoff, na API, dia 18 de junho de 2026, aí ele escreve aqui, resumo, 18 vezes, não vou ler tudo aqui, mas ele fala que no dia tal, aconteceu tal caos, tal coisa, no namespace tal, entrou em estado de crash loop backoff, afetando todos os pods do serviço, o incidente foi resolvido após a remoção da falha injetada propositalmente para fins de simulação.

**[05:58]** A duração foi 8 minutos, o impacto foi 100%, dos pods indisponíveis durante o crash do Backoff, afetando todos os usuários da aplicação API no ambiente staging demo. O impacto, aqui é uma timeline do que aconteceu, audit log, sistema demo, análise dos cinco porquês, que é os cinco Ws, né? Por que os pods entraram? Resposta, porque a aplicação falhava na legislação com o erro de ESC1, simples. Por que a aplicação falhava na inicialização? Resposta. E assim por diante. Aplicou os cinco dados. O que funcionou bem? Que o switch, governança de ações, o que poderia ter sido melhor? Tudo aqui, gente. A gente tem toda a descrição certinha do que aconteceu e do que a gente...

**[06:46]** do que aconteceu durante esse incidente. Ele gerou tudo automático. Imagina você digitar essa verificação toda. Entendeu? Então, fazer uma análise aqui rápida. Vamos ver aqui o porquê. Quê porquê. Por que a simulação foi devidamente documentada e comunicada? Não foi. Porque o processo de gerenciamento de simulações de falhas não inclui requisito obrigatório de documentação e assim por diante. E aqui a causa raiz. Porque não existe processo formal de simulação de falha. Resposta e assim por diante. Vocês vão conseguir simular isso aí também e ver funcionando. A gente vai conseguir verificar aqui no LengthFuse também, essa geração do nosso post-mortem aqui.

**[07:37]** Deixa ele iniciar aqui o LengthFuse. Está em loading aqui, vamos esperar um pouquinho para ele carregar a tela. Ok, carregou aqui. Vamos ver lá na última resposta. A gente tem aqui... gerar um post-mortem, que foi a que eu fiz, né? E aqui embaixo a gente tem o post-mortem gerado. Deixa eu descer aqui um pouquinho. Aqui, ó. Temos aqui o nosso post-mortem gerado. P2, Crash Look Back Off, a aplicação tal, e assim por diante. Tem aqui toda a documentação feita também dentro do nosso Langfuse, tá? Então, tudo está sendo enviado lá para o Langfuse fazer a documentação disso e o rastreio também.

**[08:25]** ponta a ponta das coisas que estão acontecendo. Ok?

---

← [Kill Switch + Governance Cycle pt3](../m06-encerramento/fc15-m06-a09-kill-switch-governance-cycle-pt3.md) · [CleanUp (Removendo as faults)](../m06-encerramento/fc15-m06-a11-cleanup-removendo-as-faults.md) →
