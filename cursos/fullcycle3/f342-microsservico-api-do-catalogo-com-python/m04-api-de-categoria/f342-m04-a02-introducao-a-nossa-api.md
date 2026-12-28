---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "API de categoria"
aula: 2
titulo: "Introdução à nossa API"
duracao: "02:45"
status: transcrita
conteudo_id: 14937
video_id: "a4967c00-db0b-4c91-b819-de8dac21ed9b"
temas: []
---

# Introdução à nossa API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [API de categoria](f342-m04-api-de-categoria.md)

← [Testando ElasticsearchCategoryRepository.](../m04-api-de-categoria/f342-m04-a01-testando-elasticsearchcategoryrepository.md) · [Criando Category Domain](../m04-api-de-categoria/f342-m04-a03-criando-category-domain.md) →

## Transcrição

**[00:00]** Bem-vindos ao nosso módulo 4, onde a gente vai finalmente começar a desenvolver a nossa API. Então, até agora a gente praticamente não escreveu código Python nenhum, né? A gente estava só com configuração de Apache Kafka e tudo mais. Então, agora a gente finalmente vai começar a desenvolver um pouco de código. Então, eu gostaria só de fazer uma breve revisão de como vai ser a nossa API, tá bom? Então, lembrando, a gente vai ter ter acho que eu tenho aqui nas nossas anotações a importante caso você esteja meio perdido não sabe exatamente como seu código ficou fez os testes ali não sabe exatamente qual configuração de estar lembra sempre de fazer um git checkout para tag aqui m3 tá bom ou m3.4 que foi a nossa última é que aí você vai estar no mesmo estado antes da gente inicializar o módulo 4. Então, por exemplo, você pode fazer aqui um git checkout, git checkout tags m3, tá bom? Como deve estar esse seu estado atual?

**[00:54]** Deve ter esse docker-compose com o MySQL, o Kafka, o Connect, o Connect Setup e o Elasticsearch definidos, tá bom? E, inclusive, um docker-compose up, inclusive, um Docker Compose up assim, deve subir todos esses serviços. Então, o Kafka, você vê que é o Kafka, o MySQL, todos eles sendo inicializados. E também ele deve rodar aquele nosso Connect Setup, registrando também o seu conector do Elasticsearch Sync e do Debezium. Então, é nesse estado que a gente deve estar agora, pra continuar aqui prosseguindo o nosso desenvolvimento. Beleza? Então, uma breve introdução aqui à nossa API. A gente já tinha até visto antes, né? Não vou ficar mostrando aqui de novo, mas basicamente vai ser uma API super simples que consegue fazer aqui uma rota categories e que tem todas essas opções de paginação, ou seja, um page e prepage.

**[01:46]** E caso e que tem todas essas opções de paginação, ou seja, um page e prepage, e caso você não lembre, literalmente o prepage eu digo quantos elementos vão ser retornados em cada requisição, digamos assim, em cada página, e a página eu digo justamente em qual página eu estou. Então se ao todo eu tenho 10 elementos e eu falo que o meu prepage é 5, eu vou ter duas páginas, cada uma com 5 elementos. Aqui eu vou ter um sort, dizendo por qual atributo eu vou estar fazendo a ordenação e a direção dizendo qual direção, ascendente ou decrescente eu vou estar fazendo crescente ou decrescente ou ascendente e descendente eu vou estar fazendo aqui a minha ordenação e eu também tenho essa busca que vai literalmente buscar um valor dentro de um atributo e é básico dentro de um desculpa, ao longo de todos os nossos documentos indexados e esse aqui é o nosso contrato, tá? Então nessa aula aqui é basicamente só pra gente se situar onde nós estamos, qual vai ser a nossa API de catégoras que a gente vai começar a construir tá bom? E daqui pra frente a gente vai começar a realmente criar ali o nosso use case, o nosso domínio e tudo mais e eu

---

← [Testando ElasticsearchCategoryRepository.](../m04-api-de-categoria/f342-m04-a01-testando-elasticsearchcategoryrepository.md) · [Criando Category Domain](../m04-api-de-categoria/f342-m04-a03-criando-category-domain.md) →
