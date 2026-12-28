---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 13
titulo: "Observabilidade de Agentes pt3"
duracao: "07:57"
status: transcrita
conteudo_id: 18530
video_id: "b8dbcb77-3387-44bd-a7cf-82650dd1293c"
temas: []
---

# Observabilidade de Agentes pt3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [Observabilidade de Agentes pt2](../m04-monitoramento-observabilidade/fc15-m04-a12-observabilidade-de-agentes-pt2.md) · [Introdução](../m05-resposta-a-incidentes/fc15-m05-a01-introducao.md) →

## Transcrição

**[00:02]** Ok, pessoal, temos aqui o OpenWebWire de volta. Não sei o que ocorreu aqui, eu precisei reiniciar os pods aqui, tanto do próprio OpenWebWire quanto do MCPO. Aparentemente travou mesmo, falta de memória, mas memória no sistema, né, que está rodando localmente aqui dentro do nosso cluster. Mas estamos de volta aqui com ele. Vamos fazer o último teste aqui, ver se ele vai aguentar, né. Ah, ele me deu a resposta. Então aqui, ó, nem precisava fazer outro teste. Ele conseguiu me dar a resposta. Então, eu perguntei aqui quais os bots dentro do meu SP de observabilidade. Ah não, isso aqui foi a parte de status. A gente quer saber o duration aqui. Qual é o valor do duration em milissegundos no meu sistema Web API?

**[00:50]** Então, a gente tem o resultado mediano por segundo. A gente consegue fazer o troubleshooting de todo o sistema aqui. A análise mediana, aproximadamente 4 a 7 milissegundos. que meu sistema está respondendo, e faixa observada entre 2 e 7 minutos da maioria dos pontos, status e assim por diante. Ele consegue te dar uma análise completa usando as tools aqui da parte do Prometheus, tá? Que faz a consulta aí de tempo e isso assim por diante, tá? E aqui no Prometheus a gente tem uma... Eu preparei umas queries aqui pra gente olhar, que é de milissegundos, tempo que está sendo respondido, etc. Então aqui um P99 do meu serviço, tá? Served Racial Milliseconds Bucket. Então aqui a gente tem um P99, a gente consegue ver aqui o tempo em milissegundos que o serviço está sendo retornado, tá bom?

**[01:42]** Então essa faixa aqui embaixo são os GETs que a gente está fazendo e aqui algumas coisas que estão rodando lá também. E assim por diante. A gente consegue ver tudo aqui por dentro do Prometheus, tá? Claro que é bom vocês explorarem as queries, como funciona, etc. Pra gente ver as coisas aqui internamente. Aqui a gente consegue pegar os requests ativos, que estão rodando lá agora, tá vendo? Então, o próprio OpenTelemetry faz esse envio aqui pro Prometheus e a gente consegue ver essas verificações. E a gente consegue ver até os erros 500 que dão nos serviços. Claro que eu acredito que a gente não teve nenhum erro 500 aqui.

**[02:28]** Então, não achou nada aqui na quantidade de tempo. Vamos colocar aqui mais tempo. Uma hora. Uma hora é pouco ainda, né? Mas a gente não teve nenhum erro 500. Então, 5 horas. Não conseguimos puxar nada. Então, a gente não teve nenhum erro 500. E a gente consegue ver essas partes aqui, tá? através dessas chamadas. Chamadas não, né? Através lá da observabilidade que a gente preparou lá no começo da aula, passando aqui pelo OpenTelemetry e mandando, descarregando dentro do Prometheus para a gente conseguir ver essas telas. E com a AI a gente consegue coletar no MCPCF do Prometheus e entregar todo esse troubleshooting aqui para a gente. Ok? E, por último, essa última consulta que a gente fez, a gente tem aqui o...

**[03:17]** Quero saber o duration em vídeos seguros do meu sistema API. A gente tem aqui a geração, que é o evento, que eu fiz a pergunta, e o generation. Aqui ele está como não, porque deu uma travada lá no LightGLM, mas a gente consegue tentar puxar aqui de novo. Vamos tentar puxar de novo. Tomara que não trave, né? E vamos ver se ele vai mandar lá para o Power BI. Pode acontecer essas falhas, tá, gente? Aqui o ambiente de teste, o ambiente local. A máquina acaba que não vai aguentar muita pancadaria aqui. Mas em um ambiente um pouco mais parrudo, em nuvem, etc., AWS, Azure, GCP, você consegue ter esses recursos com mais abundância e evitar esses travamentos. Vamos ver aqui no tracer. Ele já viu o primeiro tracer, que foi a pergunta que eu fiz. Então, assim que ele terminar de fazer a resposta, ele vai passar naquele outlet.

