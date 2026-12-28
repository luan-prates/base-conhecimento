---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 1
titulo: "Boas-vindas ao módulo de logs com elk"
duracao: "02:20"
status: transcrita
conteudo_id: 10363
video_id: "0560d838-4440-4aef-bc64-4bbcec0ab87d"
temas: []
---

# Boas-vindas ao módulo de logs com elk

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Criar processo de ci com github actions](../m39-ci/f338-m39-a03-criar-processo-de-ci-com-github-actions.md) · [Fluxo do logstash eslasticsearch e kibana](../m40-logs/f338-m40-a02-fluxo-do-logstash-eslasticsearch-e-kibana.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo ao módulo de logs e como vai funcionar essa pegada de logs neste módulo aqui. Quando a gente pensa em logs, por default, o larval salva os logs ali dentro do storage logs, o nome normalmente de larval log, onde ele vai encadeando todos os logs ali, tem como você salvar também os logs por dia, separado por data, é uma opção interessante, mas pensa em uma aplicação, no caso um microservice como este aqui, que vai ganhar escala. Então pensa que essa aplicação, esse microservice vai ter várias réplicas, pensando que está rodando um Kubernetes, por exemplo, então se eu armazenar os logs diretamente no meu, ou seja, diretamente na minha aplicação, trabalhando com a aplicação Stateful, seria algo inimaginável, seria um erro gigantesco, porque como a gente pensa em pods, conceito de Kubernetes, ou mesmo em instâncias de máquinas rodando essas aplicações, várias réplicas desse microservice, então esses dados poderiam se perder, porque uma instância, um pod, ele é feito para morrer a qualquer momento, então a gente teria um erro gigantesco pensando nesse cenário, então nossa aplicação tem que ser stateless, por isso inclusive a gente armazenou nossas imagens, lá no nosso módulo de upload de vídeos, de imagens, etc, a gente armazenou justamente a Google Cloud Storage, justamente para não perder esses dados, e ter esses dados de forma, o acesso a eles de forma independente da aplicação, então a gente está trabalhando até o momento com a aplicação stateless, e é assim que tem que ser.

**[01:25]** E pensando em logs, a gente vai ser com essa mesma pegada, e falando em estratégia de log, o que eu poderia utilizar aqui? Eu podia armazenar os logs do Slack, mandar para lá, isso é uma opção interessante, inclusive a forma que eu vou mostrar aqui, você pode trabalhar com o ELK, que é o que nós vamos utilizar aqui, que é o Elasticsearch, o Logstash e o Kibana, eu vou falar mais sobre eles, e eu posso também combinar e mandar para o Slack, por exemplo, então tudo o que acontecer eu mando para o Slack, aí fica o seu critério. Nesse módulo, a gente vai trabalhar com logs, ou seja, pegando todos os eventuais erros ou logs que eu gero de proposta nessa aplicação, e mandando para o Slack da ELK, então a gente vai passar isso para o Logstash, o Logstash vai processar esses dados, mandar para o Elasticsearch, e ele por si só, depois a gente pode mostrar isso no Kibana. Enfim, então essa vai ser a nossa pegada, é exatamente o que a gente vai ver neste módulo, então espero que você esteja animado para isso, e bora para a aula.

---

← [Criar processo de ci com github actions](../m39-ci/f338-m39-a03-criar-processo-de-ci-com-github-actions.md) · [Fluxo do logstash eslasticsearch e kibana](../m40-logs/f338-m40-a02-fluxo-do-logstash-eslasticsearch-e-kibana.md) →
