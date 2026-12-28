---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 15
titulo: "Teste endpoint delete category"
duracao: "09:36"
status: transcrita
conteudo_id: 8079
video_id: "4316df91-71f8-4960-8498-50affaa960b1"
temas: []
---

# Teste endpoint delete category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Erro ao não encontrar categoria](../m06-api-interface-adapters/f336-m06-a14-erro-ao-nao-encontrar-categoria.md) · [Implementando endpoint delete de categoria](../m06-api-interface-adapters/f336-m06-a16-implementando-endpoint-delete-de-categoria.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Bom, na última aula a gente fechou ali o GetCategory, o endpoint de buscar a categoria. A gente fez a busca quando dá certo, fez também o teste para o cenário de erro, o NotFound, quando não encontra. Configurou ali para trazer certinho as informações do problema de não encontrar ali no nosso endpoint. E agora a gente vai partir para o nosso próximo endpoint aí. A gente vai partir para o Delete, deletar a categoria. Aí vai ser legal a gente fazer agora. Ok? Então, vamos lá. A gente segue aqui no nosso teste, seguindo o TDD, então vamos fazer o teste primeiro. Vou criar aqui uma caixinha que vai ser a nossa DeleteCategory. Vai ser o endpoint de deletação da categoria. DeleteCategory está aí, está belezinha. Bom, então eu preciso de dois carinhas, conforme a gente já sabe. Nosso DeleteCategoryAPITest, o nosso teste primeiro. E a gente vai fazer também o nosso DeleteCategoryAPITestFixer. Vamos lá.

**[01:06]** DeleteCategoryAPITestFixer. Beleza? Esse carinha aqui vai ser public. Isso aqui a gente não precisa, belezinha. Bom, o nosso DeleteCategoryTestFixer, a gente vai herdar o nosso CategoryFixerBase. Na verdade, CategoryBaseFixer. CategoryBaseFixer, que está aqui no column. Ok, eu ainda não pensei bem se ele vai precisar de mais alguma coisa, mas eu acredito que tudo que está aqui no BaseFixer já atende as nossas necessidades. Beleza? Então, vamos aqui para o nosso teste. Ah, perdão, tem que criar aqui também a Collection e tudo mais. Então, vamos lá. O próprio Copilot aqui está tentando já dar umas sugestões aqui. Estou brincando um pouco com ele aí.

**[02:03]** Está bem legal. Public class. DeleteCategoryAPITestFixerCollection. Esse carinha aqui, eu vou trazer o E-CollectionFixer, vou herdar dele, passando o nosso DeleteCategoryAPITestFixer mesmo. E aqui, eu vou passar o CollectionDefinition, NameOf, e aí eu pego esse cara aqui. Vai ser o nosso nome da Collection. Beleza, até aqui. Então, declarei aqui a coleção, declarei a fixer, bonitinho. E vamos lá para o nosso teste. Esse carinha aqui vai ser public. Public. Esses carinhas aqui todos vão embora.

**[02:50]** E bom, aqui vamos só avisar a qualquer Collection, que vai ser a NameOf, e o nome da nossa fixer. Ok. E aqui, a gente já sabe que a gente vai trazer aqui. Ah, o Copilot até acertou agora. Vamos lá. Aqui, a gente vai pegar um Private, Redong, DeleteCategoryAPITestFixer. Beleza, esse é o fixer que a gente precisa mesmo, fixer. Aí, o Copilot também já pensou aqui para a gente, já fez aqui para a gente a injeção da dependência, vem aqui para o fixer, belezinha até aqui. E criou um DeleteCategory aqui muito diferentinho, que não é assim que a gente vai querer não. Mas até aqui ele acertou, então está valendo, está bem legal.

**[03:36]** Aqui no Fetch, a gente já manda o DisplayName, que vai ser NameOf DeleteCategory. Ok. Aqui também, a gente manda o Trait. E eu vou pegar, na verdade, duas coisas. A gente vai precisar preencher aqui o corpo desse método aqui, vai ser bem parecido com o Get. A gente preenche ali umas categorias de exemplo e a gente dá Delete em uma e vê se ela de fato saiu do banco. O Get, o que a gente fez? No Get, a gente preencheu algumas categorias, pegou um monte de exemplo, deu um Get nela, viu se ela estava lá e deu tudo certo. Então, a gente vai fazer um processo meio parecido, só que em vez de só pegar, a gente vai deletar. Então, eu acho que dá para a gente pegar a boa base aqui do que a gente fez no nosso Get. Inclusive, a gente vai pegar o Trait aqui para pegar o padrão certinho.

**[04:23]** Aqui no GetTest, vamos copiar esse carinha aqui. A gente copia e vamos também copiar esse Trait aqui, que vai ser legal para a gente colocar lá. Belezinha, deixa eu botar o Trait aqui para seguir o padrão. Endpoint API, Category, agora a gente está no Delete, Category Delete, Endpoints. Perfeito. Delete Category, ok. Aqui eu vou mandar o nosso carinha que a gente copiou. Vai ser exemplo Category, que gera uma lista de categorias. Aí eu dou um Persistence Insert, insiro toda essa lista na nossa persistência. Na sequência, eu pego uma categoria de exemplo ali no meio, que está na posição 10, e aí eu mando um Delete nela.

