---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Observabilidade"
aula: 1
titulo: "Introducao ao módulo"
duracao: "03:16"
status: transcrita
conteudo_id: 11316
video_id: "c1dda474-f403-4fa4-807d-e35b6218a068"
temas: []
---

# Introducao ao módulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Observabilidade](f336-m24-observabilidade.md)

← [Preparacao do ambiente sandbox - Parte 2](../m23-continuous-integration/f336-m23-a09-preparacao-do-ambiente-sandbox-parte-2.md) · [Adicionando Elastic Search ao docker compose](../m24-observabilidade/f336-m24-a02-adicionando-elastic-search-ao-docker-compose.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais um módulo do nosso curso. Bom, agora a nossa aplicação já está praticamente pronta para subir para a produção. Nós já criamos uma pipeline de integração contínua que faz o build da imagem da aplicação e publica essa imagem lá no Docker Hub. Portanto, em qualquer ambiente com suporte à Docker, nós conseguimos executar essa aplicação. Porém, nós não desejamos ir para a produção sem ter alguma ferramenta, sem ter alguma possibilidade de monitorar a nossa aplicação, sem ter a possibilidade de filtrar os logs da nossa aplicação de uma forma muito simples, visualizá-los também de forma simples. E não só isso, mas também criar dashboards que facilitem o monitoramento da nossa aplicação. E bom, é por isso que nós pensamos em criar um módulo de observabilidade.

**[00:45]** E deste módulo de observabilidade, nós estaremos utilizando a Elastic Stack. Aqui o componente principal da Elastic Stack seria o Kibana. O Kibana é a aplicação web através da qual nós conseguimos fazer a visualização. Nós conseguimos criar esses dashboards, nós conseguimos fazer a busca pelos logs, tudo através do Kibana. Porém, ele é simplesmente a interface. O Kibana depende do Elasticsearch, que é esse componente aqui central, que está aqui antes de chegar no Kibana, que é um full-text search engine. Então, todos os logs estão armazenados em índices neste Elasticsearch. Então, o Elasticsearch está conectado ao Kibana. Dessa forma, o Kibana consegue acessar todos esses logs e criar os dashboards e exibir através de tabelas os logs da nossa aplicação.

**[01:37]** Porém, nós precisamos de alguma forma de enviar os logs dentro do Elasticsearch. Nós precisamos de alguma forma de fazer a ingestão de logs aqui dentro. E é por isso que nós temos um outro componente, que é o Logstash. Então, o Logstash se conecta ao Elasticsearch e envia todos esses logs para dentro do Elasticsearch. Uma coisa interessante do Logstash é que ele pode receber inputs de diversas fontes diferentes e ele consegue aplicar transformações mais complexas em todos esses logs, normalizar todos esses inputs e enviar no formato padrão para o Elasticsearch. E nós temos aqui um último componente, que é o Bits. Então, o Bits está associado ao container da nossa aplicação.

**[02:25]** Nós podemos colocá-lo associado a diversos containers diferentes. Por exemplo, nós poderíamos monitorar o nosso banco de dados, o Kikloke, ou monitorar também o Revit MQ. E para isso, nós utilizamos o Bits, que é o responsável por coletar todos os logs dos containers. Então, ele coleta os logs do container e envia esses logs para dentro do Logstash, faz o agrupamento desses logs, aplica alguma transformação quando necessário e envia para o Elasticsearch. Dessa forma, nós temos esses logs disponíveis no Kibana. Beleza? Então, essa daqui é a ideia da Elastic Stack. Nós vamos configurar todos esses componentes e nós vamos habilitar a nossa aplicação para começar a enviar os logs para as nossas ferramentas de observabilidade.

**[03:10]** Eu espero que vocês estejam animados, porque eu estou bastante animado. Nós nos vemos na nossa próxima aula.

---

← [Preparacao do ambiente sandbox - Parte 2](../m23-continuous-integration/f336-m23-a09-preparacao-do-ambiente-sandbox-parte-2.md) · [Adicionando Elastic Search ao docker compose](../m24-observabilidade/f336-m24-a02-adicionando-elastic-search-ao-docker-compose.md) →
