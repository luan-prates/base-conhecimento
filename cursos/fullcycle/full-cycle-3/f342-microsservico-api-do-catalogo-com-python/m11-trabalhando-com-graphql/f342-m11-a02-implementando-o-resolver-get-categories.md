---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Trabalhando com GraphQL"
aula: 2
titulo: "Implementando o resolver get_categories"
duracao: "04:03"
status: transcrita
conteudo_id: 15042
video_id: "bade810b-e547-4584-aee6-8e4e346820b8"
temas: []
---

# Implementando o resolver get_categories

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Trabalhando com GraphQL](f342-m11-trabalhando-com-graphql.md)

← [Definindo nosso GraphQL schema](../m11-trabalhando-com-graphql/f342-m11-a01-definindo-nosso-graphql-schema.md) · [Passando argumentos para a API](../m11-trabalhando-com-graphql/f342-m11-a03-passando-argumentos-para-a-api.md) →

## Transcrição

**[00:00]** Pessoal, acabei comentando na outra aula e esqueci de mostrar o diagrama rapidinho. Só lembrando que esse aqui, quando eu falo do Clean Architecture, eu sempre estou falando desse diagrama aqui, tá bom? Onde a gente pode ver que as nossas entidades estão sempre aqui no centro, né? E ele aponta de fora para dentro. Então, a gente chama de detalhes tudo que está mais para fora. É justamente essa ideia que a gente está aqui nessa camada de web, junto mais ou menos ali com o controller, tem os presenters e tudo mais mas a gente está nessa camada aqui de fora, é onde a gente vai implementar esse nosso resolver, tá bom? que é nada mais do que um avio também do Django, que é literalmente aquela entidade que vai receber uma requisição e vai chamar um caso de uso e retornar esse caso de uso ou melhor, o output desse caso de uso no formato esperado. Bom, então sempre que eu falar Clean Architecture e tudo mais, eu estou falando desse diagrama aqui, ok?

**[00:48]** Então, gente, vamos implementar aquele nosso GetCategories, que por enquanto está só retornando dados mocados, e vocês vão perceber que a implementação é bem, bem simples, né? A gente basicamente tem que chamar o nosso UseCase e retornar a resposta do nosso UseCase. Então, para isso, eu vou fazer o seguinte. Eu vou criar aqui o nosso useCase igual a listCategory. Repository igual a Elasticsearch Category Repository. Vamos importar ele aqui. Importamos o nosso useCase. Aqui a gente está definindo qual repositório a gente vai utilizar. No nosso caso, eu quero utilizar realmente o Elasticsearch Repository. Para a categoria. E aí a gente tem que dar um execute, né? Um output.execute. Mas qual que é o problema entre aspas aqui? É que esse output, ele não é um result ele não é o meta aqui do GraphQL, nem nada do tipo. Ele é o tipo próprio dele, tá bom? Ele tem o... vamos lá ver aqui o nosso execute aqui é o listoutput, tá vendo? Ele é bom ele tem o vamos lá ver aqui o nosso execute aqui o list output tá vendo ele é ele tem uma tipagem parecida mas é claro que não são os mesmos tipos então a gente precisa fazer um mapeamento do nosso output do use case para o nosso output né digamos assim da nossa API mais uma vez muito similar com o que a gente chama de serialização. Então, sem mais enrolação, deixa eu passar aqui o input padrão só.

**[02:07]** Input igual listCategory. CategoryInput. Com dados default por enquanto. Beleza. Importamos aqui. E a gente vai fazer o seguinte. Return result. A gente vai ter data igual uma lista de... Olha, ele até está me facilitando aqui para mim, tá bom? Olha só, eu estou utilizando list comprehension para montar o data dele. Lembrando que esse category aqui é o nosso category desse arquivo, e não o nosso category domain. Mas esses categories aqui em output.data são realmente do domain. Então, mais uma vez, percebe que a dependência é da nossa API, da camada mais externa para a camada mais interna O nosso caso de uso depende da identidade de categoria E a nossa rota graficial, o nosso resolver Ele depende também do output desse caso de uso Que no caso é um output.data definido aqui Então a gente montou o data e a gente precisa montar o meta também Que vai ser igual a meta E aí eu vou passar... Opa, vamos seguir aqui. Perfeito. Page igual output.meta.page, output.meta.prepage, meta.sort, meta.direction. E assim a gente monta o nosso resolver. E eu acredito que com isso a gente já possa agora... Deixa eu abrir aqui a nossa API mais uma vez, vou dar um reload só por via das dúvidas, rodar, e você vai perceber que a nossa resposta agora já está trazendo realmente os dados do nosso repositório, lembra? Que estão lá na nossa API, olha que legal. E se eu quiser aqui também, por exemplo, description, ele vai trazer o description de cada um deles, perfeito como a gente quer, e se quiser também, até esqueci o outro, a read, né? Por exemplo, traz os IDs também de cada uma das nossas categorias.

**[03:51]** E é claro que você também pode querer o meta, por exemplo, quero saber a página, page, sort e direção, e ele retorna aqui embaixo. Tá vendo? Olha o nosso contrato, bem parecido com o nosso contrato da nossa API, o meta aqui e os nossos ter aqui, perfeito?

---

← [Definindo nosso GraphQL schema](../m11-trabalhando-com-graphql/f342-m11-a01-definindo-nosso-graphql-schema.md) · [Passando argumentos para a API](../m11-trabalhando-com-graphql/f342-m11-a03-passando-argumentos-para-a-api.md) →
