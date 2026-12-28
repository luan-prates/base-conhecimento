---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Reprocessamento de mensagens com Kafka"
aula: 3
titulo: "Como o Confluent JavaScript Client implementa reprocessamento de mensagens"
duracao: "06:59"
status: transcrita
conteudo_id: 15361
video_id: "84b4ae69-2996-43bf-8f7a-185b59ae70c1"
temas: []
---

# Como o Confluent JavaScript Client implementa reprocessamento de mensagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Reprocessamento de mensagens com Kafka](f345-m12-reprocessamento-de-mensagens-com-kafka.md)

← [Como o KafkaJS implementa reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a02-como-o-kafkajs-implementa-reprocessamento-de.md) · [Como reprocessamento mensagens com o Kafka de maneira robusta](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a04-como-reprocessamento-mensagens-com-o-kafka-de.md) →

## Transcrição

**[00:00]** Salve, 10 Beleza? Continua nossa saga aqui na nossa API do catálogo. Nós vamos falar agora sobre como que a biblioteca da Confluent, que serve como uma alternativa ao Kafka JS, trabalha com o reprocessamento dos erros. Aqui nós não vamos fazer ainda a implementação definitiva da nossa aplicação, só quero mostrar como que ela funciona para que você entenda o comportamento da biblioteca. Então vamos lá. Eu estou aqui com a documentação aberta porque é importante que na hora que a gente chega aqui na parte acho que é do guia de migração, ele vai falar aqui de retry. retry nós temos aqui a parte de retries que é idêntica ao KafkaJS, tem lá o max retry time, o initial retry time, o retries factor e o multiplicador a questão que essas informações aqui, elas só servem para o producer, tá? Porque a gente pode pensar nessa questão de reprocessamento com o produtor.

**[01:18]** Eu estou tentando publicar uma mensagem no Kafka, mas eu não estou conseguindo por N motivos, rede, qualquer outra coisa então eu não vou ser não vou desistir tão fácil posso retentar ali algumas vezes então aquelas configurações servem para aquele mesmo contexto exponencial a progressão exponencial que nós estávamos falando na última aula mas mas no contexto do produtor. E nós temos essa configuração de retentativa ao produzir uma mensagem no próprio Kafka.js também. Se você colocar producer aqui, nós vamos ter essa mesma lógica ali, dele ficar retentando, ele faz ali um set timeout da mesma forma, tá? Mas o Kafka, ou melhor, o Confluent JavaScript Client, não tem retentativa igual ao Kafka.js, né, dessa progressão exponencial. O que ele vai fazer vai ser apenas ficar retentando a mensagem de forma infinita. É assim que ele faz. Vamos chegar aqui e comentar a configuração do KafkaJS e reativar novamente da Confluent. Então aqui ele vai fazer o consumo, tudo bonitinho e tudo mais.

**[02:49]** Então estou aqui com essas configurações que eu tenho que comentar, senão ele não vai dar certo. Dá certo, né? De bola A princípio Tá tudo ok Tá tudo Conectado aqui Então agora vamos fazer aqui uma publicação No tópico eu não coloquei from beginning ali, né por isso que ele não tinha consumido, mas olha só o que vai acontecer, ele vai ficar consumindo aqui a mensagem e tentando reprocessar, cada vez a gente vai ficar acumulando mais erros e mais erros aqui aí nesse caso, obviamente a gente vai ter uma forma que nós vamos implementar aqui, mas numa situação que eu poderia fazer, utilizar o exception filter pra ver se o erro ele não é reprocessável, aí dentro do exception filter eu pego essa mensagem e mando ela pra outro lugar, não quero falar disso no momento, mas eu mandaria ela pra outro lugar, e dentro do exception filter eu converto um erro num sucesso.

**[04:27]** A gente vai ver isso na hora que a gente fizer a nossa implementação. Agora, para o caso de retentativas, ele vai ficar fazendo a retentativa de forma infinita, aí nós poderíamos usar alguma estratégia para poder fazer uma contagem. Eu poderia usar um Redis ou qualquer outra coisa que não ficasse dentro do container para poder contar o número de retries. Aí se eu tiver chegado nesse limite, eu poderia fazer uma implementação, inclusive até semelhante ao do Kafka.js, eu pego e mando essa mensagem pra um outro lugar, mas aqui a gente cairia naquela mesma situação do Kafka.js porque dessa forma aqui a gente mantém o consumidor preso ali naquele tópico ele só tá consumindo até aquela mensagem nas próximas mensagens que estão vindo, ele não consome enquanto a gente não fizer alguma coisa com essa mensagem que está presa.

**[05:33]** Então, no caso dessa biblioteca da Confluence, ela reprocessa infinitas vezes, deixando que você defina como que seja feita a sua lógica. Pode ser que em novas versões eles implementem alguma coisa, ou talvez até um reprocessamento mais sofisticado, mas por enquanto é isso que a gente tem. Porque de um certo ponto, pessoal, é muito variada a necessidade de como você vai fazer esse reprocessamento, como eu estava falando que não existe um modo correto, então trazer já algo embutido na biblioteca ajuda, mas normalmente isso é deixado a cargo da própria empresa. Você vai encontrar, obviamente, em outros frameworks, essa questão de reprocessamento já é bem rebuscada, já é bem implementada.

**[06:32]** Por exemplo, o caso do próprio Spring. Se você olhar ali a integração do Spring com o Kafka, você já vai ter esse reprocessamento feito. Mas também ele não é complicado de implementar mas show de bola, então, vimos essa parte aqui da biblioteca da Confluent, na próxima aula nós vamos fazer a nossa implementação definitiva aqui para poder reprocessar esses erros, vamos continuar essa saga é isso aí, e até a próxima

---

← [Como o KafkaJS implementa reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a02-como-o-kafkajs-implementa-reprocessamento-de.md) · [Como reprocessamento mensagens com o Kafka de maneira robusta](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a04-como-reprocessamento-mensagens-com-o-kafka-de.md) →
