---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Introdução a Elastic Stack e Observabilidade"
aula: 3
titulo: "Elastic Stack Platform"
duracao: "06:04"
status: transcrita
conteudo_id: 1498
video_id: "9de36188-c6a8-46bd-a427-8f6ff66aed1c"
temas: []
---

# Elastic Stack Platform

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Introdução a Elastic Stack e Observabilidade](dp23-m01-introducao-a-elastic-stack-e.md)

← [Três Pilares Observabilidade](../m01-introducao-a-elastic-stack-e/dp23-m01-a02-tres-pilares-observabilidade.md) · [Elasticsearch](../m01-introducao-a-elastic-stack-e/dp23-m01-a04-elasticsearch.md) →

## Transcrição

**[00:03]** Fala pessoal, bem-vindos a mais uma aula. Nessa aula abordaremos o que de fato é Elastic Stack e como ela vai se aplicar nesse nosso contexto de observabilidade. Vamos começar com primeiramente a definição que é dada pela própria Elastic para a Elastic Stack. A Elastic Stack é uma plataforma de busca e análise em tempo real, baseada em um banco distribuído de busca e vetores com uma engine de analytics de alta performance, que permite indexar, buscar e analisar desde bilhões de logs até vetores para aplicações de observabilidade, segurança, AI e em escala de petabytes. Então, eu quero explicar de uma maneira um pouco mais simples nesse contexto. A Elastic Stack é um conjunto de componentes, um conjunto de ferramentas, que vai te permitir ter uma integração end-to-end de três principais soluções.

**[00:53]** Search, Observability e Security. Search, nesse caso, é muito mais voltado hoje para um tema que está em alta no mercado, que é a questão de AI, RAG e busca vetorial. Então, a Elastic Stack possui diversos recursos e features voltadas para essa área e funcionar como um banco de dados vetorial. Tem a questão de security, então ela possui diversas integrações com diversos componentes de segurança, como firewall, dispositivos de rede, e armazenar todas essas informações, até mesmo soluções de endpoint security, para a questão de detecção de malwares, detecção de anomalias, e trabalhar em cima desses dados de segurança para esse contexto. Mas aqui a gente vai focar aqui, de fato, na solução de observability.

**[01:39]** A Elastic Stack vai permitir com esses componentes, considerando primeiramente as integrações, que vão estar vinculadas com um componente chamado Elastic Agent, que a gente vai estar explicando nas próximas aulas, ele te permite, com várias integrações built-in, como, por exemplo, coleta de métricas e logs de cluster Kubernetes, coleta de instrumentação de aplicações Python. Então, com essas integrações aqui, a gente vai permitir a coleta de logs, métricas e traces de diversas aplicações e componentes de infraestrutura. E armazenar todos eles no coração da nossa stack, que seria o Elasticsearch, que é justamente a nossa base onde todo o coração da nossa ferramenta funcionará, porque é ela que te permite ter essa questão da escalabilidade em questão de petabytes, é ela que te permite indexar esses dados, e que vai ser o nosso sistema de busca, então todo o nosso core...

**[02:34]** Aqui, voltado à observabilidade, vai funcionar em cima da nossa base de dados, que é o Elasticsearch. E por cima do Elasticsearch, a gente vai ter ainda o nosso Kibana. O Kibana seria a nossa UI, Seria a nossa camada gráfica ali interagindo com o Elasticsearch. E ele vai nos permitir tanto a questão de criação de visualizações, dashboards, mas até mesmo fazer o gerenciamento de toda essa nossa stack de maneira centralizada numa única UI. Tanto das integrações, tanto do Elasticsearch por si só. E esse stack, com o conjunto de todos esses componentes, vai te permitir, por exemplo, ter a criação de dashboards, fazer analytics, criação de alertas e visualizations. Tudo dentro de uma única plataforma. A maior vantagem disso... Muitas soluções de mercado possuem, por exemplo, uma ferramenta para armazenar métricas, outra ferramenta para armazenar logs, outra ferramenta para armazenar traces e uma ferramenta ainda terceira, que seria a de dashboards, onde essas informações tentariam ser correlacionadas.

**[03:33]** Aqui o legal é que você não precisa de diferentes componentes, o que torna muito difícil a questão de correlação desses dados. Com o Elastic Stack a gente tem uma única stack. Todos os dados vão estar armazenados no mesmo local que, no caso, é o Elasticsearch. Eles já vão estar previamente mapeados justamente para facilitar a questão de correlação dessas informações. A gente vai estar passando por isso, que seria a nossa questão do ECS, Elastic Common Schema. Então, todos esses dados que vão ser armazenados, eles vão estar previamente mapeados para que... possibilite a correlação deles, tanto dos traces, tanto dos logs dentro das métricas, justamente para que nós possamos chegar numa análise de causa -riga de forma muito mais efetiva e simples. Então, ter todo esse poder de uma stack unificada e ter todas essas informações armazenadas no mesmo local vai facilitar e muito a questão de como nós vamos aplicar os conceitos da observabilidade no nosso ambiente.

**[04:28]** Eu gostaria de mostrar aqui um pouco para vocês como seria a cara aqui da nossa UI do Kibana, que é justamente a ferramenta de gerenciamento. Eu ainda vou passar por mais detalhes mais a fundo nas nossas próximas aulas, mas só te explicando que ela possui aqui a questão de search. Então aqui a gente vai ter o Playground para brincar com... com RAG, com busca de dados vetoriais, a gente vai ter questão de criação de sinônimos. Então, a gente tem bastante aplicações aqui voltadas para essa área, da mesma forma como a gente também tem para security. Então, vindo aqui, a gente vai ter diversas questões de attack discovery, findings, criação de cases, exploração de anomalias, exploração de timelines em hosts, criação de endpoints, tudo isso aqui de forma unificada. E justamente o nosso ponto mais importante que é a questão de observability, onde a gente vai ter aqui... definição de SLOs, criação de cases, fazer análises de logs, detecção de anomalias, detecção de métricas de infraestrutura.

**[05:24]** Detecção aqui no caso dos serviços e dos traces, Synthetics Monitoring, que também é um plus voltado à questão de observability, e User Experience. Então a gente tem diversos componentes aqui que vão nos possibilitar trabalhar com todo o ecossistema de observabilidade numa única stack. Vamos abordar... a explicação mais detalhada de cada um desses próximos componentes nas próximas aulas. Então, Elasticsearch, Kibana, Elastic Agent e Integrations, tudo isso será explicado de maneira clara e objetiva para que vocês tenham um entendimento dos principais componentes e como eles se integram nessa plataforma que é a Elastic Stack. Aguardo vocês nas próximas aulas.

---

← [Três Pilares Observabilidade](../m01-introducao-a-elastic-stack-e/dp23-m01-a02-tres-pilares-observabilidade.md) · [Elasticsearch](../m01-introducao-a-elastic-stack-e/dp23-m01-a04-elasticsearch.md) →