**[05:08]** E aí, mandando um Delete nela, a gente faz as outras ordenações. Aqui eu vou mandar um Delete, então. Como o Delete não precisa retornar nada, não precisa retornar um objeto, o Delete só vai deletar. Aqui eu vou para o Object, porque vai ter algum Delete que a gente precise retornar um objeto, alguma coisa assim, mas logo aqui, depois desse Object já vai ser nu. Pelo menos nesse momento desse Delete aqui vai ser nu, porque a gente não precisa retornar nada. Mas a gente não tem esse Delete ainda, então vamos lá criar ele, o nosso API Client. E aqui a gente tem um Get, o Delete aqui vai ser bem parecido com o Get. Então aqui eu coloco o Delete. Aqui, em vez de GetAsync, vai ser DeleteAsync.

**[05:58]** E o restante aqui pode seguir, se vier um payload de resposta, ele vai serializar para o objeto e tudo belezinha. Agora a gente tem um Delete aqui. Aqui eu pus Object, porque nesse caso eu não espero nenhuma resposta. Ok, aí eu vou mandar o Delete lá na categoria Tal. E aí eu espero, deixa eu trazer aqui o nosso Client Assertions. Ok. Eu espero que a resposta não seja nu, perfeito. Eu espero que o status code desse cara seja um status code de 200 e 4, no content. Porque eu não preciso retornar nada, eu só preciso, na faixa 200, para falar que está ok, Deletei e 204.

**[06:48]** Se por acaso fosse para uma fibra e depois fosse ser deletado e tal, faria sentido eu mandar o Accepted, 202. Aceitei aqui, vou processar. Aí tem alguns carinhas aí, para a gente ver. Mas bom, se eu mandar para uma fila, eu não posso ainda falar que, poxa, Deletei. Então o 202 meio que Aceite, é tipo Aceitei, vou processar. Então ele ainda não está fake de fato. E aí o NoContent, quando é NoContent, ele fala, ó, deu certo, mas eu não tenho nada para retornar. Até porque eu acabei de deletar o cara, então esse aqui já indica que foi sucesso. Ok. O Output, a gente falou que ele vai ser nu, então ele não vai ser nu, a gente espera que ele seja de fato nulo. E é isso. É isso aqui que a gente precisa, pelo menos do objeto que sai desse Output.

**[07:37]** Mas, aí tem um outro carinha que a gente precisa fazer também, que vai ser aqui o var, categoria de DB, que é a categoria da persistência. Ah, vou colocar aqui, persistência categória. Tem que ser o nosso, ó, o Copilot já acertou de novo. Só para a gente buscar pelo ID, utilizar a nossa fixture persistence aí, que ela vai lá na persistência, e tentar buscar o ID dessa categoria que a gente deletou. Em tese, né, e é o esperado aí, é que esse carinha não exista mais. Então, esse carinha tem que ser nulo. Logo aqui embaixo, eu já vou falar que esse cara should be nulo. Esse cara tem que ser nulo. Então, perfeito. A gente fez as duas partes, né, o que veio do payload a gente já checa, e a gente também mandou aqui, né, persistência categória, né, e tem que ser nulo.

**[08:27]** Esperamos que esse cara seja nulo. Vamos ver aí se está rodando, se está bonitinho. É esse cara aqui. Vamos mandar rodar. Bom, a gente não criou delete nenhum, não vai deletar nada, né, não vai nem funcionar. Mas vamos rodar para ver se está rodando, se está dando problema. E aí, de erro, ele vai me retornar o 404, né, not found, de não encontrou nenhum endpoint, ou também o 405, né, método not allowed. Eu não lembro se eu achei qualquer retorno nesse caso. Esperava que viesse um 204, e o que veio foi 405, né, método not allowed. Realmente, porque, na verdade, o endpoint existe, né, existe sim, que a gente criou no get, é o mesmo endpoint do get, porém, esse método não existe nesse endpoint. Beleza? Então, bom, é isso aí que a gente vai estar criando, né, a implementação, mas acredito eu, né, que dá para a gente criar na próxima aula aí.

**[09:16]** Então, nessa aula a gente fez aí apenas o teste, e na próxima aula a gente parte para a implementação, de fato, desse carinha aí, que é o nosso delete, né, para ele, de fato, deletar, e a gente assegurar que está deletando aqui, verificando no banco, verificando o output. Beleza? E, bom, muito obrigado por estar comigo aí nessa aula, espero que você tenha gostado e até a próxima aula, hein. Abração.

---

← [Erro ao não encontrar categoria](../m06-api-interface-adapters/f336-m06-a14-erro-ao-nao-encontrar-categoria.md) · [Implementando endpoint delete de categoria](../m06-api-interface-adapters/f336-m06-a16-implementando-endpoint-delete-de-categoria.md) →
