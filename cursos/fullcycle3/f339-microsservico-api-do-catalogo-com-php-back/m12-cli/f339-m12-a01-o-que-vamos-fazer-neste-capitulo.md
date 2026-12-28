---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "CLI"
aula: 1
titulo: "O que vamos fazer neste capítulo"
duracao: "01:41"
status: transcrita
conteudo_id: 11213
video_id: "e3ae27ea-a5a1-47a1-b775-23067242069d"
temas: []
---

# O que vamos fazer neste capítulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [CLI](f339-m12-cli.md)

← [Interceptar handlers de exceptions](../m11-api-rest/f339-m11-a03-interceptar-handlers-de-exceptions.md) · [Exportar dados do elasticsearch para a base de testes](../m12-cli/f339-m12-a02-exportar-dados-do-elasticsearch-para-a-base-de.md) →

## Transcrição

**[00:00]** Antes de efetivamente trabalhar com o nosso teste, eu vou fazer uma melhoria que vai ser bem interessante. Não é uma melhoria, mas eu vou preparar o ambiente, o terreno, para a gente conseguir fazer os testes de forma mais precisa. Porque, por exemplo, quando a gente tem um banco de dados, o que a gente faz? A gente criou uma vector, que vai lá e polvou o nosso banco de dados com vários valores fakes. Então, quando a gente consegue testar, insere 10 registros, então eu vou ter 10 registros para verificar a quantidade de registros que tem, retornar os 10 registros, seu filtro, enfim, para a gente ter um controle disso. No caso, o nosso teste vem do Elasticsearch, que é um serviço separado. E a gente sempre tem que pensar também no nosso processo de CI. Por mais que seja um serviço externo, eu consigo subir no meu processo de CI um container, um serviço ali para rodar justamente o Elasticsearch, onde eu jogo dados para dentro dele, e depois a gente consegue importar esses dados para dentro do Elasticsearch, e consegue fazer então os nossos testes, para garantir que realmente as coisas estão funcionando do jeito que tem que funcionar. Então, para preparar esse ambiente, o que a gente vai fazer agora? Nós vamos criar neste módulo justamente um projeto, um CLI, que vai importar dados do Elasticsearch para o nosso projeto, e um que vai exportar. Então, a gente vai ter dois comandos aqui, que nós vamos criar a partir de agora. Obviamente, especialmente a parte de exportar, que vai pegar os dados que a gente tem no Elasticsearch hoje, e jogar para dentro de um arquivo, para a gente conseguir fazer o dumping dele depois. Hoje eu poderia trazer esse arquivo pronto, mas eu acho interessante a gente fazer aqui do zero, mostrar aqui pelo menos o código pronto, e como a gente pega dados do Elasticsearch, e cria um arquivo, um arquivo CSV, por exemplo, que a gente vai utilizar depois como base de testes. Então, é exatamente o que a gente vai fazer a partir de agora. É isso aí, e bora ver na prática como isso vai funcionar.

---

← [Interceptar handlers de exceptions](../m11-api-rest/f339-m11-a03-interceptar-handlers-de-exceptions.md) · [Exportar dados do elasticsearch para a base de testes](../m12-cli/f339-m12-a02-exportar-dados-do-elasticsearch-para-a-base-de.md) →
