---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de Categoria"
aula: 1
titulo: "Criando o document da categoria"
duracao: "08:25"
status: transcrita
conteudo_id: 11168
video_id: "585d4deb-8998-478a-ac23-70dcb0d72c39"
temas: []
---

# Criando o document da categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de Categoria](f334-m07-gateway-de-categoria.md)

← [Configuração de testes integrados do elasticsearch com testcontainers](../m06-configurando-elasticsearch/f334-m06-a08-configuracao-de-testes-integrados-do.md) · [Criando o elasticsearch repository da categoria](../m07-gateway-de-categoria/f334-m07-a02-criando-o-elasticsearch-repository-da-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e bem-vindos a mais um módulo. Neste módulo, a gente vai criar a implementação do Gateway de categoria se conectando ao nosso querido Elasticsearch. E aí, ao final do módulo, a gente vai poder subir a nossa aplicação, brincar lá no GraphQL, na UI do GraphQL, e poder ver que a gente está, de fato, persistindo e listando coisas, categorias direto do banco de dados do Elasticsearch, e não mais em memória. Então, a gente tem bastante coisa para fazer. Na aula de hoje, a gente vai começar modelando o nosso document.

**[00:48]** Aqui, quando a gente fala de Elasticsearch, um banco não relacionado, a gente trata desse caso especificamente de document e não entity. E eu acho até que a gente já tinha criado aqui um document e um category. Então, a gente já tem criado, mas a gente vai finalizá-la. Vamos criar um package chamado persistency e vamos mover para lá. Beleza, então a gente já tem o nosso document aqui com o nome do index, category, já temos o nosso identificador, e a gente vai adicionar alguns outros campos. Então, dentre eles o name, que é o nome da categoria, e o nome da categoria vai levar uma annotation chamada multi-field, porque é um campo que vai ser indexado como se fosse dois campos, de maneiras diferentes.

**[01:52]** Então, o primeiro dele, que é o main field, ele é um campo, um field do tipo text, e o name é name mesmo, o próprio nome do campo. E aí a gente vai ter um outro campo, no caso a gente vai ter um único campo, deixa eu ver se eu posso colocar direto, eu acho que não, inner field, suffix. A gente vai ter um campo que o nome dele vai ser o mesmo do principal, mas com um sufixo ponto keyword, e do tipo keyword.

**[02:40]** Beleza, ele é um array, mas ele suporta declarar um só. Eu não lembrava se isso era possível ou não, mas é possível. Então, o que é isso aqui, só para eu explicar para vocês. Lembra lá na aula, acho que em uma das primeiras aulas de uma aula anterior, quando eu dei um contexto sobre Elasticsearch, eu expliquei que existe o tipo text, que ele é indexado de várias maneiras, e ele é usado para justamente fazer uma busca full text. E existe o tipo keyword, que ele indexa palavra por palavra, e não uma análise daquelas palavras. E o tipo keyword é usado para ordenação, e agora já me fugiu, eu expliquei lá na aula, a gente volta lá, a gente também tem um módulo aqui do curso falando sobre Elasticsearch, mas ele é usado para ordenação e para alguma outra palavra, que agora não me lembro, para busca exata, exatamente. Então é muito usado para identificadores.

**[03:47]** Continuando aqui então, a gente vai declarar agora um private string description. No fim, isso aqui a gente nem vai usar, mas ok. Ele é do type text, porque ele vai ser indexado, é para buscar full mesmo. Description. A gente vai ter também o nosso querido boolean active, ele é um field do tipo field type. É booleano, booleano, name igual active. Agora a gente vai ter também o nosso querido instant, instant, createdAt, arroba, field, type, date, date nanos, vamos só de date mesmo, cujo name é createdAt com underline.

**[05:01]** E agora a gente tem os outros dois que é muito parecido com isso aqui, então eu vou colocar aqui, e esse aqui é o updatedAt, e esse aqui é o deletedAt, show de bola, já temos aqui quase tudo do nosso document. Agora a gente vai criar um constructor que recebe todos os parâmetros, deixa eu fazer o seguinte, vamos colocar aqui, outInsert, constructor, com todos os parâmetros, final, final, final, j, j, j, final aqui, e eu gosto de quebrar a linha aqui embaixo. Constructor vazio a gente não vai precisar, beleza, agora a gente vai ter também um public static, a gente vai ter um factory method recebendo quem? Exatamente, ela, categoria, aCategory, e a gente vai retornar newCategoryDocument e aCategoryId, aCategoryName, aCategoryNameActive, aCategory.Active, na verdade é a descrição, aCategory.DescriptionActive,

**[07:01]** aCategory.CreatedAt, aCategory.UpdatedAt, aCategory.DeletedAt, show de bola, e aí depois os nossos queridos outInsert, getters e setters pra tudo. Show de bola, por hora é isso que a gente vai precisar, ah, falta o toCategory, public, category, toCategory, return newCategory, opa, category.with, vamos copiar isso aqui tudo, trazer pra cá, alt, j, j, j, j, ae, agora sim, perfeito, temos o nosso document, tudo bonito e bem feito aqui pronto para ser usado, e no vídeo de hoje é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Configuração de testes integrados do elasticsearch com testcontainers](../m06-configurando-elasticsearch/f334-m06-a08-configuracao-de-testes-integrados-do.md) · [Criando o elasticsearch repository da categoria](../m07-gateway-de-categoria/f334-m07-a02-criando-o-elasticsearch-repository-da-categoria.md) →
