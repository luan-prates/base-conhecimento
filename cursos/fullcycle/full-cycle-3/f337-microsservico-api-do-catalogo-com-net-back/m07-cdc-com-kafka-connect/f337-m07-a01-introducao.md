---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC com Kafka Connect"
aula: 1
titulo: "Introdução"
duracao: "03:06"
status: transcrita
conteudo_id: 11825
video_id: "6f027a9b-0d0b-406d-80eb-b6f82565e7be"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC com Kafka Connect](f337-m07-cdc-com-kafka-connect.md)

← [Testes da mutation SearchCategory](../m06-api-graphql-categoria/f337-m06-a13-testes-da-mutation-searchcategory.md) · [Conceitos básicos do Kafka](../m07-cdc-com-kafka-connect/f337-m07-a02-conceitos-basicos-do-kafka.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e seja muito bem-vindo também a mais um módulo. Nós iremos falar neste módulo sobre Kafka Connect. E bom, nós vamos utilizar o Kafka Connect para que a gente consiga ser notificado sempre que algum registro for adicionado, alterado ou excluído lá no MySQL utilizado pelo microserviço do administrador do catálogo de vídeos, tá? Então, sempre que o administrador, por exemplo, criar uma nova categoria, nós seremos notificados aqui no nosso microserviço da API do catálogo de vídeos. Nós iremos obter as informações dessa categoria adicionada, que já foi validada lá pelo admin do catálogo de vídeos e nós iremos persistir essa categoria no Elasticsearch. Dessa forma, quando o front-end do CodeFlix, quando o usuário estiver navegando ali pela plataforma, ele vai conseguir navegar através das categorias, enxergar essa categoria que foi criada lá pelo admin do catálogo de vídeos, tá? E aí você pode se perguntar por que nós criamos as mutações em GraphQL no módulo anterior, mas eu acho que eu já expliquei isso. Nós criamos simplesmente com o propósito de mostrar como funciona o GraphQL, mostrar esses dois componentes, esses dois conceitos principais do GraphQL, que são queries e mutations. Porém, as categorias ou qualquer outra raiz de agregação que nós teremos aqui nos nossos microserviços não serão criados, alterados ou excluídos através dessas mutations, tá bom? A porta de entrada desses registros, dessas raízes de agregação, será o Kafka Connect. Dessa forma que nós vamos manter os dois microserviços sincronizados, tá bom? Espero que tenha ficado claro esse conceito. E para que

**[01:40]** você consiga extrair tudo o que nós vamos ver aqui no decorrer deste módulo, é preciso que você já tenha um conhecimento prévio de Kafka, tá? É preciso que você já entenda o que é o Kafka, o que é um tópico, uma partição, um consumer group e assim por diante. Então, eu recomendo que você vá lá aqui, volte aqui na verdade, na plataforma da FullCycle e procure pelo curso de Kafka ministrado pelo Wesley, que é um curso muito interessante, que aprofunda bastante em vários conceitos do Kafka. Ali o Wesley também vai mostrar alguma parte prática, vai ter alguma parte prática ali mostrando como um produtor e um consumidor funcionam. Ele vai falar um pouco também sobre Kafka Connect, tá? Então, assim, se você fizer esse curso, você vai estar bastante preparado para desenvolver aqui os nossos consumidores de eventos na nossa aplicação, tá?

**[02:32]** Eu vou passar algum overview, eu vou revisar aqui alguns conceitos de Kafka e de Kafka Connect, porém isso é simplesmente para o caso de você já ter feito esse curso do Wesley há muito tempo, ou para o caso de você já ter trabalhado com o Kafka no passado, mas precise de recapitular alguns conceitos, tá bom? Então, vá lá, procure este curso, procure se aprofundar nisso, depois você volta e nós continuamos aqui com o nosso desenvolvimento da API do Catálogo de Vídeos. Espero que você esteja gostando, espero que você esteja animado e nós nos vemos na nossa próxima aula.

---

← [Testes da mutation SearchCategory](../m06-api-graphql-categoria/f337-m06-a13-testes-da-mutation-searchcategory.md) · [Conceitos básicos do Kafka](../m07-cdc-com-kafka-connect/f337-m07-a02-conceitos-basicos-do-kafka.md) →
