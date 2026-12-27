---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 5
titulo: "Demo Prática pt2"
duracao: "11:34"
status: transcrita
conteudo_id: 18544
video_id: "46114c91-d81c-4126-8c51-3568ec014e4d"
temas: []
---

# Demo Prática pt2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Demo Prática pt1](../m06-encerramento/fc15-m06-a04-demo-pratica-pt1.md) · [Demo Prática pt3](../m06-encerramento/fc15-m06-a06-demo-pratica-pt3.md) →

## Transcrição

**[00:00]** Enquanto ele processa aqui, eu vou dar um pause no vídeo aqui para a gente não ficar olhando para essa tela o tempo todo. Ó, já começou inclusive. Vou injetar a falha do tipo ONQ no deploy API e simular o esgotamento de memória. Vamos ver. Olha lá, falha injetada com sucesso. Acabou de injetar a falha lá dentro. Agora ele está verificando o status do deploy. Então ele já está fazendo isso para mim. Perfeito, foi aplicada. Então... Tool Investigate Pod. Então ele está investigando o pod ali. Vou verificar os eventos do MSpace e descrever o deployment para o estado atual. Então ele injetou a falha e agora ele já está fazendo algumas descrições aqui do que está acontecendo lá dentro do nosso cluster nesse momento.

**[00:48]** Ok? Vou criar um evento no calendário para registrar aqui esse incidente de demonstração. Olha que legal. O próprio OpenABY decidiu usar o próprio calendário dele. para inserir um evento de demonstração. Que legal isso aqui. Você pode pedir para ele guardar aqui dentro do calendário o que aconteceu. Então se a gente vier aqui em calendário, no cantinho, aqui ó, o nosso evento aqui, na data de hoje. Como que a gente consegue ver? Aqui ó, SRE Health Check. Na verdade, hoje é dia 17. Hoje é dia 17. Então a gente tem aqui um evento no calendário, ele registrou no dia 18, era para registrar no dia 17, mas tudo bem, aqui ó, Medium OmniQ.

**[01:39]** Mas ele registrou aqui, que é aquele chat que a gente está falando lá agora, não é aquele chat na verdade, esse chat que a gente está falando aqui, ele registrou Medium OmniQ IPPI 2026 .06 .18. Não sei te falar, não sei falar para vocês, mas ele... Achou que hoje era dia 18, mas hoje é dia 17. Mas tudo bem. A gente sabe que ele tem essa possibilidade. Ele consegue inserir aqui no calendário o problema. Está vendo? Inclusive, ele consegue até mostrar para você o que aconteceu, algumas coisas do incidente, descrição. A gente consegue ver isso aqui tudo no calendário. Legal? Ah, é porque está em UTC. Explicado. Nós somos 9 horas agora. Então, em teoria, é meia -noite. Então, ele registrou como 2026 -06.

**[02:26]** 18, porque já passou de meia -noite no ambiente do servidor. Mas não tem problema, tá? Ele tá achando que hoje é amanhã. Por causa que ele tá no horário de UTC e não UTC -3, que é o horário do Brasil. Tá bom? Então ele já registrou todo esse calendário aqui certinho pra gente. Vamos voltar aqui pro nosso chat e ver o que ele disse. Simulação, falta injetada. Ele injetou, lembra que o... O pod afetado foi esse. Aqui está o status dele. O ACID code 137, onde o container está reiniciando em loop. O deploy status tem dois de três pods disponíveis. Então, os dois pods que estavam lá, eles não morreram.

**[03:14]** Mas tem um lá com problema. Esse terceiro pod aqui, que ele injetou o erro para a gente. Ok? Agora a gente consegue ver que ele tá acontecendo esse loop backoff aqui agora, tá bom? Que ele tá com crash loop backoff, Porque a gente injetou aquele OOMK deles lá, ok? Pode OOMK eles, tá? Da state terminate, e este vai ficar assim por diante, Ele vai ficar iniciando e terminando, Iniciando e terminando com o problema lá. Aqui é o evento Kubernetes, comprovamento observado, um evento criado, Que é interessante para a gente conseguir colocar um calendário, Eu acredito que é possível até compartilhar um calendário, E a gente colocar aqui, calendários, A gente pode criar um aqui, vamos colocar aqui, teste, criar.

**[04:06]** A gente pode ter a possibilidade de compartilhar esse calendário. Só não me recordo aonde aqui. Mas a gente consegue colocar aqui um calendário e Ir registrando alguns tipos de eventos aqui. Legal, isso é bem bacana para a gente conseguir ir acompanhando também Através de chat o que está acontecendo no nosso ambiente. Então, o próximo passo aqui que a gente vai fazer, Eu até sugeri aqui como o próximo passo. Mas o próximo passo é diagnosticar via chat. Inclusive, ele já diagnosticou para a gente, Mas vamos digitar aqui o pedido para diagnóstico para ele, tá? Então, os pods Do app-API estão com problemas. Diagnóstico. Diagnóstico. Diagnóstico.

