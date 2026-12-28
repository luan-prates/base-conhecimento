---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 70
titulo: "Implementar retorno do nome dos gêneros no ListVideos"
duracao: "09:41"
status: transcrita
conteudo_id: 10127
video_id: "6f852f77-cb03-477e-8569-33b4947b61a6"
temas: []
---

# Implementar retorno do nome dos gêneros no ListVideos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Test do retorno do nome dos gêneros no ListVideos](../m16-videos-use-cases/f336-m16-a69-test-do-retorno-do-nome-dos-generos-no-listvideos.md) · [Teste do ListVideos sem relacionamentos](../m16-videos-use-cases/f336-m16-a71-teste-do-listvideos-sem-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Bom, na última aula a gente fez ali o nosso teste, trazendo também o nosso Gênero Repository, né? E agora, opa, na verdade, deixa eu só aproveitar e colocar aqui já o Object, né? E agora nessa aula a gente vai partir então para fazer de fato, né, o nosso Use Case do ListVideos trazer também os nomes dos gêneros, beleza? Primeiro vamos só corrigir o teste, né? Corrigir, na verdade, fazer ele passar, parar de quebrar o build. Se a gente vier aqui no nosso VideoListVideos e pegar o ListVideos.listRelation e tentar rodar, ele não vai rodar, né? Ele vai acabar, vai dar erro de build porque tem alguns caras aí que a gente nem tem ainda. Então, beleza. O primeiro erro aqui foi esse GetListById aqui, né?

**[00:46]** Se eu vier aqui no Repository, esse cara, ele tem essa interface, categoria Repository e não tem, né, tem um Get, na verdade, é o de baixo aqui, né? Esse cara aqui, que ele tem o GetIdsListByIds, mas não tem o GetListByIds, né? Ele tem o GetIdsListByIds. Então, a gente vai fazer igual a gente fez aqui na categoria. Vou pegar esse cara, GetListByIds, voltar aqui e vou colocar um cara igual aqui. Então, agora a gente vai ter também, né, o nosso GetListByIds que vai receber aqui, na verdade, uma lista de gênero. Na verdade, ele vai retornar uma lista de gênero e vai receber uma lista de ids. Exatamente isso. Porém, a gente já sabe que ele vai dar problema lá na nossa implementação, né?

**[01:35]** Então, só pra gente não ter problemas e continuar tudo passando, vou dar um build aqui só pra ver onde ele vai quebrar e a gente vai lá e corrige. Porque o cara que implementa não tem esse método, né? Então, a gente vai lá e coloca só um throw mesmo, gênero repositor das notas de implemento, beleza. A gente vem aqui, faz ele implementar então agora, implement interface, e vai ter adicionado lá embaixo, eu acho, esse log aqui, né? Um notas de implementado, beleza. Por enquanto, tá tranquilo, é isso mesmo que a gente precisa. Deixa eu quebrar aqui pra ficar mais na vertical aqui, mais fácil da gente ver. E aqui também, beleza. Na verdade, ele gerou os dois, né? Ah, é, o getBit a gente ainda não implementou. E o getIds, bicho vai, é de verdade, ele gerou esse outro aqui.

**[02:24]** Mas ambos a gente ainda não implementou, mas essa aqui é a parte de infra que a gente vai implementar no futuro. Belezinha, vamos rodar de novo aqui pra ver qual que é o outro problema. Acho que é só a questão agora do construtor, do useCase, recebendo um parâmetro a mais. Vamos lá, e um falhou, vamos ver o que que falhou. Deixar só os erros aqui, bicho, vejo dois notas que eu não tenho. Ok, então vamos criar esse cara. Colocar o nosso novo repository aqui. Category a gente já tem, agora vai ser também o nosso genre. GenreRepository, vem aqui, também genre. GenreRepository, beleza. E aqui a gente recebe um cara novo, vai ser o genreRepository. Isso.

**[03:10]** E aqui também, olha que legal, ele já colocou. Ele tá falando que não tá usando esse cara, mas ele tá ali, usando sim. Beleza, então, já trouxe pra cá o genreRepository aqui. E aí, aqui a gente vai fazer a mesma coisa que a gente fez pra categoria, mas agora com o genre. Aqui. E vamos lá. Vai ser também na criação aqui, que a gente vai passar. Então a gente vai precisar colocar aqui um carinha novo. Vamos primeiro lá no fromView. É, na verdade vamos fazer primeiro, vamos pegar aqui primeiro. Vamos fazer de frente. Então, eu vou dar um pick, readOnly. E readOnly, bicho, né, como de genres. Genre, beleza. E aqui, a gente vai então. Vai ser também no label.

