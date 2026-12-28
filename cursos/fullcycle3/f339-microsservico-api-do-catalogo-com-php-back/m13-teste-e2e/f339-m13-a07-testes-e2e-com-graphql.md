---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Teste E2E"
aula: 7
titulo: "Testes e2e com graphql"
duracao: "05:50"
status: transcrita
conteudo_id: 11408
video_id: "5a99f6f4-b81f-4582-a6f5-29259c2a2e33"
temas: []
---

# Testes e2e com graphql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Teste E2E](f339-m13-teste-e2e.md)

← [Testes e2e api de categoria nao encontrada](../m13-teste-e2e/f339-m13-a06-testes-e2e-api-de-categoria-nao-encontrada.md) · [Testes e2e com graphql usando datasets](../m13-teste-e2e/f339-m13-a08-testes-e2e-com-graphql-usando-datasets.md) →

## Transcrição

**[00:00]** Então agora a gente vai fazer também os nossos testes de end-to-end com o GraphQL. Obviamente existem pacotes para fazer isso, pacotes utilizados pelo próprio pacote que a gente utilizou, que trabalha com o GraphQL, que é bem específico, mas a gente pode fazer algo também manual, que é o que eu vou procurar fazer aqui para ficar mais independente. Enfim, o que a gente vai fazer? Então eu vou criar aqui primeiramente, vou vir aqui no nosso terminal, Vou para a nova ClashTest, então vou pegar o artisan, make dois pontos, teste, esse cara aqui vai ficar dentro agora de GraphQL, com o nome de Category, GraphQL, teste, nunca esqueço o fiscos teste, eu passo a flag test para indicar que a gente vai trabalhar com o nosso feedtest do teste.

**[00:52]** Perfeito, tirou aqui o bonitinho para mim, e vamos nesse carinha aqui. Então dentro de feedtest, que é um teste de end-to-end, aqui o nosso GraphQL, e beleza. Então é nesse cara aqui que a gente vai fazer os nossos testes. Então vamos aqui, teste, end-to-end, GraphQL. E aqui a gente vai começar pelo nosso que lista todas as categorias, list all categories. Perfeito? Então, o que a gente vai fazer? Aqui a gente vai fazer a regressão do tipo post, o nosso end-point do GraphQL é GraphQL, GraphQL, isso é importante também, a gente validar no teste os end-points, etc.

**[01:41]** E a gente tem que passar os nossos parâmetros no body aqui, desse cara, para indicar as informações que a gente precisa. Então aqui eu passo uma carry, e nessa carry, a gente passa aqui uma string com as informações que eu quero que ele retorne. Bem como a gente fez lá no próprio post, por exemplo. Então se eu quero fazer uma carry em categorias, que a gente tem isso no GraphQL, a gente criou essa carry aqui, em categorias eu quero que ele me retorne, no caso, o id e o, não é verbo, id e o name. E podia falar que retorna também a description. A gente podia fazer vários testes para verificar se um retorna a description, enfim.

**[02:27]** Beleza, essa basicamente é a nossa carry, a gente está fazendo uma carry bem manual mesmo, passando aqui no body, essas informações que eu preciso. Aqui a gente pode fazer um response dump, para verificar o que está retornando, é importante para a gente ter uma expectativa do que a gente tem. Vou fazer um CTRL J aqui, está passando e está aqui o nosso dump, perfeito. E agora é simplesmente validar, assim como a gente fez antes. Então aqui eu vou verificar se o status é ok. Vou deixar aqui um 200 para ficar diferente esse aqui, beleza. Próxima verificação que eu vou fazer também. Aqui um response, e aqui eu vou validar aquela estrutura. Então eu vou fazer um assert, assert, JSON, structure.

**[03:27]** E aqui qual que é a estrutura? Aqui ficou assert, JSON, structure. Estou errando a palavra aqui. Qual que é a estrutura? Então a gente tem um Deira, dentro de Deira tem as categorias, e 10 categorias. Então vamos verificar esse. Pode verificar até em quantidade também. Nós temos o Deira, dentro de Deira, o que aquilo tem? A gente tem as categorias, também temos as categorias, e dentro das categorias, agora a gente tem um array. Então eu quero validar estruturas de cada item dentro do array, então eu coloco um asterístico.

**[04:14]** E dentro de cada item, isso que é bem importante de verificar, eu quero verificar que retornou apenas esses valores, o id e o name e a description. Vamos verificar aqui, retornou o id, o name, e a description. Não pode retornar nada além disso, porque se retorna, por exemplo, o executive, eu não pedi essa informação, então não tem que retornar. Vamos rodar aqui o nosso teste. Vou dar um .tj Voilá, passou. Perfeito. E, se eu quiser reproduzir aquela verificação também, JSON count, eu posso. Então eu espero 10 registros, 10 registros dentro de Deira.categories Vamos ver se vai dar certo.

**[05:11]** Roda aqui, está passando bonitinho. Então está retornando 10 registros dentro dessa estrutura do nosso objeto JSON, e cada item com essa estrutura bonitinha. Aqui uma alternativa que a gente pode fazer também é trabalhar com dados, ou seja, receber esses dados aqui para mudar essa dinâmica. Vamos receber aqui os IDs, e que mudaria essa, ou seja, que eu conseguiria fazer esse mesmo teste várias vezes para modificar o que eu quero de expectativa. Enfim, aqui já está ok, e a gente está validando exatamente como tem que ser. Só removo nosso dump, rodo de novo, e perfeito.

---

← [Testes e2e api de categoria nao encontrada](../m13-teste-e2e/f339-m13-a06-testes-e2e-api-de-categoria-nao-encontrada.md) · [Testes e2e com graphql usando datasets](../m13-teste-e2e/f339-m13-a08-testes-e2e-com-graphql-usando-datasets.md) →
