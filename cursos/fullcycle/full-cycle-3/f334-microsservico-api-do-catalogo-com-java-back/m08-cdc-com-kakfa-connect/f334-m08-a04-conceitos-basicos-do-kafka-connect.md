---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "CDC com Kakfa Connect"
aula: 4
titulo: "Conceitos básicos do kafka connect"
duracao: "05:34"
status: transcrita
conteudo_id: 11220
video_id: "b65fa2ba-1fc7-4e8e-891c-73025c161348"
temas: []
---

# Conceitos básicos do kafka connect

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [CDC com Kakfa Connect](f334-m08-cdc-com-kakfa-connect.md)

← [Rodando kafka com docker](../m08-cdc-com-kakfa-connect/f334-m08-a03-rodando-kafka-com-docker.md) · [Rodando kafka connect com docker](../m08-cdc-com-kakfa-connect/f334-m08-a05-rodando-kafka-connect-com-docker.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje é uma aula rápida, onde eu gostaria de introduzir os conceitos básicos do Kafka Connect, que a gente vai ver aí na hora de configurar o mesmo no nosso ecossistema. Então, bora lá, vou tirar um pouquinho de zoom, trazer esse cara aqui mais pertinho. O Kafka Connect tem basicamente essa anatomia aqui, tá vendo? Então, o Kafka Connect é um componente disponibilizado aqui pela Confluent, que faz parte do ecossistema Kafka.

**[00:46]** Onde esse componente é focado em ser um hub de dados, entre aspas. O papel dele é conseguir se plugar a fontes de dados, para extrair esses dados de algum lugar, enviar para o Kafka e também disponibilizar uma forma de pegar esse dado que ele extraiu e jogou no Kafka, de consumir esse dado e jogar em outro lugar. Basicamente, os seus componentes principais é o próprio Kafka Connect e os connectors, que são divididos entre dois. Os connectors de entrada, que são os data sources, e os connectors de saída, que são os sinks, que são termos muito comuns, na verdade.

**[01:40]** Como que funciona na prática? Vamos aqui para um exemplo, e um exemplo do que a gente vai estar trabalhando na aula. A gente vai fazer a introspecção em bancos relacionais, talvez até não relacionais, eu não sei todos os bancos, mas Oracle, MySQL, não são relacionais, eu sei que funciona e é muito utilizado.

**[02:25]** Ele se conecta nesses bancos e faz o famoso CDC, o Change Data Capture, extrai essas informações, envia para o Kafka, para os tópicos configurados e deixa disponível aqui no Kafka. No caso, aqui só demonstrando uma arquitetura completa, é possível que a gente conecte conectores do tipo sink, como por exemplo, um conector do Elasticsearch, para receber esses dados e fazer a ingestão desses dados no Elasticsearch, sem que passe por uma aplicação. E nesses conectores do tipo sink, claro, é possível configurar um nível de tolerância a falhas, configurar o DLQ, ou então configurar para pausar o processamento caso haja algum erro, configurar aqui, ele tipo de tolerância a falha.

**[03:20]** No nosso caso, na nossa aplicação, a gente não vai ter um conector, aqui basicamente o que a gente vai ter, deixa eu fazer aqui rapidinho, é a gente vai ter a nossa aplicação, API do catálogo, catálogo, que vai se plugar direto no Kafka, deixa eu colocar aqui mesmo, e ela vai ser o listener aqui desse tópico que vai ser populado pelo Kafka Connect através do Devision, a gente não vai usar o sinks aqui, porque a gente vai estar usando um banco relacional, uma dinâmica diferente do banco que a gente está extraindo, que no caso é um banco relacional, um MySQL, então a gente vai fazer um esquema mais prático aqui para a gente, basicamente o catálogo consome as novidades, e aí ele vê os recursos, a gente vai trabalhar com event notification, vai receber esses IDs de recursos que acabaram de mudar, e vai fazer um GET até a API do catálogo, do admin do catálogo para obter esse recurso e persistir depois no document, no Elasticsearch.

**[04:48]** Normalmente, em um cenário muito caprichado, a gente não faria o catálogo consumir do Kafka, e faria um cara no meio, o admin, um middle-end do admin, que consome dele mesmo e envia para o Elasticsearch, mas como aqui é uma aplicação de exemplo, não tem problema nesse preciosismo de a gente ter um serviço ao parte só para fazer isso, a gente vai fazer a nossa própria API do catálogo, escutar do Kafka, fazer o GET e replicar esse cara, combinado? Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Rodando kafka com docker](../m08-cdc-com-kakfa-connect/f334-m08-a03-rodando-kafka-com-docker.md) · [Rodando kafka connect com docker](../m08-cdc-com-kakfa-connect/f334-m08-a05-rodando-kafka-connect-com-docker.md) →
