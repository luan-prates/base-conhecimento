---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Genre"
aula: 9
titulo: "Criando validação da exclusão e atualização em relacionados"
duracao: "05:22"
status: transcrita
conteudo_id: 14923
video_id: "d379f454-d5c4-42c5-b05b-15fc9d0100ba"
temas: []
---

# Criando validação da exclusão e atualização em relacionados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Genre](f345-m08-genre.md)

← [Implementando métodos para consultar se relacionado so tem um ativo ou excluido](../m08-genre/f345-m08-a08-implementando-metodos-para-consultar-se.md) · [Fazendo atualização de uma so vez nos registros relacionados](../m08-genre/f345-m08-a10-fazendo-atualizacao-de-uma-so-vez-nos-registros.md) →

## Transcrição

**[00:00]** Bom, beleza? Continua a nossa saga aqui na nossa API do catálogo. Agora vamos usar os dois métodos que nós fizemos ali na aula passada nas operações de negócio que nós temos que fazer ali para sincronizar as categorias, né? Porque eles vão, nesse caso ali, eles vão incidir somente nos casos de uso de categoria. Antes disso, eu só queria ressaltar, inclusive eu deixei isso como anotação no vídeo passado, nós temos que fazer duas correções no category Elasticsearch, porque na hora que eu estou analisando se ele tem apenas um ativo, eu estou analisando vários documentos relacionados, então esse count aqui, vamos supor que ele vai conseguir pegar ali três gêneros que estão relacionados com essa categoria então esse count aqui ele pode ser muito maior que um, então eu posso deixar igual a um, que eu já vou ver que tem alguém que só tem um ativo ou um excluído, mas eu posso colocar ele maior que 1.

**[01:09]** Isso aqui já denota que eu sei que tem maior que 1, então já informa um pensamento diferente. E lembrar que aqui eu estou vendo, no caso da exclusão, se o item não está excluído igual a falso. Mas vamos fazer aqui a implementação no saveCategory, no caso só no update, antes de fazer as mudanças aqui, inclusive eu posso passar essa partezinha aqui para cima. Se eu ver que eu estou tentando passar um isActive igual a false, então eu chamo o método e se for true, ou seja, encontrei em alguém que tem apenas uma categoria ativa lá que não está excluída, pronto, então é erro.

**[01:58]** Então, apenas uma, pelo menos uma categoria precisa estar ativa no relacionado. E no caso da exclusão, nós vamos fazer a chamada com outro método. Se eu tenho apenas uma categoria ali que está ativa, e aquela que eu estou excluindo vai acabar fazendo a exclusão no relacionado, então também eu denoto aqui um erro que está acontecendo, né? Lancei um erro ali, poderia até... a gente tem... o Entity Validation Error. Na verdade aqui seria até um erro mais específico, seria até bom, vou colocar um comentário aqui, eu não vou me concentrar nessa parte, mas criar um erro personalizado.

**[02:57]** Vou criar um erro personalizado que pode ser tratado ali nas camadas superiores do nest. E aí eu criei aqui um método para poder analisar essa questão da exclusão. Então eu gero aqui uma categoria com o meu repositório e depois gero um documento que vai ter ali um sub-documento com a categoria. Ele não está excluído. Na hora que eu for excluir, ele vai ter que lançar esse erro em específico. Pronto. E para o caso do save, a mesma coisa. É o caso ali de avaliar se só tem uma categoria relacionada em algum sub-documento, que o isActive está igual a true, então vou ficar sem nada ali.

**[03:51]** Então eu marco aqui um sub-documento que só tem ali uma categoria que ela está ativa, então ele vai acabar validando também, né, a gente tá olhando aqui pro anti-validation error, que é o caso do isActive aqui, é um campo exatamente que eu passei de forma incorreta então nós fizemos aqui a primeira parte, né, da nossa regra de negócio porque, deixa eu até tirar esses errinhos que estavam ali de comentário porque eu estou fazendo essa verificação, é uma validação pra poder evitar que eu tenha dados inconsistentes mas e agora que eu tenho os subdocumentos, né?

**[04:47]** Por exemplo, na hora de fazer o update. A gente não fez aqui a atualização dos subdocumentos, e também na hora de fazer a exclusão eu não fiz. E é agora que a gente vai terminar essa parte. Pra gente ter feito aqui o painless, já vai... Claro que o que vai acontecer aqui. Mas a gente vai terminar isso na próxima aula. E aí já fica pronto e isso aí já vai servir pros outros também. Vai ser a mesma coisa. Show de bola, pessoal? Então, vamos continuar nossa saga. É isso aí. E até a próxima.

---

← [Implementando métodos para consultar se relacionado so tem um ativo ou excluido](../m08-genre/f345-m08-a08-implementando-metodos-para-consultar-se.md) · [Fazendo atualização de uma so vez nos registros relacionados](../m08-genre/f345-m08-a10-fazendo-atualizacao-de-uma-so-vez-nos-registros.md) →
