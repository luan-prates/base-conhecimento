---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 3
titulo: "Modelagem da entidade de genre"
duracao: "11:02"
status: transcrita
conteudo_id: 8639
video_id: "030fdd15-2de0-48cb-8a2e-00a7b3ff863f"
temas: []
---

# Modelagem da entidade de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Testes unitários da nova entidade de genre](../m10-entidade-genre/f330-m10-a02-testes-unitarios-da-nova-entidade-de-genre.md) · [Implementando o genre validator](../m10-entidade-genre/f330-m10-a04-implementando-o-genre-validator.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai implementar então o nosso agregado de gênero e toda a dependência dele, então gênero, gênero id e todo o objeto de valor se for necessário então vamos lá, vamos expandir aqui, search, java, se você tiver esse resource aqui você pode excluir, vou até excluir aqui que a gente não vai usar e já tinha um package de gênero, então eu vou usar ele, vamos criar uma nova classe chamada gênero, excelente, então ela vai ser o nosso agregado, então a gente tem que falar que ela é extente de agregate-root, agregate-root e a gente tem que passar um id nesse nosso agregado que vai ser o gênero id, que a gente ainda não tem e a gente vai criar aqui com o D maiúsculo também, tudo, id maiúsculo e esse nosso vai de stand de identifier, deixa eu só ver como é que está o nosso categoria de id, se é isso mesmo, é isso mesmo, identifier, e ele vai ser uma implementação muito parecida inclusive, então eu vou até copiar essa implementação aqui, vou copiar e colar aqui, deixa eu colapsar esse menuzinho, e a gente corrige só aqui, opa, colei no lugar errado, vamos até este cara aqui, a gente cola ele aqui, a gente muda o construtor, beleza, tudo que for categoria de id não vai ser categoria de id mais, vai ser gênero id, e excelente, é isso, nosso gênero id está

**[01:46]** criado, beleza, esse cara a gente vai usar aqui, então vamos fazer aqui da mesma maneira, e vamos começar a criar, modelar o nosso gênero, então eu vou começar implementando os métodos pertinentes da interface, pertinentes que a gente ajudou do Aggregate Router aqui, que é o Validate, colocado como final, e vamos deixar ele vazio por hora, e aí vamos criar aqui então o nosso construtor, que ele vai receber o gênero id, id, e passar pra frente, e aí vamos começar a modelar aqui então as nossas entidades, então private, string, name, modelar a nossa entidade, a nossa entidade de Vennura com os atributos necessários, então string name, private, boolean, active, private, list, category id, e aí por último o instant, vai ser o created at, deleted at, updated at, excelente, é o que a gente precisa, beleza, então a gente pode aqui embaixo gerar os nossos getters, então vamos lá, o get id, a gente já tem aqui em cima, não temos aqui em cima, então vamos gerar

**[03:29]** aqui, get id, get name, peraí que a gente tem o get id aqui sim, aqui no entity, então não precisamos subscrever, não faz sentido, get name, get categories, só que esse cara a gente não vai devolver as categorias direto, então a gente pode até encapsular no collections among unmodifiable list, pra que ninguém altere essas nossas categorias, a gente vai precisar também get created at, get updated at, e o get deleted at, esse among unmodifiable é importante porque só quem está dentro da entidade pode modificar esse valor, senão a gente começa a ter um modelo anêmico, onde pessoas fora da entidade estão mudando a nossa lista interna da entidade de gênero, então é um comportamento muito bizarro, não devemos ter, beleza, o nosso construtor, vamos deixar ele mais rico, ele vai precisar receber todas as propriedades aqui, então final string name, final boolean isActive, final instant created at, e aí os últimos dois, que é

**[05:12]** o updated at e o deleted at, show de bola, vamos setar aqui então, diz name igual a name, diz.categories igual a categories, autocategories aqui, final list, categoria id, categories, diz.active igual a isActive, diz.created at, get, updated at, deleted at, diz.deleted at igual a deleted at, deleted at, e aqui faltou usar o correto, beleza, já temos o nosso construtor, a gente já pode também criar o nosso factory method, public static genra, new genra, que recebe string a name, e o final boolean, e aí retorna o new genra aqui, e aí a gente vai fazer igual que fizemos para o categoria, então genra id ponto unique, vamos gerar um novo id, para a

**[06:55]** gente usar no construtor, a gente vai também final var now igual a instant ponto now, e final var deleted at igual a isActive, null, dois pontos now, show de bola, então vamos passar para frente, então unid, depois é a name, isActive, a gente vai colocar um newArrayList aqui para passar uma lista vazia, e eu estou passando um newArrayList porque eu quero passar uma lista mutável mesmo, se eu passar list.auth ele cria uma lista imutável, assim como o collection.emptyList, depois a gente vai colocar now, now, e o deletedAt, excelente. A gente também pode criar já o método, o factory method with, que também vamos precisar aqui, deixa eu só copiar esse construtor, é mais fácil, daí a gente só vai editar ele aqui, com, e aí chamando return new genra, passando todos os parâmetros aqui, categories, recreatedAt, reupdated, e aí deleted, então beleza, agora já temos um método com esses caras, e a gente

**[08:38]** também pode criar o with, fazendo um clone desses caras, recebendo um gênero e devolvendo um novo, uma nova substância de gênero, também podemos já deixar agilizado aqui, igual a gente tem para a categoria, então ele em vez de receber tudo isso, ele só vai receber a genra, e aí ele vai retornar um new genra, copiando as propriedades antigas, então, genra.name, genra.active, genra.categories, mas a gente vai chamar o newArrayList, eles vão ter a mesma referência, então ele vai gerar uma nova lista com base nos itens da lista anterior, e aí genra.createdAt é imutável, então não tem problema, updatedAt, genra.deletedAt, excelente, beleza, então, criamos os nossos caras aqui, vamos voltar lá para o nosso teste, para ver se ele está passando agora, voltar lá para o testezão, ou ver se ele está eventualmente ainda quebrado, vamos ver o que está faltando, ah, o isActive, como é que está o... ah, faltou aqui, isActive, excelente, agora temos também o isActive. Bom, vamos rodar os nossos testes, para ver se a gente

**[10:20]** termina o TDD, ah tá, falharam principalmente os que a gente não tem a validação ainda, então, esse cara faz sentido falhar, mas o primeiro que é um testezinho feliz, vamos ver se está passando, ficou de bola, o primeiro já está passando, nas próximas aulas a gente vai criar o validador de gênero, então, primeiro criamos o nosso agregado, nas próximas aulas a gente vai criar o validador, depois os comportamentos, atualizar, ativar e inativar, update, atualização, e de adicionar e remover categorias. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários da nova entidade de genre](../m10-entidade-genre/f330-m10-a02-testes-unitarios-da-nova-entidade-de-genre.md) · [Implementando o genre validator](../m10-entidade-genre/f330-m10-a04-implementando-o-genre-validator.md) →
