---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC com Kafka Connect"
aula: 4
titulo: "Conceitos básico do Kafka Connect"
duracao: "07:33"
status: transcrita
conteudo_id: 11828
video_id: "699ef387-9474-4bed-bf2c-e41828fb732c"
temas: []
---

# Conceitos básico do Kafka Connect

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC com Kafka Connect](f337-m07-cdc-com-kafka-connect.md)

← [Rodando kafka com docker](../m07-cdc-com-kafka-connect/f337-m07-a03-rodando-kafka-com-docker.md) · [Configuração do Kafka Connect](../m07-cdc-com-kafka-connect/f337-m07-a05-configuracao-do-kafka-connect.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e hoje nós iremos falar sobre o Kafka Connect que é uma ferramenta sensacional que pode resolver aí uma série de problemas que nós temos de uma forma muito simples, tá? Primeiramente eu trouxe uma definição bem breve, bem simples, para que a gente pense um pouco nela porém eu acho que vai ficar mais claro quando eu trouxer alguns exemplos, tá? Mas a definição é a seguinte, o Kafka Connect é um componente do ecossistema do Kafka que nos permite importar dados de diferentes fontes no Kafka e vice-versa, tá? Então a gente consegue mover dados de bancos de dados diversos ou de arquivos CSV, por exemplo ou de APIs REST, seja lá o que for, para dentro do Kafka e também conseguimos fazer o caminho inverso, tá? Uma vez que essas informações, que esses elementos estejam ali dentro do cluster do Kafka nós conseguimos exportar essas informações para um outro banco de dados diverso, tá?

**[00:55]** Para alguma outra fonte de dados qualquer. Então beleza, essa é a definição. Vamos olhar um diagrama aqui que pode nos ilustrar um pouco isso que eu estou falando, tá? Eu tenho do lado esquerdo aqui diferentes fontes de dados, né? Diferentes sources. E eu quero transmitir essas informações dessas fontes de dados para dentro do cluster do Kafka que nós temos aqui na nossa infraestrutura, tá? Eu poderia muito bem ter uma aplicação rodando e lendo essas fontes de dados e enviando para o Kafka porém é muito mais simples nós utilizarmos o Kafka Connect, tá? Com o Kafka Connect nós podemos utilizar um conector específico para aquela fonte de dados e esse conector ele é do tipo source, que vai se conectar a essa source, a essa fonte de dados que pode ser, por exemplo, um banco de dados Postgres e vai enviar essas informações, as informações que estão sendo adicionadas, que estão sendo alteradas ali dentro do PostgreSQL para dentro do Kafka Cluster, tá?

**[01:55]** Para dentro do nosso cluster. E beleza, uma vez que esses eventos estejam ali dentro do cluster nós podemos ter a nossa aplicação inscrita em um determinado tópico lendo as informações de um determinado tópico e manipulando esses eventos da forma como essa aplicação deseja, tá? Porém, acontece muito também de nós, às vezes, não queremos manipular essas informações. Nós queremos simplesmente transmitir de um banco de dados para outro ou nós queremos transmitir, por exemplo, de arquivo CSV para dentro de um banco de dados MySQL, por exemplo, né? Seria um exemplo. Então, uma vez que essas informações estejam dentro do nosso Kafka Cluster nós podemos utilizar um segundo conector e utilizar o Kafka Connect junto com esse conector para que a gente obtenha todos esses eventos que estão no cluster e envia esses eventos diretamente para a nossa fonte de dados, tá?

**[02:48]** Para o nosso banco de dados de destino. Então, nós temos um conector que é um conector source que pega os dados de uma determinada origem e envia para o cluster do Kafka e nós temos um conector que eles chamam de sink que pega os dados do Kafka e envia para um banco de dados de destino, tá? Eu disse banco de dados, porém, entenda isso de uma forma mais ampla, tá? Nós temos até, por exemplo, aqui APIs, por exemplo, endpoints de uma API REST, como exemplo. Nós temos também a Amazon S3 como exemplo ou o conector JDBC, seja lá o que for, tá? Então, nós temos aí uma variedade de opções para nós transmitirmos dados de um lugar para o outro, tá?

**[03:34]** Isso daqui encaixa muito bem com a nossa necessidade porque nós queremos obter todas as alterações de dados que acontecem lá no MySQL, do microserviço do administrador do catálogo de vídeos para que a gente consiga transmitir essas informações lá para o Elasticsearch. Dessa forma, nós vamos ter os nossos dois bancos de dados atualizados e aí sempre que o administrador, por exemplo, fazer o upload de um vídeo nós teremos esse novo vídeo ali referenciado lá no nosso banco de dados Elasticsearch e quando o usuário acessar o catálogo ele vai conseguir visualizar esse vídeo ou esse filme, tá? Então é isso. Porém, uma coisa que eu gostaria de deixar claro aqui é que o Kafka Connect funciona de duas formas, tá? Ele tem o query-based e o log-based.

**[04:22]** E como seria isso, tá? O query-based é o seguinte, o Kafka Connect, o conector do Kafka ele vai ficar fazendo uma query a cada 10 segundos, por exemplo, nessa fonte de dados, tá? Então vamos supor que a gente tem um banco de dados MySQL no nosso caso e a gente quer a cada 10 segundos fazer uma query ali dentro para nós identificarmos quais registros foram alterados. Nós podemos fazer isso, por exemplo, utilizando uma coluna de timestamp que seria a data de alteração do registro. Então nós guardamos a última data de alteração que nós buscamos e da próxima vez que nós buscarmos essas informações nós vamos filtrar simplesmente os registros alterados a partir dessa data de modificação que nós temos salvo aqui no Kafka Connect, tá?

**[05:07]** Ou então poderia ser um ID, um número sequencial que informa qual foi o último registro alterado ou a ordem dos registros alterados, tá? Então nós temos essa maneira de capturar os dados Nós temos aí um problema que nós temos que sempre ficar fazendo uma query na nossa fonte de dados, nós temos que estar sempre buscando essas informações Nós também não conseguimos capturar exclusão de registros, por exemplo, no banco de dados SQL e nesse período de 10 segundos, se houverem várias modificações em um único registro nós não conseguiremos enxergar essas modificações, tá? Nós iremos enxergar simplesmente o estado final. Então essa é uma forma, mas eu acho que a forma mais interessante é a log-based onde o Kafka Connect vai ler o log daquele banco de dados, tá?

**[05:58]** No caso de um banco de dados SQL Então ele vai ali identificar todos os eventos que aconteceram naquele banco de dados até mesmo alteração de esquema, exclusão de registros, alteração de registros e assim por diante Então ele não vai perder nada, tá? Todos os eventos que acontecerem dentro daquela fonte de dados o Kafka Connect vai ser capaz de capturar essas alterações e enviar esses eventos pra dentro do nosso cluster, tá? E é justamente esse tipo de conexão, esse tipo de subscription, de inscrição no nosso banco de dados que nós queremos fazer, tá? A gente quer capturar todas as alterações e quer obter essas alterações aí o mais rápido possível Então é por isso que a gente vai utilizar um conector do tipo log-based que no nosso caso ele vai ler o arquivo binário de logs do MySQL, tá bom?

**[06:50]** Bom, então é isso, eu acho que deu pra entender mais ou menos a ideia do Kafka Connect, tá? E esse tipo de necessidade onde nós precisamos transformar ou precisamos capturar as alterações em uma fonte de dados e transmitir pra um outro lugar é chamado de Change Data Capture, por isso CDC, tá? É por isso que o título dessa sessão aqui é CDC E bom, eu espero que você esteja gostando, eu espero que você esteja animado na próxima aula a gente vai configurar o Kafka Connect, vai subir ele no Docker e nós estaremos prontos pra começar a trabalhar com o conector do MySQL e começar a capturar todas as alterações que acontecem lá no nosso banco de dados do Admin do catálogo de vídeos Vejo você na nossa próxima aula

---

← [Rodando kafka com docker](../m07-cdc-com-kafka-connect/f337-m07-a03-rodando-kafka-com-docker.md) · [Configuração do Kafka Connect](../m07-cdc-com-kafka-connect/f337-m07-a05-configuracao-do-kafka-connect.md) →
