---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 4
titulo: "Criando caso de uso de inserção de genre"
duracao: "07:39"
status: transcrita
conteudo_id: 11897
video_id: "39d5fcb3-afdd-4dc7-94b7-2c72388f59c8"
temas: []
---

# Criando caso de uso de inserção de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Sobre os inputs dos casos de uso de gênero](../m17-genre-casos-de-uso/f344-m17-a03-sobre-os-inputs-dos-casos-de-uso-de-genero.md) · [Criando validação da existência de categoria no banco de dados](../m17-genre-casos-de-uso/f344-m17-a05-criando-validacao-da-existencia-de-categoria-no.md) →

## Transcrição

**[00:00]** Continuando a nossa saga aqui no nosso CodeFlix, nosso admin do catálogo, vamos para o primeiro caso de uso de gênero, que é a criação de gênero. Então, nós vamos receber ali os dados, o name, o executive e a coleção de IDs de categoria ID, e nós devemos criar esse gênero, mas o detalhe, nesse caso de uso, é justamente a validação, e isso aqui vai acabar tirando a dúvida de muita gente. Eu recebo muitas dúvidas sobre isso. Eu recebo muitas dúvidas nesse sentido. Então, vamos lá. Eu já tenho aqui o caso de uso com a sua estrutura pronta. Então, ele vai implementar da interface. Tem o input e o output. O input nós já vimos. Ele vai ter ali o name, o categoria ID e o executive.

**[00:49]** E a gente já tem aqui a validação. O executive é opcional, mas o default dele é true. Então, aqui nós estamos já recebendo o construtor, que vai ter o unit of work. Aqui nós colocamos não o SQLite. A gente trabalha sempre com a interface. O caso de uso não está interessado para ele, tanto faz qual é o unit of work, desde que seja esse unit of work aqui e o repositório de gênero. Beleza. Então, eu recebo o input. Aí nós pegamos aqui os dois campos. O categories ID a gente não definiu ainda. E aí vem aquela parte lá da validação. Se tiver alguma coisa errada aqui no notification, estoura o anti-validation error.

**[01:36]** E está aqui o nosso unit of work agindo. Então, aquele do é muito bom, porque a gente só passa aqui o repositório. Então, não muda muito o formato de trabalhar, mas eu poderia colocar aqui também se eu quisesse. Um await diz... o all start. Mas aí teria que colocar o try catch, colocar o commit, o rollback. Então, isso aqui melhora muito a legibilidade do nosso código. E aqui no final, o retorno, que vai ser a própria entidade que foi gerada e as categorias associadas. A gente tem que retornar ali.

**[02:24]** Vamos concentrar aqui nesse retorno das categorias. É aqui que eu preciso declarar que eu vou ter que receber aqui um category repo, que é do tipo iCategoryRepository. Então, aqui nós vamos fazer um category repo findByIDs. Porque nós não temos os IDs aqui de cima. Então, eu já tenho essa implementação aqui. Eu vou jogar ela para o repositório de categoria, porque o de gênero já tem o findByIDs. Então, eu não sei, pelo que eu vi ali no autocomplete, se ele não está implementado aqui.

**[03:13]** Porque agora a nossa interface do iRepository, ela exige que tenha, ou pelo menos deveria exigir também, isso é outra coisa que eu tenho que corrigir aqui. Eu tenho que fazer... Deixa eu pegar esses métodos que eu tenho aqui. Então, eu vou ter esses dois finds, eu vou colocá-los aqui. Na verdade, não são dois finds. Aqui vai ser o categoryId, id, id, id, e aqui a gente devolve o e. Então, o findByIDs passa uma coleção de IDs, ele me devolve uma coleção de entidades. E o existsByID, a gente sabe ali numa leva de IDs quais existem e quais não existem.

**[04:04]** Então, o repositório de gênero não pode ter quebrado. Então, não tem nenhum erro. E nós vamos ter que implementar. Eu estou aproveitando a aula aqui já para poder fazer as correções. Então, aqui... Inclusive, nesse depois eu posso separar. Eu fiz junto aqui num lugar só do SQLite, porque também não era muito grande. Esse aqui eu já fiz também. Só a interface que não tinha mudado. Então, vem o categorySQLite.

**[04:52]** Sim, esse aqui eu não fiz. Eu tenho ele aqui também. Vamos capturá-lo aqui. Então, eu tenho os dois métodos. Aqui eu achei. Aí nós já temos isso implementado, né? Vamos colocar aqui... Estou colocando ele antes do update. Então, eu coloco ele junto com os finds aqui. Pronto. Aí aqui o invalidArgumentError tem que importar. Aí aqui o findByID. Aí aqui o categoryMode, tudo bonitinho. Então, não temos mais nenhum erro, né? Depois também tem que rodar o tsc lá para ver se as mudanças acabam gerando...

**[05:44]** questões ali de tipo. Então, aqui nós vamos fazer um find... findByIDs, que eu vou passar a minha leva de IDs. Mas eu não tenho essa leva de IDs ainda. Mas a gente vai ter no final das contas... Ou melhor, já tem aqui, né? Porque a gente vai ter passado para cá. Então, eu vou fazer aqui... um Entity. CategoryIDs, que é... que acaba sendo o Map. Se eu pegar o Values...

**[06:34]** do Values aqui, a gente tem um Iterator. Eu quero converter para Array aqui. O nosso método aqui recebe um Array aqui. Então, posso fazer um ArrayFrom. E do ArrayFrom, eu pego essas categorias. Então, eu estou pegando as categorias associadas com... o gênero. E passamos ali para o Output. Pronto. Então, dependente de o que a gente fizer aqui em cima, o Entity está criado ali. Então, lembrando que o Output recebe os dois parâmetros. Então, eu vou fazer um Output. Lembrando que o Output recebe os dois parâmetros. Beleza. Então, isso aqui não é difícil de entender.

**[07:20]** Agora, o que resta aqui para a gente poder fazer... é em relação a como que a gente vai fazer a transformação, como que vai ser feita essa validação. Então, na próxima aula, a gente vai se concentrar nessa validação para poder fechar aqui o nosso caso de uso, pessoal. Então, vamos continuar essa saga. É isso aí. E até a próxima.

---

← [Sobre os inputs dos casos de uso de gênero](../m17-genre-casos-de-uso/f344-m17-a03-sobre-os-inputs-dos-casos-de-uso-de-genero.md) · [Criando validação da existência de categoria no banco de dados](../m17-genre-casos-de-uso/f344-m17-a05-criando-validacao-da-existencia-de-categoria-no.md) →
