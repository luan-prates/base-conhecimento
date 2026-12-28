---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Configurando ElasticSearch"
aula: 6
titulo: "Configuração de testes integrados sem elasticsearch"
duracao: "09:46"
status: transcrita
conteudo_id: 11165
video_id: "56d8e788-7e61-4e38-a0dc-e90dc26585d5"
temas: []
---

# Configuração de testes integrados sem elasticsearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Configurando ElasticSearch](f334-m06-configurando-elasticsearch.md)

← [Conectando a aplicação ao elasticsearch](../m06-configurando-elasticsearch/f334-m06-a05-conectando-a-aplicacao-ao-elasticsearch.md) · [Atualizando para spring boot 3.1.1 e adicionando testcontainers](../m06-configurando-elasticsearch/f334-m06-a07-atualizando-para-spring-boot-3-1-1-e-adicionando.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai configurar os integration tests, os testes de integração, para que eles não dependam do Elasticsearch. Lembra que nas últimas aulas a gente andou configurando o Elasticsearch? Então agora a gente vai fazer esse ajuste. Vamos ver como é que está aqui os nossos testes. A gente tem um testezinho que ele está com o nosso GraphQL Controller Test. Ele roda como integration test, mas ele usa esse cara específico aqui para configurar só o que precisa. Então se a gente rodar os testes aqui, vamos rodar todos os testes da aplicação mesmo, não tem problema. Depois a gente roda só aqui debaixo. Tudo vai passar com sucesso. Eu vou deixar o teste rodando aqui embaixo. E o que a gente vai fazer aqui agora? Vou colapsar isso aqui, vou dar uma encurtada aqui também. A gente vai mexer nesse integration test.

**[01:05]** Por quê? Porque se a gente for lá no nosso integration test, a gente tem essas propriedades aqui, mas se a gente for executar um teste com essa annotation, ele vai quebrar. Inclusive acho que para ficar mais didático, o que eu vou fazer aqui? Eu vou dar um alt insert no package e vou chamá-lo de application. Ele vai ficar fora do infrastructure. Aqui no application, eu vou colocar um simples teste mesmo, createCategoryUseCaseIT. É um teste bem dummy só para a gente ver que ele vai estar quebrando e depois a gente ir corrigindo ele. Inclusive isso aqui tudo, menos o apiTest, ele deveria estar fora, então já vamos corrigir.

**[02:06]** A gente já faz o refactor aqui para fora e deixa só o apiTest aqui dentro. Beleza. Então, o que a gente vai fazer? Vamos fazer um simples teste besta, escrito teste aqui mesmo, jupyter, e aí assertions assert, vou deixar um assert true aqui, mas vamos rodar como integration test também, mas ele com certeza não vai chegar até aqui, porque ele vai reclamar, opa, ele chegou até aqui, peraí, porque ele, bootstrap elasticsearch, bom, como a gente ainda não tem nenhum repository do elasticsearch, ele está nos enganando, ele está nos enganando justamente por conta disso, porque a gente não tem ainda um repository.

**[03:14]** Então vamos fazer assim, a gente excluiu na aula passada, a gente criou isso aqui para testar, a gente vai de novo, categoryRepository, extends elasticsearchRepository, cujo id é string, e a gente não tem o categoryEntityDocuments, então a gente vai criar aqui só para ser didático, só para a gente ver falhando, opa, altinsert, javaclass, document, indexName, categories, e a gente vai ter aqui um string id, cujo key, cuja chave é id, beleza, vamos ver se só com isso ele já vai funcionar, vamos ver, vamos executar aqui, ver se ele já vai quebrar tentando se conectar com um elasticsearch, beleza, então ele já quebrou, porque ele justamente couldn't find persistent entity, opa, acho que eu coloquei errado aqui, entidade,

**[05:01]** e depois o id, beleza, quebrou, então conexão recusada, perfeito, então a gente tentou rodar o teste, e ele quebrou porque ele não tinha uma integração com o elasticsearch, ou seja, a annotation arroba integrationTest, ela não está muito útil para a gente, o que é um problema, porque muitas vezes a gente só vai querer rodar um teste integrado, mas que não de fato dependa de um cara externo, ficar subindo e descendo o contêiner de elasticsearch para cada teste aqui vai demorar muito, então o que a gente vai fazer nessa annotation aqui, aqui no Spring Boot Classes, eu vou colocar um ponto aqui no final, e a gente vai usar, cadê, exclude, é, perdão, não é aqui, é no arroba auto-configuration, cadê, enable auto-configuration, exclude, e a gente vai colocar aqui o, vamos só para não errar de novo, lá no development, a gente já colocou esse cara, elasticsearch repositories auto-configuration, então é esse cara aqui que a gente quer, beleza, agora se a gente tentar rodar os testes de novo, beleza, ele já está passando, eu já não tenho mais

**[06:42]** uma dependência com o elasticsearch, mas ainda não é tudo, tá, o que a gente vai fazer de extra aqui, porque que não é tudo, porque aqui no nosso gateway, ele é um in-memory gateway, mas imagine que na versão final a gente vai ter aqui um gateway que tem dependência para um repository, certo, então se a gente tentar executar a nossa aplicação, ou os testes aqui de novo no caso, sem esse repository configurado, ele vai falhar, porque ele não vai encontrar esse bin, correto, porque que ele não encontrou esse bin, porque a gente desativou justamente o elasticsearch repositories auto-configuration, então o que a gente vai precisar fazer de extra aqui, é definir aqui dentro, dentro de, aqui, auto-insert, integration test-configuration, esse cara, ele vai ser uma classe específica de test-configuration que a gente vai justamente utilizar para customizar, tá, a gente vai customizar, vamos deixar sem anotação, a gente vai customizar os bins que faltam, né, e justamente aqui no caso o repository, então, category-repository, category-repository-return moquito.moq, category-repository.class, e ele é um bin, e aí aqui no integration test, a gente vai colocar aqui no final, exatamente,

**[08:34]** o nosso querido integration-test-configuration.class, agora se a gente tentar executar o nosso teste, ele vai passar, e vai injetar aqui, né, uma instância dessa interface com o moquito. Perfeito, é isso, então a gente já está, já estamos fazendo passar o nosso querido integration-test, essa abordagem, né, ela é uma abordagem que assim, eu particularmente não gosto tanto, mas não temos uma última saída aqui com o Elasticsearch, a gente não tem mais uma implementação do Elasticsearch em memory, né, antes até tinha uma lib que era usada, mas ela foi depreciada em prol do test-container, e na minha visão usar o test-container toda vez que eu for fazer um teste integrado vai tornar a nossa suite muito lenta, eu prefiro deixar isso só para os end-to-end, e aí quando for o teste integrado a gente utiliza as artimanhas do moquito, né.

**[09:42]** Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Conectando a aplicação ao elasticsearch](../m06-configurando-elasticsearch/f334-m06-a05-conectando-a-aplicacao-ao-elasticsearch.md) · [Atualizando para spring boot 3.1.1 e adicionando testcontainers](../m06-configurando-elasticsearch/f334-m06-a07-atualizando-para-spring-boot-3-1-1-e-adicionando.md) →
