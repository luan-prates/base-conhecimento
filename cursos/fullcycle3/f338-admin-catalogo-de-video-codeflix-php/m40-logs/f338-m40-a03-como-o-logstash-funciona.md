---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 3
titulo: "Como o logstash funciona"
duracao: "02:37"
status: transcrita
conteudo_id: 10365
video_id: "5b6140f3-8ce3-4949-b8a9-7ebc4d39ef59"
temas: []
---

# Como o logstash funciona

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Fluxo do logstash eslasticsearch e kibana](../m40-logs/f338-m40-a02-fluxo-do-logstash-eslasticsearch-e-kibana.md) · [Criando container do elasticsearch](../m40-logs/f338-m40-a04-criando-container-do-elasticsearch.md) →

## Transcrição

**[00:00]** Como que efetivamente o Logstash funciona? A gente vai ver na prática, mas o importante ainda é um pouco a dinâmica, caso você ainda não tenha experiência com o Logstash, com o Elasticsearch, com o Kibana. Eu acho interessante, você já tem essa experiência, mesmo que você não tenha experiência, acredito que você vai conseguir, tranquilamente, seguir esse módulo aqui. Então vamos lá. Temos aqui a documentação, e na documentação aqui tem como ele trabalha, como o Logstash trabalha. Lembrando que isso aqui é específico do Logstash, que é o que a gente está considerando agora. Ele tem três pontos bem importantes, ele tem os inputs, as entradas, ele tem os filtros e ele tem os outputs. Então o input é basicamente como os dados vão chegar, e eu tenho várias formas de receber esses dados. Eu posso receber dados por arquivo, ou seja, o próprio Logstash, ele poderia pegar o arquivo de log do lar do lar e ler ele, poderia ser um input, não faz sentido nenhum, lembra quando eu falei de uma aplicação stateless, que ela não é armazenada?

**[00:53]** Então a gente tem várias réplicas dessa aplicação, como que eu sei de qual réplica, de qual pode que eu vou pegar esse log, não faria sentido, mas é possível. Tem essa parte de syslog, que a gente pode pegar também, posso pegar diretamente o read, e tem esses bits, que aí já te dão um poder muito maior, que aí você pode trabalhar com várias maneiras de entrada de dados. Então a gente tem basicamente isso, nós temos o input, o segundo passo, nós temos os filtros, nesses filtros aqui a gente não vai utilizar eles, mas existe essa possibilidade onde você pode, por exemplo, põe a sua aplicação aqui e está gerando logs, e logs de warning, só para exemplificar mesmo, você não quer que mande isso para a sua saída, ou você quer que mande para uma saída específica, então a gente conseguiria aplicar filtros para eliminar logs, ou mudar o comportamento, por exemplo, eu quero que todos meus logs sejam padrão uppercase, seria uma alternativa, então o filtro te permite fazer isso, então é uma opção.

**[01:51]** E por último, são as saídas, então veja, as saídas, ele já dá a opção nativa para mandar esse plastic search, que é o que nós vamos fazer, poderia simplesmente escrever esses logs em disco, aí eu poderia ter um servidor especificamente só para armazenar logs, talvez serem interessantes para você, e tem outras saídas também, aqui eu não falo de stdout, mas tem a saída stdout, que é o que nós vamos utilizar também. Então basicamente é assim que funciona o Logstash. Eu acho interessante que você já saiba, já tenha feito os módulos que o Wesley gravou sobre isso, mas se não tenha feito, eu acho que vai conseguir acompanhar de uma boa o que eu vou passar aqui, porque eu vou mostrar de maneira bem simples, e embora essa estética pareça ser complexa, eu vou trabalhar ela de uma forma tão simples que você vai ver que realmente é bem fácil de entender. Então é isso aí, e bora para as nossas próximas aulas.

---

← [Fluxo do logstash eslasticsearch e kibana](../m40-logs/f338-m40-a02-fluxo-do-logstash-eslasticsearch-e-kibana.md) · [Criando container do elasticsearch](../m40-logs/f338-m40-a04-criando-container-do-elasticsearch.md) →