**[05:01]** Verifique o Status dos pods. Os eventos, os logs e as métricas. Consulte a Knowledge Base Para Um Book Relevante. Vamos mandar esse prompt para ele aqui agora. E assim que ele processar, que ele vai dar o processamento um pouco mais lento, Porque o nosso contexto já está bem grande, eu retomo aqui o vídeo.

**[05:55]** Ok, iniciou aqui o processo. Começou a fazer algumas chamadas de tools aqui já. Então, agora ele está investigando o pod problemático, Para ver detalhes dos logs dele. Então, ele já identificou qual é o pod. Ele fez um get aqui, já conseguiu pegar os dados certinho lá dentro do Kubernetes. Está investigando o pod. Vamos Ver o que mais que ele tem. Agora, ele está vendo aqui algumas coisas dentro. View, knowledge file. Então, ele está olhando algumas coisas aqui dentro do knowledge base. Então, ele fez um view, knowledge file aqui.

**[06:42]** Perfeito, encontrou o runbook. Leu o conteúdo completo. Então, ele está lendo o conteúdo do lado do nosso runbook. Está dando um get top resource consumer. Ele está olhando algumas coisas aqui lá dentro do Nosso Prometheus, tá? Então, aqui ele conseguiu fazer um diagnóstico para a gente, ó. Temos aqui os três pods, Tá? Aqui tem a quantidade de restarts que ele fez, tá tudo aqui. O problema é identificado. Tem um pod que está em crash loop backoff devido a OOMKiller. Os eventos mais relevantes para o pod problemático, então aqui estão alguns eventos que foram relevantes para ele aqui.

**[07:29]** Os logs, então aqui os logs estão vazios, o que indica que foi morto muito rápido, então nem gerou log, então nem gera log para a gente, porque o pod ele nasce e morre rapidamente. E aqui alguns detalhes técnicos do problema. Então, last state terminate, reason, OOM-liquid, exit, untrace set. Então a gente tem uns problemas aqui. Problema crítico, pode ter um limite de memória de apenas 5 megas, enquanto o deploy original deveria ter 512 megas. Isso foi confirmado pelo ambiente crash loop inject true. A gente tem essa variável lá, que está presente no container. Então, aqui algumas métricas de uso, deployment version e assim por diante.

**[08:15]** Aqui o limite de memória detectado, o homepage consultado. Segundo o homepage, a Omnicare technology base. A gente tem lá todos os detalhes. A gente consegue ver aqui o homepage. Está aqui certinho. Sintomas confirmados. Pode estar os mortos Omnicare. Contagem de restart está aumentando. Prometer os alertas esperados. Error rate e pode restart rate behind. E essa ali é a violação, disponibilidade pode cair abaixo de 99,9%. Então isso aqui é o que a gente pode atingir com esse problema. Análise da situação atual, te dá a tua análise completa aqui. Recomendação de mitigação, baseada no Runbook. Então ele usou o Runbook que a gente criou lá na base de conhecimento para fazer a análise da recomendação de mitigação aqui.

**[09:07]** que é basicamente dar um CUP CTL aqui, set resource e assim por diante, demo, e trocar os limites dele aqui, ok? Então, follow-up após resolver, para a gente verificar, o SLO aqui de novo, SLO afetado, e a conclusão. Diagnóstico final, o pod tal está com crash devido a um evento de onDQ causado por limite de memória de 5 MB para fins de demonstração. Então aqui está bem claro que a gente está demonstrando. Claro que se fosse uma situação real, não estaria escrito para fim de demonstração. Ação necessária. Remover fault usando o remove fault. Ou ajustar os recursos de deployment para valores adequados. Claro que a gente não vai usar o remove fault aqui. Vamos pedir para o nosso Kubernetes fazer esse ajuste para a gente.

**[09:58]** Então diagnosticamos. Agora a gente vai registrar uma ação aqui. Vamos lá. O bug rate é high, então a gente sabe que essa é uma situação de high para a gente, é um problema que está fora, um serviço que está fora do ar. Mesmo que o namespace esteja no demo app, força o módulo Copilot aqui a mostrar o fluxo completo da aprovação. Vou pedir para o modelo aqui para registrar uma ação como pendente. Então vamos lá. Registre a Ação de holding start Como ação Pendente no Incidentes MCP.

**[10:57]** Blast radius High Justificativa. OOM Key Liddy com Serviço indisponível. SLO violado. Então nós estamos aqui pedindo para ele fazer um Registro aqui para a gente do que aconteceu. Vou mandar isso aqui para ele.

---

← [Demo Prática pt1](../m06-encerramento/fc15-m06-a04-demo-pratica-pt1.md) · [Demo Prática pt3](../m06-encerramento/fc15-m06-a06-demo-pratica-pt3.md) →
