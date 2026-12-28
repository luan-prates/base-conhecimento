---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "GraphQL"
aula: 2
titulo: "Criando types no graphql"
duracao: "07:53"
status: transcrita
conteudo_id: 11161
video_id: "f8dfc45e-adb6-4423-b246-e6045f6c7b46"
temas: []
---

# Criando types no graphql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [GraphQL](f339-m10-graphql.md)

← [Boas-vindas ao módulo de graphql na prática](../m10-graphql/f339-m10-a01-boas-vindas-ao-modulo-de-graphql-na-pratica.md) · [Criando query de listar categorias com graphql](../m10-graphql/f339-m10-a03-criando-query-de-listar-categorias-com-graphql.md) →

## Transcrição

**[00:00]** Então agora nós vamos efetivamente começar a nossa brincadeira com o GraphQL. Então se a gente olhar essas configurações, tem a gente config, tem esse arquivo aqui chamado GraphQL, dele aqui. E nesse arquivo a gente vai definir as configurações dele, desde medidas que eu quero aplicar, qual que é o prefixo pra acessar, o nosso sequestro GraphQL e tudo mais, então tudo vai ficar aqui. Nós temos aqui nossos esquemas, tem esse aqui ó, nosso esquema, e aqui a gente cria nossas queries. Então queries é pra consulta, mutation pra criar e a gente tem que definir nossos tipos e quais são os verbos que a gente vai aceitar as requisições. Então aqui tá tudo ok, esse pacote entrega tudo de graça, então vamos criar primeiramente os nossos tipos. Então a gente tem que criar um tipo pra lidar com as categorias, então vamos trabalhar com esses tipos.

**[00:48]** Para isso a gente pode vir aqui no app, eu vou criar aqui um novo diretório chamado por exemplo, GraphQL, ele foi um arquivo, vai ter esse cara aqui, mande app, a gente vai criar o nosso GraphQL, types, e eu vou chamar esse cara aqui de, por exemplo, categória categória, type. Então vamos trabalhar nesse cara aqui. Primeiro eu vou definir no namespace, qual que é o namespace? É app, GraphQL, qual é o nome que a gente definiu, só que foi errado, ficou bom, ficou lado, então GraphQL.

**[01:42]** Aí, mudou até a cor. GraphQL, temos os nossos types, o nome desse cara aqui, deixa eu colocar o nome do arquivo, categória, type. Vou definir os tipos desse carinha aqui. Então, nesse type, primeiro o que a gente faz? A própria documentação desse package, lembrando que a gente tem esse package instalado, que é esse daqui. Então temos esse packagezinho, esse daqui, esse perbing, ele facilita pra gente. A gente define que é uma propriedade protegida, chamada attributes, que recebe um array, e nesse array a gente poderia relacionar esse cara aqui com um móvel, no caso a gente não tem nenhuma relação com o móvel, a gente tem um banco de dados aqui, só pra definir esse nome, esse nome é importante, chamar de categoria, singular, e eu posso mandar a inscrição, então a description, aí eu posso ir aqui, que vai retornar um array, beleza.

**[02:48]** A gente deu o nome e a description. Se tivesse com móvel eu poderia relacionar aqui, no caso não tem, mas não faz sentido relacionar. A gente precisa definir um método, esse método é public, então public function fields, chamado fields. Antes disso, me ajuda a completar aqui, porque faltou esse cara aqui, expandir, GraphQL types. Deixa eu ver se eu acho ele aqui. GraphQL types. A realidade é simplesmente type, que vem desse pacotezinho.

**[03:33]** Perfeito. Vamos continuar aqui atrás. GraphQL types, que é o melhor. Aí. Beleza. Agora fica mais fácil a gente fazer o outro conteúdo. Então fields, vou reescrever o método, então public function fields, aí nesse fields eu retorno um array com todos, ou seja, as informações que a gente tem em uma categoria, trabalhando exatamente com os tipos desse carinha. Então o que a gente tem aqui? Que terrábia esse cara aqui, por isso que ainda não está me ajudando nesse autocomplete. Esse type daqui, vou importar de novo. Vem desse suporte.

**[04:19]** Use. Tá aqui. Vem daqui. Agora sim. Alguns detalhezinhos, só primeira vez que é difícil, depois a gente simplesmente copia e cola. Perfeito. E agora sim. Aqui, eu falo quais são os tipos que a gente está trabalhando. A gente tem uma coluna id. Esse id, esse é o array, para a gente passar o tipo dele. Qual que é o tipo desse cara? Aqui a gente pega esse type, agora esse type daqui vem deste definition type. Exatamente desse cara.

**[05:07]** Por isso que eu renomei esse aqui para type, porque é o type. É o type para não confundir. Então, muitos tipos. E aqui ele tem vários tipos que ele trabalha. Então, por exemplo, aquele é non-null. Esse valor é non-null. Eu faço qtip. Esse cara, ele é um string, já que ele é um id. Perfeito? Esse branquinho tem vários tipos aqui. E eu posto um descriptor. Isso ajuda muito no momento que o cliente for consumir esse nosso BFF. Vou chamar aqui id. Então, a gente tem um id. Na mesma pegada aqui, a gente tem o name. Beleza? Então, eu passo o name do type, description.

**[05:53]** Vamos chamar aqui de name. A gente tem a description. Todos aqui são non-null. A gente tem agora, o executive muda um pouco. Então, temos aqui o executive. O tipo dele agora também é non-null. Não precisa falar que ele é non-null. Mas, eu vou falar aqui que o tipo dele é boolean. Desde que ele tem essa opção. Perfeito? E aqui eu posso lá, a descrição. Executive. Não sei se a categoria está ativa ou não. E por último, a gente tem o nosso rate at, que é do tipo string.

**[06:47]** Então, nós temos o rate at. Você escolhe simplesmente o tipo string, se eu quiser. Se eu quiser forçar aquele não é null. De qualquer forma, nunca vai ser null, né? Porque a gente tem que ter essa informação. Beleza? Só para mostrar as variações. Perfeito? Perfeito. Perfeito? Acho que é isso. Acredito que não esqueci nada. Uma vez que a gente escolheu esse tipo. Agora a gente vem nessa carinha aqui e passa esse tipo. Eu pego o namespace dele e faço ele de forma bem declarativa. Passo o namespace full. Passo types. E aqui a gente tem o nosso GraphQL type. Esse type aqui é interessante. A gente dá um alias para ele.

**[07:33]** Esse mesmo alias, esse nome, a gente colocou aqui. Até agora. É mais fácil de lidar com esses tipos. Então nós temos um tipo para lidar com categoria. E está tudo aqui definido bonitinho. Então o nosso primeiro passo era justamente criar um type. Com esse type agora a gente consegue lidar com a quantidade de forma bem fácil. Na verdade aqui é tudo bem simples.

---

← [Boas-vindas ao módulo de graphql na prática](../m10-graphql/f339-m10-a01-boas-vindas-ao-modulo-de-graphql-na-pratica.md) · [Criando query de listar categorias com graphql](../m10-graphql/f339-m10-a03-criando-query-de-listar-categorias-com-graphql.md) →
