---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Entidade e repositório de Categoria"
aula: 5
titulo: "Definindo implementação em memoria do repositório de Categoria"
duracao: "02:37"
status: transcrita
conteudo_id: 13775
video_id: "b8685d67-2bd0-4a61-a7e5-7fd11d665e9f"
temas: []
---

# Definindo implementação em memoria do repositório de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Entidade e repositório de Categoria](f345-m04-entidade-e-repositorio-de-categoria.md)

← [Definindo contrato de repositório de categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a04-definindo-contrato-de-repositorio-de-categoria.md) · [Conhecendo o ElasticSearch](../m04-entidade-e-repositorio-de-categoria/f345-m04-a06-conhecendo-o-elasticsearch.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos essa saga aqui, nossa API do catálogo. Eu tenho que sempre lembrar, fica na cabeça o primeiro microserviço. Agora nós vamos partir para o repositório em memória da categoria, que vai nos ajudar aí em muitos testes, como a gente fez lá no microserviço número 1. E a gente vai ver que o repositório em memória de categoria é infinitamente mais simples do que a gente fez lá no microserviço número 1. Por quê? Porque não tem aquele método search que é a única coisa que a gente tem que fazer um apply filter no repositório em memória e colocar uma certa lógica. Como esse repositório de categoria não tem aquele método search, então o repositório em memória vai estender apenas da abstração em memória padrão que a gente tem e pronto. É só isso. Então vamos dar uma olhada aqui no VS Code. Olha só.

**[00:55]** Tem um repositório em memória que estende apenas do in-memory repository que não tem lá o método search. Nós só temos que definir duas coisas. Os sortableFields, que é os campos que nós vamos ordenar lá o findBy, que é o novo método que nós criamos, e o método que define a entidade. O que eu vou testar nisso? Posso testar até o sortableFields aqui, mas eu adicionei um teste somente para entidades, apenas para poder criar o teste e ter aqui uma referência, claro que eu poderia avaliar pensando em, porque teste como o Kent Beck fala, a gente cria o teste para poder passar e o teste ele tem que sempre te puxar o tapete, é para poder descobrir bugs.

**[01:48]** Eu poderia muito bem criar um teste aqui usando pelo menos o findby, para ver se a ordenação está funcionando. Seria interessante, seria um teste fácil de fazer também. Mas a gente tem aqui a pasta infra agora, com a pasta d e in-memory, e as duas implementações. Vale nem a pena criar isso aqui do zero. Então já está pronto também, não precisa de mais nada. Então nós já temos aqui a parte de repositório pronto. Agora nós podemos ir lá para o Elasticsearch. No Elasticsearch a gente vai ter muitas novidades, ir lá para o Elasticsearch. No Elasticsearch a gente vai ter muitas novidades, um banco de dados novo, vários desafios. Eu tenho certeza que você vai gostar bastante dos próximos conteúdos que a gente vai ver daqui para frente. Então, pessoal, vamos seguir a nossa saga. É isso aí.

**[02:36]** E até a próxima.

---

← [Definindo contrato de repositório de categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a04-definindo-contrato-de-repositorio-de-categoria.md) · [Conhecendo o ElasticSearch](../m04-entidade-e-repositorio-de-categoria/f345-m04-a06-conhecendo-o-elasticsearch.md) →
