---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Observabilidade"
aula: 1
titulo: "Boas-vindas ao módulo de observabilidade com elastic stack"
duracao: "04:37"
status: transcrita
conteudo_id: 10717
video_id: "420715c3-ac5b-4834-9c62-a1dcbfe129d8"
temas: []
---

# Boas-vindas ao módulo de observabilidade com elastic stack

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Observabilidade](f330-m34-observabilidade.md)

← [Configurando o hostname do keycloak](../m33-ambiente-sandbox/f330-m33-a06-configurando-o-hostname-do-keycloak.md) · [Adicionando o elasticsearch e a docker network elastic](../m34-observabilidade/f330-m34-a02-adicionando-o-elasticsearch-e-a-docker-network.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula e bem-vindos a mais um módulo, né? Um módulo muito bacana, bastante aguardado também por alguns, é o módulo de observabilidade, né? Onde a gente vai trabalhar fortíssimo, principalmente com logs, né? Então, bora pro PowerPoint. A gente vai trabalhar aqui nesse módulo, muito forte com observabilidade, né? Conforme eu comentei. E a gente vai trabalhar ela em cima da Elastic Stack, né? Uma stack muito famosa, que pra quem não conhece, não se assuste, né? Você vai conhecer tudo sobre ela aqui no decorrer do nosso módulo. E ela é uma stack que antigamente era conhecida como ELK Stack, né? Stack ELK.

**[00:47]** Porque ela só tinha três componentes, né? O Elasticsearch, o Logstash e o Kibana. Por isso, ELK. Um tempo depois, veio um novo componente, que é o Bits, né? O FileBits. E aí, não tinha como fazer ELKB, né? Ia ficar estranho. E eles mudaram toda a stack pra ser conhecida como Elastic Stack. Então, quem são os componentes dessa Elastic Stack que a gente vai aprender aqui nesse módulo? Vamos começar com o Bits, né? O Bits é uma simples aplicação, escrita em Go, a título de curiosidade. O papel dela é ficar observando os arquivos de log e logs de Docker, por exemplo. Logs de MySQL, logs de Nginx, logs de Apache.

**[01:35]** Ela observa arquivos de log de forma muito eficiente. E o papel dela é ler estes logs, saber em que ID de log ela está, né? Pra caso a instância do Bits morra e volte ao normal, ela é persistente. E aí, com base nisso, ela vai basicamente pegar estes logs e fazer a injeção deles no Logstash. Existe também uma forma de você fazer a injeção direto no Elasticsearch, se você não for precisar do Logstash. Mas aqui eu vou ensinar pra vocês a stack completa, então a gente vai utilizar o Logstash. Claro, vai ser um uso bem superficial, fazer praticamente nada, mas ele vai estar lá. O que o Logstash faz? O papel do Logstash é receber estes logs do Bits, fazer um filtro e transformação em cima deles.

**[02:23]** Manipular basicamente estes logs, e aí a partir do Logstash enviar para o Elasticsearch. Então, pra você ter uma ideia, é como se o Bits observa os logs e envia para o Logstash. No Logstash, por exemplo, a gente pode fazer uns filtros para esconder dados sensíveis que estão vindo de log. E aí o Logstash faz isso e envia para o Elasticsearch para que estes logs sejam armazenados. Numa ferramenta que é o Elasticsearch, que é uma ferramenta de busca fulltext search muito eficiente. E aí basicamente, abre aspas, acaba aí. Porque a partir do momento que o dado está armazenado, a última perna é o do Kibana, só que o Kibana é pra ler este dado armazenado e disponibilizar pra você com base em uns dashboards muito elegantes.

**[03:09]** Então, o papel dele é trabalhar com a visualização. Só pra entender um pouco rapidinho como é que funciona a arquitetura disso, numa arquitetura cloud, onde a gente tem várias instâncias rodando, é basicamente assim que você vai encontrar normalmente. Então, pra cada servidor que vai estar rodando a sua aplicação, você vai ter um agent do Bits rodando junto. E como eu falei, o papel dele é ficar observando os logs da sua aplicação, logs do Nginx, logs de MySQL, logs do que você quiser. E aí o Bits vai enviar esses caras pra um cluster de logstash. O logstash não vai estar rodando aqui junto dos seus servidores. Até poderia estar, antigamente rodava, mas hoje em dia já não faz mais muito sentido. A gente pode fazer um cluster à parte só de logstash. O logstash vai receber esses logs, filtrar, transformar, fazer as modificações necessárias.

**[03:59]** E aí vai enviar pro outro cluster, que é um cluster focado no Elasticsearch. Então, outro cluster à parte aí. E como eu falei, aqui tá exemplificando o Bits mandando direto pro Elasticsearch, pulando a perninha do logstash. Uma vez que tá armazenado no nosso Elasticsearch, o Kibana extrai essas informações e mostra, visualiza pra você de uma maneira bem elegante. Você consegue ver todos os logs lá, você consegue gerar dashboards em cima dele, trabalha com transação distribuída. Tem várias coisas pra gente fazer aqui em cima dele. Tá curioso pra ver e colocar uma lamaça? Então, bora lá!

---

← [Configurando o hostname do keycloak](../m33-ambiente-sandbox/f330-m33-a06-configurando-o-hostname-do-keycloak.md) · [Adicionando o elasticsearch e a docker network elastic](../m34-observabilidade/f330-m34-a02-adicionando-o-elasticsearch-e-a-docker-network.md) →