**[03:57]** Que vai ser o genres. E vai ser igual a mim. E vai ser igual a nu. E aí o genre, ele tá reclamando aqui, porque eu preciso colocar o domainEntities. DomainEntities. Aí, pronto, né, genres, beleza. Igual a nu. Que ele tá reclamando aqui, provavelmente que não tá sendo usado. E o genre, ele diz, é, não usado. Beleza. E eu vou pegar os ids dos gêneros, né. VarRelatedGeneralsIds. Que vai ser igual o meu result, itens. Itens. Ponto. Aí a gente pega ali os gêneros. Na verdade, a gente vai ter que fazer um selectMany, né. SelectMany. E aí aqui, a gente pega o item.

**[04:43]** Item. Gêneros. E aí eu pego todos os ids. Dou um distinct ali, só pra ele não ter repetido. E após o distinct, um toList. Opa, toList. ToList. Belezinha, então. A gente diz aqui, o result, itens, selectMany. Pegamos aí todos os ids. Fechou? E na sequência, a gente vai, então, né. Já que a gente tá com os ids, a gente vai verificar. Se, vai ser a mesma coisa que a gente fez ali em cima. Se os ids, eles... RelatedGeneralsIds, né. Não forem nu. E RelatedGeneralsIds. Ponto. Count. Formato zero, porque tem itens aqui. Então, se tem, eu venho aqui.

**[05:30]** O meu gêneros vai ser igual. Dou um await. O meu, underline. GêneroRepositor. GetListByIds. GetListByIds, beleza. E aí eu passo os ids dos itens relacionados. Que é o Related. RelatedGeneralsIds. E o CancellationToken. CancellationToken. Belezinha, passei esses dois. Ok, agora eu já tenho os gêneros e vou mandar os gêneros aqui também. Gêneros. Ok. Agora o Chrome está reclamando, porque realmente não tem gêneros. A gente vai vir aqui e vai receber também os gêneros. Na verdade, isso de baixo. E ReadOnly. Opa. ReadOnlyCollection. Ok.

**[06:17]** DomainEntity.gênero. Gênero. Ok. Beleza. E aí aqui no gênero a gente vai fazer a mesma coisa. Eu vou manter. ViewSelect. Na hora que eu vou dar o new aqui. Eu vou. NewViewModel. Vai ter aqui o id. E além do id. Eu vou colocar o name. Então eu vou deixar o id aqui. E além do id eu vou ter o name. E o name eu vou pegar no meu gênero. Gêneros. FursureDefault. E aqui a gente lembra que pode ser nu. Então se for nu deixa nu.

**[07:03]** FursureDefault. E aí eu vou em gênero. Onde o gênero que eu estou procurando. Tiver o id. Por exatamente igual. O meu id que eu recebi aqui. E bom. Achando ele. Eu vou dar um .names. Ele também pode ser nu. E boa. É isso que eu precisava. Então ele vai trazer os nomes aqui também. Belezinha. Bom, em tese. Se tudo der certo aqui. Agora a gente vem aqui e ele vai dar certo. Vamos ver. Opa. Algum errinho. Vamos ver o que foi. O setup.returnsAsync.

**[07:51]** Aqui exemplo de gêneros. Vamos só ver. Ah tá. ReturnsAsync. Um pouco vazio. Mas foi agora. ReturnsAsync. E belezinha. Passou esse carinha. Tranquilo. Trouxe os nomes igual a gente queria mesmo. Agora está tudo certinho.

**[08:37]** Tudo passando também. Então fechou. Tudo passando. Na próxima aula a gente parte para fazer o mesmo. Só que com... Na verdade não. A gente fez com categorias. E com gêneros. Os cache members não precisam. A gente está fazendo isso na tela de listagem. Pensando na UX, que vai ser a tela de listagem. Que o pessoal vai utilizar. Conversando com o front. O front de case é a listagem. E essa listagem precisa trazer a categoria e o gênero. Mas não precisa trazer os cache members. Então os cache members a gente não precisa colocar o name. A gente pode deixar nu por enquanto. Igual realmente está. A gente só precisa preencher os names. Das categorias e dos gêneros. Por enquanto. Belezinha.

**[09:23]** Na próxima aula a gente só vai fazer um teste inverso. Que é. Se eu não tiver nenhum relacionamento. Eu quero que ele não chame nenhuma vez nenhum dos dois repositórios. Nem o repositório do gênero. Nem o repositório da categoria. Esse é um teste que a gente precisa fazer na próxima aula. Beleza. Abração e até a próxima aula. Valeu.

---

← [Test do retorno do nome dos gêneros no ListVideos](../m16-videos-use-cases/f336-m16-a69-test-do-retorno-do-nome-dos-generos-no-listvideos.md) · [Teste do ListVideos sem relacionamentos](../m16-videos-use-cases/f336-m16-a71-teste-do-listvideos-sem-relacionamentos.md) →
