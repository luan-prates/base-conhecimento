---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do CDC de Categoria"
aula: 2
titulo: "Incluindo a biblioteca do kafka no projeto"
duracao: "03:57"
status: transcrita
conteudo_id: 11805
video_id: "9ef088a5-9531-49d1-917e-d0d2d7c5b515"
temas: []
---

# Incluindo a biblioteca do kafka no projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do CDC de Categoria](f334-m09-kafka-listener-do-cdc-de-categoria.md)

← [Boas-vindas ao módulo de listener de categoria](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a01-boas-vindas-ao-modulo-de-listener-de-categoria.md) · [Conectando a aplicação para consumir do kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a03-conectando-a-aplicacao-para-consumir-do-kafka.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos bem-vindos a mais uma aula e, bom, vamos lá. O que a gente vai começar fazendo aqui no nosso projeto, né? Vamos começar incluindo, obviamente, as dependências que vamos utilizar para consumir do Kafka. Então, vamos abrir aqui a parte de infrastructure, build.gradle, e aí já tem algumas coisinhas aqui. A gente vai adicionar mais. Então, vamos adicionar aqui. Deixa eu duplicar esta linha e a gente vai adicionar... Deixa eu trazer para cá, que eu acho que fica mais fácil. A gente vai trazer a Spring Kafka Maven.

**[00:51]** Já ensinei para vocês várias vezes, é sempre assim que eu procuro dependência. Então, Spring Kafka Maven. Vou clicar no primeiro aqui, shortgradle.kotlin. E vamos trazer. Cadê? Aqui. Vamos colocar aqui embaixo, porque ele não é um módulo do Spring Boot. Ele é um módulo do Kafka e não precisa de versão. Beleza. Além desse, a gente também vai precisar do Spring Kafka Test. Então, vamos lá. Vamos trazer aqui. Spring Kafka Test. Spring Kafka Test. Beleza.

**[01:39]** Aqui, vamos trazer este. Test Implementation do... aqui. Spring Kafka Test. E não precisa de versão. Ah, só por conta do meu toque, né? Tudo está com aspa simples, então vamos deixar em aspa simples também. Beleza. E por último, este aqui a gente também vai trazer, que é o Kafka do teste container. Que a gente vai trabalhar mais pra frente na hora de fazer um teste integrado via teste container. E não Kafka embedado. Vou ensinar pra vocês como fazer os dois.

**[02:25]** Então, vamos esperar atualizar o projeto. A gente está na versão do Spring Boot 3.1.1, que já nem é uma versão... Spring Boot... já é uma versão até que está defasada. A gente vai atualizar essa versão muito em breve. Está na 3.1.4. Vamos atualizar em breve, mas não agora. Então, vamos ver atualizando aqui todas as dependências, né? Trazendo as novas dependências. Aqui a gente consegue ver o download delas. Vamos lá. Belezinha, bastante coisa.

**[03:31]** Aí, beleza. Build sucessful. Opa, peraí, está baixando mais coisa. Aí, agora sim, finalizou. Então, todas as dependências baixadas com sucesso. Na próxima aula a gente já começa a usar, vai começar a indexar aqui. Valeu!

---

← [Boas-vindas ao módulo de listener de categoria](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a01-boas-vindas-ao-modulo-de-listener-de-categoria.md) · [Conectando a aplicação para consumir do kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a03-conectando-a-aplicacao-para-consumir-do-kafka.md) →
