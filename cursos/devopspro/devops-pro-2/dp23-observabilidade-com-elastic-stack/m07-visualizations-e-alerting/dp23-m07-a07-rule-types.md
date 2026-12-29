---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Visualizations e Alerting"
aula: 7
titulo: "Rule Types"
duracao: "05:28"
status: transcrita
conteudo_id: 1546
video_id: "d8323e5f-c875-45e8-bc83-193b7e8b9c63"
temas: []
---

# Rule Types

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Visualizations e Alerting](dp23-m07-visualizations-e-alerting.md)

← [Kibana Alerts (Rules and Workflow)](../m07-visualizations-e-alerting/dp23-m07-a06-kibana-alerts-rules-and-workflow.md) · [Create Rule](../m07-visualizations-e-alerting/dp23-m07-a08-create-rule.md) →

## Transcrição

**[00:02]** Fala pessoal, bem-vindos a mais uma aula. E nessa aula nós falaremos quais são os tipos de rules que podem ser criadas dentro do Kibana para nos auxiliar na questão de alert e notificações. Perfeito. Primeiramente é importante ressaltar, novamente, que o Elastic Stack não é exclusivo para o caso de uso de observabilidade. Ela possui dois outros casos de uso muito fortes, que são Search, principalmente Vector Search, Machine Learning, AI, está sendo bem utilizado nesse tipo de caso de uso, e Security. Ou seja, também temos rules para esses tipos de casos de uso, principalmente para Security, onde nós temos várias rules que podem ser criadas automaticamente para diferentes casos de uso referentes a Security. Porém, como o foco do nosso curso aqui é Observability, a gente vai focar nos rule types exclusivos do caso de uso de Observability, perfeito? Então vamos lá.

**[00:56]** Vamos analisar que tipo de rules que nós podemos utilizar aqui. Essas duas primeiras não serão abordadas porque elas exigem licença enterprise, a mesma coisa vale aqui para a última, tá bom? Então vamos lá. A gente tem, por exemplo, custom threshold, tá bom? Que a gente pode definir um valor e a partir desse threshold, que é o mais comum, então, por exemplo, 90% de CPU, 85% de uso de memória. Esse custom threshold vai acionar a nossa rule a partir do momento que esse threshold for atingido. Legal. A gente tem outros tipos de rules também. A gente tem integrated docs. A gente não vai explorar tanto ela porque ela está muito relacionada a dataset quality. Que é justamente aqueles campos ignored que eu tinha mencionado anteriormente quando nós estávamos mexendo na aba de streams dentro do Kibana.

**[01:43]** Tá bom? Mas aqui, por exemplo, elasticsearch query. Vamos supor que nenhuma dessas... rules built-in, elas estão atendendo o meu caso de uso. Então a gente tem essa Elasticsearch Query justamente para fornecer mais flexibilidade para que, caso você tenha algum caso de uso muito específico, você mesmo pode criar a sua query e definir quais serão os seus thresholds necessários para dar match e executar um alerta e uma ação em cima desse alerta criado. Beleza? Corta. Nós também temos a rule de error count threshold. Essa já é muito útil, principalmente para o nosso contexto de APM, que é justamente a gente vai definir um threshold máximo para a quantidade de erros numa transação.

**[02:29]** E a partir do momento que esse threshold for atingido, a gente quer receber uma notificação. A gente também tem a questão de fail transactions rate threshold. Isso também é muito útil para transações que falharam, então a gente pode também utilizar nesse mesmo contexto do APM. A gente tem de inventory metrics, tá bom? Então, métricas aqui de inventário, então, nossos pods do Kubernetes, nossos hosts mesmo lá do nosso Node Kubernetes. Então, se teve, por exemplo, alto uso de CPU, não necessariamente Node, mas um pod do Kubernetes, ou se teve muita utilização de memória, tudo isso a gente pode também fazer isso via Inventory Metrics. A gente também tem Log3Shows, que também é muito útil, por quê? Vamos supor que a gente está monitorando a quantidade de log errors que estão acontecendo na nossa aplicação.

**[03:17]** E a partir do momento que essa quantidade de log errors passe um threshold que eu defini, eu gostaria de ser notificado porque provavelmente a minha aplicação não está se comportando como esperado. Então a gente também tem o metric threshold, que é algo mais genérico, não necessariamente focado apenas em métricas de infraestrutura. Então esse metric threshold poderia ser muito útil, por exemplo, para os dados que estão sendo coletados do Kafka e do Postreverse. Esse tipo de cenário também seria muito proveitoso. E a gente também tem a questão da latência. Então a gente pode gerenciar aqui o response time das nossas transações que estão acontecendo no APM. Então tem diversos tipos de rules para diferentes tipos de casos de uso, abordando desde o mais simples até o mais complexo. Isso nos dá uma gama de possibilidades para que a gente possa utilizar aqui e explorar todas essas funcionalidades aqui no Kibana.

**[04:06]** A gente também vai, na nossa última aula... A gente vai trabalhar com um bônus, que é justamente algumas rules focadas em monitoramento também, só que monitoramento da própria Elastic Stack. Legal? Isso a gente vai abordar depois. Perfeito. Vamos lá só dar uma olhada aqui na UI pra ver como que é isso daqui. Onde será que eu consigo ver essas minhas rules? Tem dois jeitos. O melhor é você vir aqui em Stack Management. E aqui você vai ver Rules. Aqui a gente vai ver que nós não temos nenhuma rule no momento. Mas a gente poderia vir aqui em Create Rule, e você vai ver todas essas opções que eu mencionei anteriormente. Então, se você clicar aqui, por exemplo, em APM, ele já vai filtrar por todas as rules relacionadas a APM. APM é uma norma que nós não vamos abordar por conta que é relacionada a Machine Learning, mas aqui, por exemplo, Error Count Threshold, Fail Transaction Rate Threshold e Latency Threshold, exatamente as mesmas que a gente mencionou anteriormente.

**[05:01]** A mesma coisa a gente poderia ver aqui em Infrastructure, de Metric Threshold e de Inventário. Aqui em Observability, no geral, nós temos Custom Threshold. E a questão de logs, a gente também tem o Log Threshold para esse Log Error Rate, por exemplo. Então, pessoal, a gente vai estar explorando nas próximas aulas como criar essas rules e como aplicá -las para o nosso caso de monitoramento da nossa aplicação e do nosso ambiente Kubernetes. Tá bom? Aguardo vocês na próxima aula.

---

← [Kibana Alerts (Rules and Workflow)](../m07-visualizations-e-alerting/dp23-m07-a06-kibana-alerts-rules-and-workflow.md) · [Create Rule](../m07-visualizations-e-alerting/dp23-m07-a08-create-rule.md) →
