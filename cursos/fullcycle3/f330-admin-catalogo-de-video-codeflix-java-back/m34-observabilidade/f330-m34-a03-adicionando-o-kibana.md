---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Observabilidade"
aula: 3
titulo: "Adicionando o kibana"
duracao: "02:37"
status: transcrita
conteudo_id: 10719
video_id: "d576a53f-4993-4313-b5e3-dec355913fb6"
temas: []
---

# Adicionando o kibana

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Observabilidade](f330-m34-observabilidade.md)

← [Adicionando o elasticsearch e a docker network elastic](../m34-observabilidade/f330-m34-a02-adicionando-o-elasticsearch-e-a-docker-network.md) · [Adicionando o logstash](../m34-observabilidade/f330-m34-a04-adicionando-o-logstash.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, aula rápida também, a gente vai configurar ou subir o container do Kibana. Kibana usa como fonte de dados o Elasticsearch, que já está de pé. Então agora a gente vai subir ele e acessá-lo para ver se ele está funcionando corretamente. Bom, vamos lá, deixa eu copiar aqui, ou colar aqui embaixo. Novamente recomendo que vocês utilizem esse arquivo que está lá no GitHub para não ter margem de erro, mas se quiser fazer na mão também está tudo bem. O que eu estou fazendo aqui? Estou adicionando um container novo de identificador Kibana com a imagem Kibana e a mesma versão e o nosso querido Elasticsearch.

**[00:49]** A port do Kibana é 5601, fazendo o bind para ela mesmo. Environment, qual que é o Elasticsearch URL? Então, http://elasticsearch9200, esse aqui é o identificador do container. E está usando a network elastic e ele depende do Elasticsearch para executar. Então, bora lá e vamos sair daqui e vamos rodar o .run para ele iniciar o nosso Kibana. E vamos até o nosso localhost com essa portinha aqui para acessar o Kibana. O Kibana ainda não está pronto, ele está ficando pronto.

**[01:38]** Kibana is not available. Lá, aí sim, aí sim. Help us improve, desmiss, não quero ajudar a melhorar nada. Já está aqui bonitamente, discover, já está tudo funcionando o nosso Kibana com a fonte de dados do Elasticsearch, que inclusive por enquanto a gente não tem nada. A gente vai configurar o Logstash, depois a gente vai configurar o Filebit, depois a gente vai configurar o Logstash a partir do Kibana com o Logstash e aí sim a gente vai subir a aplicação e ver tudo funcionando. Por enquanto é só isso, estamos com os containers aqui de pé e está ficando bastante coisa, por isso que foi importante a reestruturação daquela parte de sandbox, como eu falei para vocês.

**[02:31]** Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Adicionando o elasticsearch e a docker network elastic](../m34-observabilidade/f330-m34-a02-adicionando-o-elasticsearch-e-a-docker-network.md) · [Adicionando o logstash](../m34-observabilidade/f330-m34-a04-adicionando-o-logstash.md) →
