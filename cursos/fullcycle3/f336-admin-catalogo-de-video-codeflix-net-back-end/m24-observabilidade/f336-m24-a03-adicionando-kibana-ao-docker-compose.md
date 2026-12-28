---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Observabilidade"
aula: 3
titulo: "Adicionando Kibana ao docker compose"
duracao: "03:11"
status: transcrita
conteudo_id: 11318
video_id: "66ed8c6b-c582-4b0f-b21a-6e81649bd7dc"
temas: []
---

# Adicionando Kibana ao docker compose

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Observabilidade](f336-m24-observabilidade.md)

← [Adicionando Elastic Search ao docker compose](../m24-observabilidade/f336-m24-a02-adicionando-elastic-search-ao-docker-compose.md) · [Configurando o Logstash](../m24-observabilidade/f336-m24-a04-configurando-o-logstash.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula do nosso curso e agora nós iremos adicionar o Kibana nesse mesmo Docker Compose, no qual nós já adicionamos o Elasticsearch. Lembrando que o Kibana ele é a interface gráfica que nos permite fazer todo o monitoramento da aplicação, como uma busca pelos logs, a visualização desses logs de diferentes maneiras e também a criação de dashboards bastante interessantes, beleza? Então vamos lá, eu vou copiar aqui novamente da mesma forma como nós fizemos na aula anterior, toda a definição nós vamos passar por cada uma das linhas da definição desse container. Nós temos aqui pessoal, a definição do container com a chave de Kibana, onde nós estamos referenciando o Docker Elasticsearch, Kibana, da mesma forma como nós fizemos para o Elasticsearch e vocês podem observar aqui que a versão é exatamente a mesma, 7.17.10. O container name que nós colocamos aqui é elkibana, nós temos uma política de reinicialização, um restart policy, um failure, da mesma forma como nós temos para o Elasticsearch, caso aconteça uma falha na inicialização ou na execução desse container, ele tentará reinicializar automaticamente. Nós temos um mapeamento de portas, a porta aqui é a porta 5601 e viralmente muito importante, nós temos o Elasticsearch, o RL, apontando para o hostname aqui do Elasticsearch, que nós definimos na aula anterior.

**[01:23]** Lembrando que, para que o Kibana seja executado, ele precisa que o Elasticsearch já esteja de pé, uma vez que o Kibana deu os índices salvos lá no Elasticsearch. Então, beleza, nós temos aqui tudo configurado, nós temos o Dependzone, para garantir que o Kibana vai subir simplesmente depois que o Elasticsearch subir, e nesse ponto nós já conseguimos, pessoal, dar um Docker Compose, já estou aqui na pasta Elastic, vou dar um Docker Compose up, menos D, e nós vamos verificar se os nossos containers, eles são executados ou, na verdade, são criados com sucesso. Vou navegar até o Docker Compose, deixa eu dar uma olhada aqui, nós já temos aqui o Docker Compose do Elastic, nós temos os dois containers de pé, tanto o Kibana quanto o Elasticsearch. E bom, o Kibana, como eu disse para vocês, ele é a interface gráfica de todo o monitoramento, da nossa parte de monitoramento, portanto, nós vamos acessar ele aqui no navegador para verificar se ele de fato está de pé e não aconteceu nenhum problema durante a inicialização. Beleza, local host, e a porta é 5601 conforme nós mapeamos. Ainda está indisponível aqui, mas eu imagino que se a gente der um refresh algumas vezes, como vocês podem verificar, nós já não temos mais nenhum problema. E aqui está, pessoal, essa daqui é a carinha do Elastic, ou melhor, do Kibana, vocês podem ver aqui Elastic, que faz parte da Elastic Stack, e ele já está se conectando ao nosso Elasticsearch, que é o nosso Fulltext Engine, Fulltext Search Engine. Beleza, pessoal, segundo componente, então, da nossa Elastic Stack já definido e configurado.

**[03:06]** Na próxima aula, nós vamos configurar o terceiro componente. Vejo vocês lá.

---

← [Adicionando Elastic Search ao docker compose](../m24-observabilidade/f336-m24-a02-adicionando-elastic-search-ao-docker-compose.md) · [Configurando o Logstash](../m24-observabilidade/f336-m24-a04-configurando-o-logstash.md) →