**[04:05]** O outlet vai mandar o tracer final, que vai ser a resposta do LLM. Vamos ver. Ele aqui já pegou, fazendo aqui algumas queries tool. Ele tá pegando alguns dados aqui. Query range. A gente consegue ver até a query que ele tá usando, tá vendo? Instagram, vamos testar essa query. Ele que montou essa query, tá? O próprio LLM que fez a montagem dessa query. Ó, conseguiu pegar, tá vendo? Instagram quality. A gente consegue ver aqui. Dá pra ver até no gráfico aqui também. Ó, agora ele conseguiu retornar sem travar. Então aqui a gente tem um P50, P90, tudo aqui certinho, igual a gente tinha no outro chat lá que respondeu, que travou, mas agora a gente tem o tracing disso.

**[04:53]** Isso aqui é todas as tools que ele chamou, está tudo aqui descrito, não está formatado, podemos entender lá dentro do próprio exporter que a gente criou lá de funções, como que a gente pode formatar isso. Combinado? Então a gente vê toda a stack aí funcionando de ponta a ponta, pessoal. Demos aqui, o roteiro prático, que é implementar e definir SLO, subir stack, conversar com cluster, a gente conseguiu passar por tudo isso, por todas essas demos que a gente fez, tá? Então, sugiro que vocês façam todas elas, montem o ambiente de vocês localmente, façam os testes, se vocês não conseguirem rodar o modelo local, vocês podem... ter acesso a alguma API paga, assim por diante, para vocês conseguirem fazer esse teste, ou fazer através lá até do OpenCode lá também, tá? O OpenCode você consegue fazer todas as configurações que eu fiz usando o modelo deles lá do OpenCode Go.

**[05:50]** Só queria demonstrar para vocês aqui como usar o Light LLA. Mas o OpenCode vai fugir muito disso, não. Você vai subir sua infraestrutura, vai configurar os MCPs e ele vai usar o MCP do mesmo jeito que usou aqui, ok? Aqui é um resuminho do módulo 3, então a gente definiu essa linha SLA, SLA e derivamos o erro budget com a SQL que a gente criou lá na primeira aula, no primeiro módulo, mapeamos aqui o foregain designers, que a gente já definiu todos eles aqui nessa aula, instrumentamos o nosso serviço API com o OpenTelemetry via prompt, a gente criou o serviço todo via prompt ali. Exploramos consultas conversacionais com Natural Language, que transformou a minha linguagem natural em PromQL. Então, esse PromQL aqui basicamente é a linguagem que a gente usa no Prometheus.

**[06:39]** Ele conseguiu traduzir a linguagem natural para fazer um PromQL, como se fosse um SQL lá dentro do Prometheus. Ok? Conectamos MCP Server, K8s mais Prometheus, tá bom? Observando os LLMs aqui com o LinkFuseFilter, mandando os dados para lá. com as duas pipelines de trace aqui. Pipeline de inbound, que é a pergunta, pipeline de outbound, que é a entrega. Então, no próximo módulo, o que a gente vai falar? Workflow de troubleshoot assistido, um agent diagnóstico via MCP, então a gente vai criar um agent aqui para diagnosticar problemas na ferramenta. A gente vai criar um runbook via RAG, então a gente vai subir um banco de dados de vetores para gerar a RAG daquele runbook que a gente criou lá na primeira aula. A gente vai ter um chatops com copilotos aqui, e vão ter os pós-morte emblemas automáticos, a gente vai gerar isso de maneira automática, ok? Tudo usando o OpenAI aqui, que é essa interface que a gente já subiu. Legal?

**[07:37]** Então, obrigado pessoal, a gente já falou desses estudos aqui, nos vemos nas próximas aulas, que a gente vai colocar, vamos desenvolver aí, a resposta de incidentes com IA agora, usando tudo que a gente já criou até o momento. Então, obrigado por terem assistido até agora, e um abraço até o módulo 4.

---

← [Observabilidade de Agentes pt2](../m04-monitoramento-observabilidade/fc15-m04-a12-observabilidade-de-agentes-pt2.md) · [Introdução](../m05-resposta-a-incidentes/fc15-m05-a01-introducao.md) →
