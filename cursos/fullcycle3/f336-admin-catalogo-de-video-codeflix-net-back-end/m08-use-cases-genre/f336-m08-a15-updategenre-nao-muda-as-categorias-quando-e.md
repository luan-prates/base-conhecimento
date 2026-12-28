---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 15
titulo: "UpdateGenre não muda as categorias quando é passado null"
duracao: "08:58"
status: transcrita
conteudo_id: 8304
video_id: "1f1f6b44-fae8-4f6e-b262-cb46a68fe818"
temas: []
---

# UpdateGenre não muda as categorias quando é passado null

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Fix dos testes com categories IDs](../m08-use-cases-genre/f336-m08-a14-fix-dos-testes-com-categories-ids.md) · [Primeiro teste do use case GetCategory](../m08-use-cases-genre/f336-m08-a16-primeiro-teste-do-use-case-getcategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula aqui, a gente vai dar para o segmento, o nosso Update Genre, aí, nossos use cases e a atualização do gênero. E algo aí que a gente precisa fazer, vamos lá nos nossos testes do Update Genre, né? Esse aqui. A gente já fez os testes aí, bastantes testes. A gente testou quando ele não encontra, tem que dar exception, ou ele tem que atualizar, dando replace nas categorias, né? Também atualizar adicionando categorias. Porém, um cara legal aí da gente testar, que a gente não testou ainda, é que, digamos que esse segundo caso aqui, né? Eu já tenho um gênero com algumas categorias relacionadas.

**[00:47]** E eu chamo Update, mas eu passo categoria como Null. Quando eu passo categoria como Null no Update, o que eu estou dizendo é que eu não quero atualizar nenhuma categoria. Então, o que eu espero é que continue tendo as mesmas categorias que tinha no começo, ok? Que não atualize, não tire, nem coloque nenhuma categoria. Somente mantenha o que já estava antes. Vamos fazer esse teste para ver se esse comportamento já está ocorrendo? Então, isso aqui é exatamente o que eu preciso, né? Update gênero without categories IDs. Atualizar o gênero sem IDs de categorias. Porém, aqui eu já tenho exemplo categoria IDs list, né?

**[01:34]** Eu já tenho aqui algumas IDs de categorias, né? Eu só vejo se o meu exemplo gênero está com esses caras. Não, na verdade, o meu exemplo gênero pegou um randômico aqui. Mas, na verdade, eu não quero um randômico, não. Eu quero que ele use esse cara aqui, né? Esse exemplo aqui. Então, eu vou fazer isso. Passar esse carinha para cima. Colocar esse exemplo aqui no categoria IDs. Que é essa listagem que eu quero que ele tenha desde o começo, ok? Esse carinha aqui eu já não preciso mocar, porque em tese eu vou passar Null e ele não vai entrar, né? Então, aqui no example list, em vez de exemplo list, eu vou passar Null. Ou melhor, nem vou passar, porque o default é Null e a gente já terá que fazer isso também, ok?

**[02:23]** E, ao final, quando ele me retornar, eu quero realmente que o output categories bata com o example categories list count e que cada um tenha... Que eu faça um for each e ele tenha todos os IDs aqui. E esse example categories IDs list, na verdade, ele foi o que eu criei aqui, né? Eu getExampleGenera passando já o meu exemplo aqui. Ou seja, o update não é para alterar nada nele. Vamos ver se isso aqui vai dar certo. Vamos vir aqui. Teste. Vamos testar todos agora também, né? Só para a gente garantir. Mas o nosso cara é esse daqui. Update Genera without categories IDs. Vamos ver.

**[03:11]** E beleza, passou. É um comportamento que já acontece. Se eu não passar, se eu passar Null, ele não muda nada do que já tem no nosso Genera. Perfeito. Outro ponto aí que é legal de a gente verificar é... E se eu passar uma lista vazia, qual que é o comportamento dele? Porque uma coisa é eu não passar, né? Que é eu passar Null. Agora, se eu passar uma lista vazia, significa que eu, de fato, estou querendo atualizar para uma lista vazia, né? Eu estou, de fato, querendo dar um update gerando todos os relacionamentos com categorias que eu tenho. Então, é isso que a gente vai fazer aqui. Update with categories IDs list.

**[03:58]** Na verdade, update Genera with empty categories IDs list. Com a lista vazia de IDs de categorias. Então, ok. Até aqui, tudo certinho. Ele gerou com o exemplo categorias. E belezinha. E aqui no update, que eu não passei, mas o que eu vou passar vai ser um new list e uma lista vazia. Só isso. Vai ficar vazio mesmo e vai vazio. E vamos ver. E ao final aqui, o que eu espero? Eu espero que o count seja zero. Que ele não tenha atualizado. Na verdade, que ele tenha atualizado e zerado, né? É isso que eu espero que aconteça. Se eu passo uma lista vazia, é para ele entender que eu estou querendo atualizar para uma lista vazia.

**[04:45]** Diferente do Null. Se eu passo Null, eu não quero atualizar. Ok? Vamos ver se esse é um comportamento que já está sendo contemplado pelo nosso processo. Vamos ver. E, bom, não foi, né? Aqui, o que ele falou? Bom, ele esperava que não tivesse item nenhum, porém, foram encontrados três. E esses três são, na verdade, os três que já tinha, né? Ou seja, a lista zerada, a lista sem item, ela não está nem entrando, né? Bom, dito isso, né? Já temos aí o nosso teste não passando.

**[05:32]** Vamos lá implementar esse cara. Application, User Case, Genre, Update Genre, Update Genre. Beleza. Bom, vamos vir aqui. E por que isso, né? Porque a gente fez isso aqui. Ou seja, tanto se é Null, quanto se tiver zero, ele nem entra nesse cara. E aí, o que ele pode fazer, então? Primeiro momento, para ele entrar nesse cara, eu vou verificar somente a questão do Null. Então, vamos aqui, vou copiar esse carinha aqui também, deixa eu ver aqui. Opa, na verdade, Ctrl-X, né? E, em primeiro momento, ifRequest, categoria Ids, isNotNull, é para entrar aqui.

**[06:21]** Se não for Null, entra, já vai entrar. Então, se não for Null, ele já pode remover todos, né? Se não for Null, é porque eu passei alguns aí que eu quero cadastrar ou, pelo menos, eu quero zerar, né? Então, vamos passar esse cara. E aí, para eu executar esses próximos passos, que é validar e também verificar aqui os Ids de categorias, na verdade, verificar não, né? Adicionar os Ids de categorias, esses, sim, eu verifico se tem quantidade, né? Quantidade, né? Então, request.categoriasIds, maior do que zero. Se for, aí eu valido e adiciono cada item do meu gênero também. Vamos ver aqui, ele vai informar de categoriasIds, isNotNull here.

**[07:10]** Ok, isNotNull here. Operator cannot be applied to a parameter type list with... Ah, é verdade, né? Nossa. Viajei aqui agora nesse... Ok. Então, ok, isso com o marco zero, né? Ou seja, se tem alguma coisa, valida esses caras e depois faz um forIt adicionando no gênero. Isso aqui, né? Então, se não for Null, ele já entra aqui, já zera ali as minhas instalações e agora, em tese, é pra todo mundo passar. Vamos ver. Belezinha. Aparentemente, todos passaram aqui agora, né?

**[07:56]** Vou até rolar todos os testes unitários, só pra garantir que tá tudo passando. De maneira geral, né? Pensando aqui no caso de uso de atualização de categoria e pensando nas variações aí do processo, nas variações de input. Acredito eu que chegamos aí no ponto onde a gente testou todos, né? Todos os corner cases, todos os cenários. Então, tá bem legal, a gente tá validando quando passa id, quando passa id vazio. Quando a gente já tem uma categoria que tem itens e a gente passa id vazio zerando. Quando a gente tem uma categoria... categoria, né? Tem um gênero que não tem id de categorias relacionadas e a gente passa o update com id de categorias ele cria. Enfim, a gente já tá passando por todos os corner cases, por todos os caminhos principais, caminhos de exception.

**[08:47]** Então, tá tudo certo, beleza? E na próxima aula a gente parte para o próximo use case, beleza? E, bom, muito obrigado por estar comigo em mais uma aula e abração, hein? Até a próxima aula. Valeu!

---

← [Fix dos testes com categories IDs](../m08-use-cases-genre/f336-m08-a14-fix-dos-testes-com-categories-ids.md) · [Primeiro teste do use case GetCategory](../m08-use-cases-genre/f336-m08-a16-primeiro-teste-do-use-case-getcategory.md) →
