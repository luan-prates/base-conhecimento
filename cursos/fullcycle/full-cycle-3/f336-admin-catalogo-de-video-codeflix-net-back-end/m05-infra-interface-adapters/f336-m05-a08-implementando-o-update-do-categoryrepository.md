---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra - Interface Adapters"
aula: 8
titulo: "Implementando o Update do CategoryRepository"
duracao: "07:36"
status: transcrita
conteudo_id: 7842
video_id: "6079a3e8-49e9-4668-9f41-7e5c74619c14"
temas: []
---

# Implementando o Update do CategoryRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra - Interface Adapters](f336-m05-infra-interface-adapters.md)

← [Implementando o NotFound do Get do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a07-implementando-o-notfound-do-get-do.md) · [Adendo sobre o tracking do EF Core](../m05-infra-interface-adapters/f336-m05-a09-adendo-sobre-o-tracking-do-ef-core.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Bom, na última aula a gente fez o get, o not found ali do get, e agora a gente vai partir para o update. Ok? Vamos lá então para o nosso teste, primeiramente. Vamos vir aqui nesse carinha, que é o que a gente quer aqui. Na verdade, eu vou fazer um teste, vou só remover esse espaço aqui, vou deixar uma linha só, e eu vou pegar igual o get aqui, fazer um teste igual o get, porque ele já tem os asserts, que a gente vai precisar, ele já tem bastante coisinha que a gente vai precisar. Então aqui a gente vai para o update, eu vou testar o update, ok? Update também. Beleza, vamos utilizar o contexto, uma lista de categorias é legal, eu vou pegar uma só aqui. Vou adicionar ali no meio, e beleza, vou dar o nosso repository, o category repository aqui, ok?

**[00:48]** Criar ele com o contexto, vou dar um get, mas aí agora na verdade eu não vou dar um get mais, eu vou dar um update. E aí ao final eu vou buscar esse cara para ver se ele atualizou de fato. Aí eu vou até pegar um carinha que a gente fez aqui em cima, que a gente já fez, e eu vou buscar esse cara para ver se atualizou de fato, que foi lá no insert. Então eu vou fazer algo bem parecido. Só que aí a diferença é que... DB category, ok? Aqui DB category eu já tenho aqui em cima, mas o nosso update não precisa retornar nada. Await, aí aqui eu vou dar o update, e o update na verdade vai receber, primeiramente, uma categoria. Vamos colocar a própria example category aqui. Example category. Ok.

**[01:38]** E bom, do momento em que eu salvei a example category aqui na lista, o divide range e save change, após isso eu vou alterar a nossa example category, e vou dar um update, e vou ver se as alterações que eu fiz realmente estão no banco. Porque depois eu vou dar um get lá no banco e ver se estão as novas, enfim, os novos dados ali, que estão lá. Então eu vou acabar gerando uma nova categoria, uma nova... é uma categoria só para ter os outros dados, né? Vai ser... New category values. Vai ser o underline picture.get, example category também, para me trazer uma outra categoria.

**[02:24]** E o que eu vou fazer aqui vai ser, bom, já salvei, logo na sequência de salvar, eu vou vir na example category, vou dar um update nela, naquele match page, e aqui eu posso mudar o nome e a description dela. Então eu quero que o nome dela fique NewCategoryValues.name e NewCategoryValues.description. Ok, beleza. E aí eu vou dar um update lá no nosso exemplo category, no nosso repositório, e eu espero que o retorno depois, na hora que eu for dar um categoria, um find async, esse carinha aqui, ele seja um carinha que esteja atualizado, um carinha que esteja com os novos dados, porque eu dei o update, eu alterei esse cara, dei o update, então eu espero que ele traga os dados certinhos atualizados.

**[03:21]** E que o que não atualizou se mantenha não atualizado, porque é o que a gente quer também. Ok, então beleza, eu vim aqui, atualizei os meus dados da minha categoria, e depois dei um update aqui, e quero que ele continue, na verdade que ele salve com os dados alterados, e depois no assert esses dados sejam alterados. Beleza? Então é isso, vamos rodar aqui o teste para ver se realmente está rolando, na verdade ele vai dar um exception, de not implemented. Bom, beleza, ele fala aqui, not implemented exception, vamos lá então no nosso carinha, nosso categoria repositoria, agora a gente vai implementar o update, que é esse carinha aqui, nosso grande update, vamos voltar aqui, vai ficar aqui depois do get mesmo, para o nosso update, ok, o update recebe uma agregação e vai dar o exception, vamos tirar esse carinha daqui, e bom, o update a gente não precisa de muita coisa, vai ser o nosso categories.update mesmo, eu não tenho um update em async, então vai ser somente o update aqui direto, e eu passo o carinha que eu quero atualizar, e também o meu, na verdade eu não preciso né, do conciliation token, na verdade vai acabar que nesse caso o conciliation token não vai precisar ser usado,

**[05:02]** aqui apenas porque eu coloquei a assinatura desse método como sendo assíncrona, então vou acabar precisando retornar uma test, então eu coloco um test, e por que eu não deixo, ah, então vamos deixar esse método sem ser assíncrono, porque envolve a I.O., então muito provavelmente aqui é porque o Antiframework, o update dele não é assíncrono né, mas com certeza outros carinhas que a gente for utilizar, vai ser o update assíncrono, então é melhor deixar a assinatura assíncrona, mesmo que eu não precise, então eu dou um .fromResult aqui, .fromResult, e retorno esse cara, opa, aqui eu só preciso deixar aberto né, perfeito então, ele está reclamando aqui do update, category not output, return the value, ah claro né, eu preciso retornar esse cara, mas vamos só fazer isso aqui, beleza, então vamos rodar o teste agora para ver, bom, o que eu fiz né, categories, update, deu um update com carinha que a gente precisava dar update, ok, ah bom, só que aí também né, aqui após dar o update, eu preciso dar o SaveChanges, que vai ser o nosso context, direcontext, direcontext.SaveChanges, e por que a gente não tem o SaveChanges lá dentro do nosso update? Porque o SaveChanges a gente vai, a gente vai utilizar o Junction of Work, então a gente não pode comitar né, a gente vai comitar tudo de uma vez depois, ok, então beleza, vou dar um update aqui no SaveChanges, beleza, vou clicar no SaveChanges, e vamos ver se o nosso teste agora de fato vai passar?

**[06:46]** Beleza, passou, então, update aí também, está belezinha, também está rolando, fizemos aí o teste, o nosso update, fizemos a implementação, está bonitinho aqui passando, então é isso nessa aula, é isso aí que a gente precisava, vamos ver se esse carinha aqui a gente pode dar lá, é que ele vai ficar muito, muito comprido né, mas ficaria legal, três linhazinhas só, acho que isso está tranquilo né, está comprido, mas está tranquilo aqui, beleza, e bom, update feito também, beleza, bom, então na próxima aula a gente ataca o Deluxe, e acredito eu que a gente já, estamos chegando aí nos finalmentos dos nossos testes integrados referentes ao repositório, e aí a gente vai atacar os testes integrados lá nos use cases, beleza, e bom, espero que você tenha gostado, muito obrigado aí por estar comigo mais uma aula, e até a próxima, abração.

---

← [Implementando o NotFound do Get do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a07-implementando-o-notfound-do-get-do.md) · [Adendo sobre o tracking do EF Core](../m05-infra-interface-adapters/f336-m05-a09-adendo-sobre-o-tracking-do-ef-core.md) →
