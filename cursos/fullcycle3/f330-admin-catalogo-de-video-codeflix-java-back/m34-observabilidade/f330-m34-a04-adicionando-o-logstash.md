---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Observabilidade"
aula: 4
titulo: "Adicionando o logstash"
duracao: "04:42"
status: transcrita
conteudo_id: 10720
video_id: "cd7b4d57-494f-4103-8fdb-5dab8f112c72"
temas: []
---

# Adicionando o logstash

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Observabilidade](f330-m34-observabilidade.md)

← [Adicionando o kibana](../m34-observabilidade/f330-m34-a03-adicionando-o-kibana.md) · [Adicionando o filebeat](../m34-observabilidade/f330-m34-a05-adicionando-o-filebeat.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai configurar a última peça aqui da... a última peça não, quer dizer, é sim a última peça do ELK, mas não a última parte da observabilidade, porque ainda vai sobrar o Filebit. Então a gente vai configurar aqui agora o Logstash, que é o cara responsável por receber os logs que o Filebit coleta dentro de cada host e fazer um filtro de transformação para enviar para o Elasticsearch, para indexar lá no Elasticsearch. Então vamos lá, o que a gente vai fazer aqui? A gente vai primeiro adicionar o container, então vamos ir aqui embaixo, vou colar aqui para não ter margem de erro, então o container de identificador Logstash, de imagem Logstash 17179, a mesma versão do Kibana, a mesma versão do Elasticsearch, é bom manter a mesma versão para tudo, inclusive.

**[01:02]** Aqui a gente tem um volume que a gente vai configurar agora, que é o volume da pipeline do Logstash. O Logstash trabalha com três diretivas principais, a diretiva de input, de onde está vindo o dado, de como ele vai conseguir os dados, a diretiva de filtros, que ele aplica filtros e transformações, e a diretiva de output, que vocês vão ver no arquivo já já, que é para onde ele vai mandar. Então a gente vai fazer um volume com essa configuração, expondo as duas portas, tem uma configuração aqui de Java, está usando o Network Elastic e é isso, não tem muito segredo na verdade. Então agora a gente vai configurar basicamente a nossa pipeline do Logstash, então dentro aqui do LK a gente vai criar uma nova pasta chamada Logstash e dentro dela a gente vai criar uma outra pastinha chamada Pipeline e aí dentro dessa pastinha a gente vai criar o Logstash.conf, perfeito, o que a gente vai colocar aqui de configuração para a gente poder testar o Logstash, a gente vai colocar aqui input, a gente vai precisar de um filter e a gente vai precisar de um output, o input como a gente já sabe, deixa eu mudar aqui para dois espaços, o input como eu já falei para vocês ele vai vir do file bit,

**[02:49]** então a gente vai colocar aqui bits e a gente vai colocar porte 5044, ou seja, o bits vai mandar para o Logstash através da porta 5044, o output para onde que vai depois, vai para o elasticsearch, no host, nos posts na verdade, só que a gente vai configurar um, elasticsearch 2.9200 e aí o filtro e transformação, por enquanto a gente não vai deixar com nada, a gente vai deixar sem nada. Na última aula eu vou ensinar para vocês um filtro novo aqui bem bacaninha para a gente colocar, mas por enquanto vocês não vão ver ele, mas depois a gente vai adicionar o filtro KV que é um filtro importante, um filtro bem bacana aqui do Logstash. Bom, show de bola, então agora o que a gente faz? O mesmo de sempre, vamos vir aqui e run, para que ele inicie o nosso container Logstash, agora a gente pode ir aqui e dar uma olhadinha no Logstash, vamos ver aqui ó, ele está iniciando, sucessful startedlogstashapi, startinputlistener, startedserveron5044. Então é isso, o nosso Logstash já está de pé

**[04:33]** esperando logs do nosso querido Filebit. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Adicionando o kibana](../m34-observabilidade/f330-m34-a03-adicionando-o-kibana.md) · [Adicionando o filebeat](../m34-observabilidade/f330-m34-a05-adicionando-o-filebeat.md) →
