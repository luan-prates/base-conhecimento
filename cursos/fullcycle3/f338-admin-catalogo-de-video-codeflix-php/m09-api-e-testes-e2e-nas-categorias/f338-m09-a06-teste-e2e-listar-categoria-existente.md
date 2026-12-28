---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API e testes e2e nas categorias"
aula: 6
titulo: "Teste e2e listar categoria existente"
duracao: "05:41"
status: transcrita
conteudo_id: 7858
video_id: "192f6f03-7b1f-4aca-a45f-bb887ed43a90"
temas: []
---

# Teste e2e listar categoria existente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API e testes e2e nas categorias](f338-m09-api-e-testes-e2e-nas-categorias.md)

← [Teste e2e listar categoria e interceptar exceptions do domínio](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a05-teste-e2e-listar-categoria-e-interceptar.md) · [Teste e2e validações de cadastro de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a07-teste-e2e-validacoes-de-cadastro-de-categoria.md) →

## Transcrição

**[00:00]** Agora a gente fez o teste da listagem real de uma categoria, agora vamos passar o ID de uma categoria que realmente existe e ele vai retornar essa categoria com todos os dados dela, com ID, nome, description, executive, credit, e tudo o que ele precisar. Então vou duplicar este método aqui, chamo ele de teste listCategor, porém agora vou botar uma categoria, onde eu vou realmente persistir no banco, vamos persistir uma categoria aqui, categoria Factor, perfeito, agora eu tenho uma categoria. Aqui eu vou passar o ID dessa categoria, então percebam que eu estou passando um ID válido, e o statusCode agora tem que ser um HTTP OK, mas eu também posso olhar a estrutura, só vamos ver o statusCode aqui, só para a gente ver que realmente está retornando, ctrl alt r, beleza, passou certinho, não encontrou jota, deixa eu ver porque não deu dump, está retornando vazio, o statusCode foi ok, mas faltou alguma coisa lá no nosso controller, deixa eu ver, vamos ver o nosso metashow, aqui eu estou dando um return, ok, já sei, aqui quando a gente converte os dados para colete, você pode usar um BD aqui para ver o que é isto aqui, mas é importante para você saber se realmente está vindo aqui dentro, deixa eu fazer o BD, assim fica mais fácil de explicar, não encontrou C,

**[01:45]** o nosso categoria aqui por si só é um DTO, então ele é um objeto, então se eu pego a categoria ID, categoria Name, eu tenho todos os dados da categoria que está persistindo o banco que eu acabei de reperar, beleza, mas quando eu faço um colete, veja o que acontece, deixa eu botar aqui o nosso teste, ctrl alt r, ele converte-se para rei, então logo o nosso, se eu olhar aqui o nosso resource, ele lida com estes dados como se eles fossem um objeto, e de fato tem que ser, então eu estou pegando um objeto, convertendo ele para o tipo a rei, e isto está quebrando o nosso rei, nem sei porque deu um erro quinhentos ali, não deveria ter dado, porque eu estou utilizando no caso uma instância, mas se eu estivesse fazendo diferente, aí daria erro, para funcionar o que eu precisaria fazer?

**[02:42]** Isto, não faz sentido, ele deve ter um tipo para a listagem, outro tipo para a listagem single, então não faz sentido, o que a gente pode fazer? Simples resolver isto, vem aqui no meu controller, e faço o colete, simples assim, faço assim, boto aqui, ctrl alt r, e voilá, está aqui, exatamente como eu quero, e aqui a gente pode testar a estrutura, vamos fazer aquele acerto de estrutura, para ver se retorna um id, o name, a description, o executive, etc, então vamos, inclusive, como a gente está recuperando esta categoria com id aqui, você pode verificar, se a categoria que eu estou recuperando bate com a categoria que retornou, é um teste interessante também, vamos continuar aqui, então o que a gente pode testar?

**[03:32]** Isto, onde isto pega o nosso response, boto certo, Jason e estrutura, cadê a estrutura? E aí a gente vai passar a estrutura, então vamos ter aqui, em beira, tentando resolver, então vou tornar os dados dentro do beira, e dentro do beira, a gente precisa ter um id, name, description, próximo, executive, create, at, e isso. Temos outro também, que é o acerto de executive estrutura, onde a gente pode verificar valor por valor, para verificar se bate com isto aqui, vamos fazer este teste aqui primeiro, ctrl alt r, continua passando da mesma forma, e agora vamos fazer um acerto de Jason, o exacto não vai dar certo, porque eu teria que converter também a data que está persistindo no banco, para o mesmo padrão do nosso presente, então daria muito trabalho, vou validar que o presente retornou a categoria com o id certo, e obviamente comparar um por um aqui, vamos comparar com o id, aqui eu faço um long dis, acerto equals, e o que é esperado? O esperado é, vou comparar o id, vou fazer agora id, e verifico se o nosso response, dentro de beira, dentro de beira, temos o id, e o id está batendo,

**[05:18]** ctrl alt r, está passando da mesma forma, então veja que aqui, passou o 71, 8 acertos, maravilha, posso remover o nosso plant, e o nosso teste da listagem única categoria, também está ok, então se eu passar uma categoria que não existe, a gente está retornando com o status code correto, e se eu passar uma categoria que não existe, está retornando com a estrutura que eu espero, e os valores estão corretos. Fechou.

---

← [Teste e2e listar categoria e interceptar exceptions do domínio](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a05-teste-e2e-listar-categoria-e-interceptar.md) · [Teste e2e validações de cadastro de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a07-teste-e2e-validacoes-de-cadastro-de-categoria.md) →
