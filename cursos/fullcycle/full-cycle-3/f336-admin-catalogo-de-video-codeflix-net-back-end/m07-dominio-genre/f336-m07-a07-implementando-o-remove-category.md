---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Genre"
aula: 7
titulo: "Implementando o remove category"
duracao: "07:33"
status: transcrita
conteudo_id: 8287
video_id: "349be94a-236d-4a94-836f-1e9422046f3a"
temas: []
---

# Implementando o remove category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Genre](f336-m07-dominio-genre.md)

← [Relacionamento com categorias AddCategory](../m07-dominio-genre/f336-m07-a06-relacionamento-com-categorias-addcategory.md) · [Implementando o RemoveAllCategories](../m07-dominio-genre/f336-m07-a08-implementando-o-removeallcategories.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Na última aula, a gente iniciou ali a parte de relacionamento, a gente criou o nosso... A gente fez ali o nosso Add Category, para adicionar uma categoria relacionada a esse gênero. A gente vai fazer agora o Remove Category, para remover uma categoria relacionada com esse gênero. Beleza? Então, vamos lá. Bom, um negócio legal da gente fazer é, aqui na nossa fixture, onde eu pego uma de exemplo, eu poderia criar aqui, já talvez, já criar uma com alguns Gids aí de... de categorias relacionadas, né? Porque aí fica até mais fácil. Então, eu vou fazer o quê? Eu vou passar aqui um carinha novo, que vai ser uma lista, né?

**[00:46]** Uma list de Gids. Gids. Então... Category. Categories. Ids. Gids, né? Só importar esses carinhas aqui. Ok. Using hierarchy. Using system. Esse cara aqui, ele pode ser nu, né? Ele pode ser nu. E, por default, inclusive, ele vai ser nu. Ok. Aqui eu vou só passar, então, esse carinha, pra gente colocar um corpo nessa função, né? Pra ficar mais fácil. Aqui ele não vai retornar direto ainda. Var. Category. Var. Category.

**[01:32]** Category. Opa, não vai reduzir a gêmera. Var gêmera igual a nu, né? Domain gêmera, aí gerou. E aqui eu vou fazer ali no nosso category. Category Gids, né? Ponto. Ah, na verdade, if, eu vou verificar se esse carinha não for nu. If is not nu. Se não for nu, o que eu farei aqui vai ser Categories Gids. Ponto. Na verdade, for each aqui. For each. Pra cada categoria, né? Cada... Category Id. Pra cada Id de categoria que estiver no nosso category Category Id Gids, eu vou adicionar.

**[02:23]** Um var aqui. Só esqueci de pôr esse var. E pra cada, né? Na verdade, se não for nulo, se não veio nulo, pra cada categoria Id, eu vou passar aqui e vou fazer o gêmero. Gêmero. Category. E aí vai adicionar pra cada um. Beleza. Feito isso aqui, vamos voltar lá no nosso gêmero teste aqui então. Vou criar um carinha novo, né? Agora a gente vai testar o remove. Eu vou usar esse cara aqui mesmo. Add to Category. Na verdade vai ser Remove Category. Ok. Remove Category e o nome do teste também.

**[03:11]** Vou pegar um de exemplo, porém agora eu consigo colocar o nosso Category List aqui. Eu vou fazer, esse carinha que eu fiz embaixo, eu vou fazer aqui, né? Em formato, vou jogar direto aqui. New, List, né? Com Gids. Opa, o que está acontecendo aqui? List de Gids. Vamos só importar esses caras. Generic. Aqui também, ok. E aqui dentro eu vou passar alguns Gids, né? Vai ser esse aqui, um exemplo. Esse aqui. Outro. E ok, até aqui. Três aqui já está bom.

**[03:57]** E aí eu vou pegar um deles. Mais um aqui. Na verdade eu nem vou pegar um deles, né? Vou pegar um antes desses. O nosso exemplo Gid. Gid. Meu Gid. Beleza. E eu vou passar o exemplo Gid aqui no meio dessa galera. Vai sair aqui bem no meio mesmo. Só para não ficar nenhum primeiro e nenhum último, né? Ok. Então aqui eu tenho o exemplo Gid, que ele está no meio de vários outros Gids aqui. A gente tem quatro, né? No total. E... E aqui no nosso GenerateCategory na verdade a gente vai ter um RemoveCategory agora. RemoveCategory. Esse RemoveCategory eu vou remover esse exemplo Gid aqui.

**[04:45]** Exemplo Gid. Então eu preciso que as categorias, né, devem ser do tamanho que eu coloquei cinco e diminuiu um, são quatro. Eu preciso que ele tenha, na verdade eu nem preciso que ele tenha os demais, porque a gente já testou o que ele tem aqui no anterior, né? Então a gente já sabe que se ele andeu Red que ele vai ter. Né? E aqui por dentro a gente está dando Red. Então na verdade eu preciso verificar somente que ele não tenha, né? Should ponto not should not contain esse carinha. Exemplo Gid. Ok. Exemplo Gid. Exemplo Gid. Bom, perfeito, então. Preciso que ele tenha quatro, né?

**[05:31]** Ou seja, já removeu um, eu já verifico. E removeu certinho esse cara, né? Que não tenha mais. Beleza, então aqui a gente nem precisa rodar, porque a gente sabe que vai dar erro. Esse cara aqui é o RemoveCategory. Mas vamos lá, né? Só para a gente ver dentro dele. Ok? Nem builda, né? Porque não tem ainda o RemoveCategory. Vou até dar um control cenário aqui. Vamos no nosso gênero e vamos implementar esse carinha. Então, ok. AddCategory. Agora eu vou ter o RemoveCategory. public void remove category ok E aqui eu reservo um Gid também. Gid, né? E categoryId. Opa! CategoryId. E aqui eu faço o seguinte, né?

**[06:17]** Minhas categories. Remove. E passo o nosso Gid e depois dou um validate novamente, né? Hoje esse validate ele não tem uma relação com esse cara, mas talvez no futuro a gente precisa validar o número de categorias, alguma coisa. Então, sempre já chamo o validate já pra garantir ali a integridade interna, as invariantes, as restrições e tudo o que pode dar problema. Ok? Então, ok. O remove agora tá aí, tá funcionando. Vamos ver se tá bonitão aqui também. Vamos rodar esse cara. Opa! Tivemos um erro. Vamos ver o que foi esse erro. NotAllCodpadReturns. Vamos ver. Ah, tá. Nossa! Me lasquei muito aqui, né?

**[07:03]** Não coloquei o retorno do gênero. Perfeito. Agora vai. Vamos lá. Ok. Nosso RemoveCategory funcionando. Beleza? Então, bom. Fechou. Acho que é isso. Essa aula vai ser o remove. Na próxima aula a gente parte pra o clean, que vai zerar todas. Mas é isso. Espero que você tenha gostado e até a próxima aula. Abração. Valeu!

---

← [Relacionamento com categorias AddCategory](../m07-dominio-genre/f336-m07-a06-relacionamento-com-categorias-addcategory.md) · [Implementando o RemoveAllCategories](../m07-dominio-genre/f336-m07-a08-implementando-o-removeallcategories.md) →
