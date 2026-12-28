---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Genre"
aula: 10
titulo: "Fazendo atualização de uma so vez nos registros relacionados"
duracao: "11:58"
status: transcrita
conteudo_id: 14924
video_id: "58bf10bf-6d0e-45d7-aaed-29f2d2892a7a"
temas: []
---

# Fazendo atualização de uma so vez nos registros relacionados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Genre](f345-m08-genre.md)

← [Criando validação da exclusão e atualização em relacionados](../m08-genre/f345-m08-a09-criando-validacao-da-exclusao-e-atualizacao-em.md) · [Ajustes nos testes unitarios dos usecases de categoria](../m08-genre/f345-m08-a11-ajustes-nos-testes-unitarios-dos-usecases-de.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continua a nossa saga aqui na nossa API do catálogo Agora pra gente poder finalizar de vez a operação que envolve o gênero A gente tá mexendo agora na categoria Mas nós temos no momento ali que fazer No momento que eu fizer a atualização E fizer a exclusão da categoria Isso tem que incidir nos subdocumentos relacionados Então, nós temos aqui na parte da exclusão a chamada do update. E na hora que eu faço o update, também eu chamo o update. Então a mudança vai ser apenas no método update. Antes, nós estávamos fazendo dessa forma, usando ali o painless, a gente está vendo como ele é importante, passando todas as informações pertinentes aqui através dos parâmetros, que nos dá mais recursos para poder trabalhar, então a questão é aqui que nós vamos trabalhar com o modo transacional.

**[01:12]** Nós temos que fazer na mesma chamada HTTP todas as mudanças necessárias. Se eu fizer duas chamadas, a segunda pode dar errado, então eu tenho a operação feita pela metade. A gente não tem, tem banco de dados NoSQL que tem modo transacional. Por exemplo, o MongoDB tem lá o modo transacional dele, dá para trabalhar. O Elasticsearch não tem. Então nós temos que saber isso, temos que saber a importância do modo transacional e saber fazer a operação ficar consistente. Então, na hora que eu for fazer a atualização da categoria, eu vou atualizar tudo ao mesmo tempo aqui, porque se alguma coisa der falha, aí ele não vai garantir a... quer dizer, ele vai garantir que as mudanças não foram feitas.

**[02:07]** Então, na hora que eu for analisar o documento, eu tenho que fazer uma análise agora. Vou fazer um if se os dados do documento têm categories. Isso significa que vai ser um gênero ou vídeos. Então, para cada categoria que eu tiver lá dentro, nós vamos encontrar a categoria em questão e fazer a atualização do nome, do executivo e do deletedAt. Caso contrário, eu peguei o registro da categoria e faço a atualização como estava antes. Então, mudou um pouco, mas nem tanto assim.

**[02:58]** Aí, obviamente, com essa adição, seria interessante que aqui no teste Category, Elasticsearch repository, eu tivesse, deixa eu até ver se eu fiz a implementação de um teste de update, eu tenho esse teste aqui, ó Eu vou declarar ele No meu arquivo Elasticsearch PostalSpec, né Então eu tenho aqui o update E E o StorySpec, né? Então eu tenho aqui o update e todo o update nested categories, aí eu faço aqui a inclusão de uma categoria e aqui gero um documento com... eu poderia criar mais documentos também, né?

**[04:04]** Aí aqui agora na hora de fazer a consulta, ele está dando esse errinho aqui, mas vamos executar o teste só para poder validar. Quer dizer, eu poderia estar usando uma versão distinta do Elasticsearch, é justamente por causa dessa aqui. Vai ter que ter borin, né? Tá, aí aqui embaixo também Vou pegar Esses quatro aqui, modificar mais fácil Pronto Não tenho mais nenhum erro aqui, mas a ideia é justamente você criar ali o sub-documento com refresh igual a true, lembre-se disso, né?

**[05:17]** Aí eu vou mexer aqui na entidade, tá? Eu marco ela como excluída, está marcada aqui como excluída e faço a atualização. Obviamente aqui eu não tenho lá o caso de uso para poder impedir que isso aqui aconteça, porque isso aqui não estaria correto, mas aí na hora que eu faço a chamada, eu vou verificando as informações, se ele atualizou o registro da categoria e depois eu busco ali o meu subdocumento. Tem uma mudança que eu tenho que fazer aqui também na hora de passar os parâmetros, porque nós estamos usando aqui no parâmetro o category ID, eu não tenho esse category ID na hora que eu faço esse toDocument, eu vou ter o categoryategoryName e os outros. O Id está fora desse escopo, então a gente vai fazer aqui uma mudança. Eu vou passar tudo mais o CategoryId, que vem ali da entidade.

**[06:27]** Vamos ver se isso aqui vai resolver o nosso problema. Ele ainda não está atualizando aqui, né? Passei a nova entidade só verificando, eu to com refresh aqui só pra poder ver né se eu não estava esquecendo mas não tinha dado erro lá atrás então passei aqui o update e estou fazendo a pesquisa. Esse nosso id aqui na verdade pessoal, é até bom fazer aqui, colocar um id dessa forma que somar aqui com o id acho que fica melhor assim.

**[07:37]** Não que isso necessariamente vai corrigir o problema, mas isso aqui fica mais fácil. Porque a gente está preocupado exatamente com o idea sendo passado, né? Ele está preservando ainda, então, peraí que tem alguma coisa de errado aqui. Eu estou vendo se o source tem categories, será que eu coloquei Categories de forma correta? Sim. Está aqui Categories. A não ser que ele não tenha entrado nesse if aqui, né? Ele vai fazer a comparação do C ID com o category que está sendo passado.

**[08:29]** E na verdade o que está faltando aqui agora, não só a gente tem que pesquisar o documento, mas eu tenho o sub-documento também. Então eu vou ter que adicionar aqui um nested com um path para categories e aí vem o carry com mat, aí eu coloco onde categories.categoryid é igual a id da categoria porque senão eu estou recuperando o documento oficial mais os relacionados então agora provavelmente vai dar certo e ele tem que fazer outra mudança também porque o must a gente está colocando um i na verdade aqui precisa ser o should, que ele deveria, que é o or. Aí, pronto, deu certo.

**[09:34]** Se eu tenho um teste para exclusão dos relacionados Não tem o teste aqui para exclusão dos relacionados, mas também é baseado aqui no teste que a gente fica como dever de casa para vocês. Eu faço aqui o update do... Eu posso fazer tudo de uma vez só, né, mas é, porque aí eu tenho o update comum aqui para poder avaliar, e eu separei, poderia colocar no teste só também seria uma outra abordagem, mas na hora da exclusão aqui seria interessante fazer a verificação se o registro lá, ele foi atualizado com isDeleted igual a true, e se o deletedAt tem uma data.

**[10:30]** Seria apenas mais algo do que criar aqui o teste com tudo que a gente já viu aqui pelo curso afora. Então, agora para poder fechar essa parte, vamos fazer aqui então um npm run test. Na verdade eu tenho que até tomar cuidado aqui porque eu fiz a parte do core, fora o core não tem outras coisas, mas é para ele não rodar tudo. Vamos colocar aqui o source barra core. Deu falha em alguns testes, aí tem o lance aqui da...

**[11:23]** Eu acho que os testes que deram falha foram em relação àqueles métodos no repositório em memória. Está vendo? Not implemented. Vamos fazer esses ajustes na próxima aula Mas aqui a gente fechou Mas eu quero que esses testes estejam ok Pra poder subir esse código pra você Tudo atualizado Então vamos seguir a nossa saga É isso aí e até a próxima

---

← [Criando validação da exclusão e atualização em relacionados](../m08-genre/f345-m08-a09-criando-validacao-da-exclusao-e-atualizacao-em.md) · [Ajustes nos testes unitarios dos usecases de categoria](../m08-genre/f345-m08-a11-ajustes-nos-testes-unitarios-dos-usecases-de.md) →
