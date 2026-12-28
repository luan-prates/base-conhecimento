---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 2
titulo: "Fluxo do logstash eslasticsearch e kibana"
duracao: "02:49"
status: transcrita
conteudo_id: 10364
video_id: "22fccf20-5f23-4290-9fde-a05c4ebb2449"
temas: []
---

# Fluxo do logstash eslasticsearch e kibana

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Boas-vindas ao módulo de logs com elk](../m40-logs/f338-m40-a01-boas-vindas-ao-modulo-de-logs-com-elk.md) · [Como o logstash funciona](../m40-logs/f338-m40-a03-como-o-logstash-funciona.md) →

## Transcrição

**[00:00]** conforme eu já adiantei na última aula, a gente vai trabalhar neste módulo com o ELK basicamente então, o que nós vamos utilizar? de três ferramentas bem simples obviamente utilizando novamente o docker, simplesmente utilizar no nosso módulo de keycloak enfim, então nós vamos utilizar o lockstash conforme a trace magic oficial da própria elasticsearch da empresa elastic, lembrando que são ferramentas gratuitas, a gente vai utilizar aqui então vamos utilizar o lockstash, ou seja, o nosso larva vai mandar log pra cá vamos jogar isso, ou seja, ele processa as dadas, ele pode aplicar filtros então a gente tem as entradas, eu vou mostrar bem na prática como funciona as entradas os protocolos, a gente vai trabalhar com essas entradas a gente pega esses dados, filtra eles, caso queira, no caso não vai ser necessário uma vez que a gente filtrou esses dados, eu vou lá e mando ele pra uma saída ou pra várias saídas esse é um grande ponto interessante do lockstash, ele também poderia mandar pra várias ou seja, pode mandar pra outra stack, o que faz?

**[00:54]** no caso a gente vai mandar por elasticsearch, porque aí a gente pode trabalhar com vários dados aqui de forma ilimitada, então você pode mandar N milhões de logs pra cá e, eventualmente, você pode, ou não, exibir esses logs, ou seja, quer exibir a quantidade de logs quer filtrar logs por data, tem uma infinidade de coisas que você pode fazer inclusive, eu vou trabalhar uma dinâmica aqui, onde a gente manda esses logs talvez aí separado por dia, porque depois, lá no kibana, você pode pensar em estratégia onde você vê quais dias teve mais logs, que tipo de erros que teve, ou seja foram logs de erro, foram logs de warning, enfim, então a gente pode segmentar isso então o lockstash é justamente pra isso, a combinação dessas três ferramentas pra log é incrível não só pra log, pra outras coisas também, mas principalmente pra log que é o que a gente vai concentrar aqui agora aqui na própria documentação, tem uma outra imagenzinha que mostra mais ou menos o fluxo então a nossa aplicação vai mandar o data source, ou seja, os dados, que é os logs pro lockstash, o lockstash vai processar isso, ou seja, ele recebe esses dados através de um formato que é o que a gente vai trabalhar com o dp, depois eu falo um pouco mais sobre esses protocolos uma vez a gente receber esses dados, ou seja, os logs ele manda pra uma saída, ou pra várias saídas, no caso a gente vai mandar pras duas que é pra sdout, que é diretamente pra enviar no terminal os logs ali lembrando que essa parte é opcional, mas eu acho que ele vai ver sobre isso e vamos mandar, obviamente, pro elasticsearch uma vez esses dados estão armazenados no elasticsearch, a gente pode fazer qualquer coisa como, por exemplo, exibir no kibana, separando por data, por períodos enfim, você é o limite pra gente trabalhar a partir do momento que a gente tem que ir então o nosso grande propósito é jogar isso pro elasticsearch, mas utilizar o lockstash no meio também

**[02:36]** eu poderia pegar lá do lado e jogar diretamente no elasticsearch mas acho que com o lockstash trabalhando diretamente com essa stack completa faz muito mais sentido, muda muito mais poder então é isso aí que a gente vai ver a partir de agora

---

← [Boas-vindas ao módulo de logs com elk](../m40-logs/f338-m40-a01-boas-vindas-ao-modulo-de-logs-com-elk.md) · [Como o logstash funciona](../m40-logs/f338-m40-a03-como-o-logstash-funciona.md) →
