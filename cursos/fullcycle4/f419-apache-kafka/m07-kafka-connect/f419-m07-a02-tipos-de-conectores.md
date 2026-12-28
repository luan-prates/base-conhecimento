---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Kafka Connect"
aula: 2
titulo: "Tipos de Conectores"
duracao: "03:18"
status: transcrita
conteudo_id: 17506
video_id: "afebf22f-cdba-46cd-b2c6-ed931488140b"
temas: []
---

# Tipos de Conectores

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Kafka Connect](f419-m07-kafka-connect.md)

← [Introdução](../m07-kafka-connect/f419-m07-a01-introducao.md) · [Preparando o ambiente de desenvolvimento](../m07-kafka-connect/f419-m07-a03-preparando-o-ambiente-de-desenvolvimento.md) →

## Transcrição

**[00:00]** Existem dois tipos de conectores no Kafka Connect. O primeiro tipo é o First Connector. Esses conectores são responsáveis por levar os dados de sistemas externos para o Kafka. Então, eles se conectam a uma fonte de dados, eles leem essas informações e transmitem para o Kafka. Eles são produtores. Nós temos, por exemplo, os conectores JDBC, que permitem que você leia os dados de bancos de dados relacionais, e envia para o Kafka. Então, ele vai fazer isso, por exemplo, a cada cinco segundos. A cada cinco segundos, ele faz uma query naquelas tabelas e ele lê todas essas informações e envia para o Kafka. Você pode utilizar, por exemplo, uma coluna de data de atualização para que ele desconsidere todos os registros que foram atualizados antes da leitura anterior.

**[00:48]** Certo? Então, é interessante, porém você tem essa questão de intervalo de leitura, às vezes você não vai capturar tudo o que acontece no banco de dados e vai ter um determinado lag, um determinado atraso nas informações que são capturadas. Agora, o melhor dos cenários, na minha opinião, é trabalhar com CDC utilizando o Debezium. O Debezium não faz queries no banco de dados. Ele lê o arquivo de logs do banco. Então, dessa forma, você captura tudo o que acontece. Você vai ter ali o evento de insert, o evento de delete, o evento de update e tudo isso a partir do arquivo de logs. Então essa aqui é uma opção bem interessante, é uma das mais utilizadas. E nós podemos também ler, por exemplo, arquivos e várias outras fontes. Eu deixei aqui algumas das opções dos conectores mais utilizados hoje em dia. Até porque muitas vezes nós queremos mover dados de bancos de dados relacionais, é o mais comum.

**[01:47]** Nós temos também os sync connectors, que fazem o oposto. Eles vão levar os dados do Kafka para os sistemas externos. Então, eles são consumidores. Nós temos, por exemplo, o conector do Elasticsearch. Então, às vezes, você tem ali um catálogo de produtos que você persiste no banco de dados relacional. Você pode utilizar para isso um Debisium para capturar todas as alterações que acontecem nesse banco de dados relacional. E você utiliza um Sync Connector do Elasticsearch para enviar os dados desses produtos para o Elasticsearch, indexá-los no Elasticsearch para permitir que os seus clientes, os seus usuários, façam full-text search. Então é algo bem interessante e algo também comum de ser utilizado. Então imagina você ter que criar um produtor e um consumidor para fazer todo esse processo, sendo que você pode fazer isso somente através de configurações, utilizando um source connector e um sync connector aqui no Kafka Connect. Facilita bastante a sua vida.

**[02:47]** Nós podemos também enviar os dados para o S3, para o Storage aqui do Google Cloud e também para o Azure Blob ou então mesmo para o MongoDB, tá? É claro que você também tem o inverso, você tem o JDBC, ou melhor dizendo, o Sync Connector, quando você precisa levar os dados também para um banco de dados relacional. Você tem também o File Stream Sync Connector, que faz o oposto, que salva os dados em arquivos. Beleza? Mas eu coloquei aqui os mais comuns. E aí

---

← [Introdução](../m07-kafka-connect/f419-m07-a01-introducao.md) · [Preparando o ambiente de desenvolvimento](../m07-kafka-connect/f419-m07-a03-preparando-o-ambiente-de-desenvolvimento.md) →
