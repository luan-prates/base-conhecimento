---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Reprocessamento de mensagens com Kafka"
aula: 7
titulo: "Maneiras diferentes de reprocessar mensagens"
duracao: "06:29"
status: transcrita
conteudo_id: 15365
video_id: "32fd9993-a225-4500-93db-1f4cec0f1f82"
temas: []
---

# Maneiras diferentes de reprocessar mensagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Reprocessamento de mensagens com Kafka](f345-m12-reprocessamento-de-mensagens-com-kafka.md)

← [Testando reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a06-testando-reprocessamento-de-mensagens.md) · [Maneiras de sincronizar os dados entre os 2 microsservicos](../m13-kafka-streams/f345-m13-a01-maneiras-de-sincronizar-os-dados-entre-os-2.md) →

## Transcrição

**[00:00]** Salve, das beleza? Continua nossa saga aqui, a nossa API do catálogo. Eu quero agora voltar a essa questão de reprocessamento de mensagens para a gente poder entrar mais a fundo nesse assunto que você saia desse capítulo entendendo ainda mais sobre isso. Vamos voltar aqui para a nossa implementação que nós testamos na última aula. Nós testamos ali com KafkaJS, com a lib da Confluent, mas o CERN é justamente esse async e try-config que permite que a gente crie os vários tópicos. Essa lib está trabalhando com a criação dos tópicos de retentativas por a id de consumidor. Então, para cada...

**[00:47]** Vamos colocar aqui, eu não teria aqui a... Mesmo se eu tivesse outros consumidores rodando ali da minha aplicação, todos estariam sobre esse mesmo ID. Mas daqui a pouco eu vou estar consumindo o tópico de categoria, tópico de gênero, tópico de vídeo, tópico de cast member, então eu vou ter quatro tópicos no mínimo que eu estou consumindo aqui, e aí a retentativa envolve todos esses, né? Então mesmo assim, num cenário muito absurdo de problemas que poderiam acontecer, isso aqui também poderia não satisfazer o nosso cenário. eu estou tendo erros desses quatro tópicos e eu tenho ali o consumo preso às vezes numa mensagem.

**[01:51]** Eu poderia estar processando esses erros de forma paralela. Estou processando cada um de uma vez. Claro que dá para a gente poder colocar mais instâncias de consumidor, mas o que eu quero esclarecer é que eu poderia usar uma abordagem que eu colocaria assim, nest.js.group categories retry 1 Esse tópico aqui é o tópico de retentativas para as categorias. Eu poderia ter um tópico,esteGroupCategoriesRetry2 assim como eu posso ter GenresRetry1. Eu posso ainda ter esses tópicos de retentativas focados, tem que ser focados no ID do grupo de consumidor mais o tópico, então é a combinação então erros que acontecem em categorias não vão acabar impactando em gênero eu tenho aqui esse cenário em situações que eu tenho a separação de tópico ela faz esse sentido a princípio isso aqui já estaria bom demais já estaria bom demais já estaria bom demais porque quando eu tentar processar ali a mensagem, se ela tiver um erro não reprocessado, pode acontecer um erro não reprocessável aqui no retry, né?

**[03:17]** Mas se acontecer um erro, ela vai pro próximo, ela não fica travando, mas às vezes a gente pode ter um fluxo tão absurdo às vezes em um determinado tópico que essa questão de acontecer um erro, aí eu vou publicar, isso pode atrapalhar a minha empresa. Isso acontece muito. Tem muitas empresas que às vezes elas colocam um tópico de nota fiscal eletrônica. E aí eu tenho um tópico focado em São Paulo. E outro tópico focado no Acre. Não é desmerecimento. É apenas a questão do... a diferença do volume de informações que eu recebo.

**[04:09]** No Acre vai ser um volume infinitamente menor que em São Paulo. Então, eu não quero que isso aqui impacte. Eu quero processar São Paulo mais rapidamente, eu posso ter muito mais consumidores aqui do que aqui. Então, essa ideia, ela pode... ter implementada também. Então, assim, essa forma que a gente viu aqui, multitópicos, é apenas uma das maneiras multitópicos que a gente pode fazer, só para poder abrir a cabeça aí de vocês, enfim. Então, pense que se você precisar liberar, ter um tópico com um volume muito grande, você pode às vezes separar o reprocessamento dele dos outros, enfim. Aí vai tudo da implementação ali, você tem o admin do Kafka, você vai criando os tópicos e fazendo toda essa lógica, né, de pegar a mensagem e mandar ela para o consumidor de forma adequada.

**[05:08]** Eu queria falar também sobre a questão da dead letter, porque quando acontecem erros que não são reprocessáveis ou quando eu tentei reprocessar um número de vezes, vai acabar indo para esse tópico. Existem várias maneiras de lidar com ele, você pode ter um sistema que você vai vendo essas mensagens e vai tendo uma auditoria e etc. Enfim, você pode ter logs em cima disso. A questão é aquela mesma do ReptMQ, você tem o dead letter, está armazenado, ainda mais aqui no Kafka, você tem a retenção durante um bom tempo. Então, eu consigo saber muito bem o que está acontecendo. Até a gente não colocou aqui numa dead letter qual é o erro que aconteceu.

**[05:57]** Eu poderia acrescentar aqui nessa mensagem um pouco mais diferenciada, eu poderia ter o dado dela e o erro que aconteceu para poder melhorar essa auditoria também, então, enfim isso não tem exatamente uma forma adequada de fazer mas colocar os erros aqui seria muito interessante pra poder fazer o debug depois do que está acontecendo, show de bola então esse aqui é o nosso reprocessamento agora vamos pro Kafka Streams, é isso aí pessoal, até a próxima

---

← [Testando reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a06-testando-reprocessamento-de-mensagens.md) · [Maneiras de sincronizar os dados entre os 2 microsservicos](../m13-kafka-streams/f345-m13-a01-maneiras-de-sincronizar-os-dados-entre-os-2.md) →
