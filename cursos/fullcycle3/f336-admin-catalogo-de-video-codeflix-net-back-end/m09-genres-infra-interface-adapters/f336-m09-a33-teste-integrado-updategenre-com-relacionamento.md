---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 33
titulo: "Teste integrado UpdateGenre com relacionamento"
duracao: "16:35"
status: transcrita
conteudo_id: 8604
video_id: "31740a52-f2d7-4ae0-a38e-7208c5be42a2"
temas: []
---

# Teste integrado UpdateGenre com relacionamento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado UpdateGenre](../m09-genres-infra-interface-adapters/f336-m09-a32-teste-integrado-updategenre.md) · [Teste integrado UpdateGenre gerar exception quando id de categoria inválido](../m09-genres-infra-interface-adapters/f336-m09-a34-teste-integrado-updategenre-gerar-exception.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula a gente vai dar prosseguimento ao nosso Update Genre, nosso Use Case. Ok? Na verdade, o teste do nosso Use Case, né? Então, aqui, desta vez, a gente vai testar o Update Genre com relacionamentos. Beleza? Vou pegar este carinha aqui, vou copiar. Vai ser praticamente igual aqui o que a gente já tem, porém a gente vai estender algumas coisinhas. With Categories Relations. Com relações de categorias, né? Categories Relations, né? Com relação de categorias. Bom, vamos lá. Categories Relations. Ok. Update Genre. With Categories Relations. Belezinha.

**[00:45]** E agora, então, a gente vai fazer aquele mesmo, a mesma coisa que a gente fez da outra vez. A gente vai criar aqui algumas categorias. Ok? Então, eu vou vir aqui, vou criar bastante categorias. Vamos lá. Vou... List. Vai ser o Domain Entity também. List Domain Entity. Ponto Category. Beleza. E aqui eu vou colocar Example Categories, que vai ser... A gente pega aqui a nossa Fixture. Fixture.getExampleCategoryList. Ok. Eu peguei bastante categorias aqui, né? Na verdade, eu vou gerar 10. E vou cadastrar essas 10, né? Eu vou aproveitar o meu Arrange aqui. Logo depois que eu adicionar o Example Genres, eu também vou dar uma Arrange aqui.

**[01:33]** ArrangeDBContext.addRangeAsync. E nossos Example Categories. Ok. Beleza, então. Certinho. Ah, legal aqui, né? Até agora que eu reparei que eu não coloquei aqui o nome dos nossos carinhas, né? Ele já tá pegando, tá inferindo certinho. Beleza. Então, agora, continuando aqui, a gente... Na verdade, o nome dos nossos carinhas que eu falo é, por exemplo, aqui, né? Eu não coloquei ponto Genres. Ok. Eu poderia também, mas aqui ele já infere, já cadastra certinho. Isso é bem legal. Perfeito, então. E aqui também eu colocaria, né?

**[02:19]** Cadastraria os relacionamentos. Mas, na verdade, eu vou deixar para cadastrar os relacionamentos somente do nosso Target Genre. Nosso Target Genre, a gente vai adicionar 5 dessas categorias aqui. A gente vai adicionar ele, ok? Então, vamos lá. Eu sei que tem 10, né? Então, eu vou colocar aqui o nosso Example Categories. Example Categories. Bom, eu vou pegar aqui, então, 5 itens, né? Eu vou dar um Get Range. Get Range do 0 até o 5. Ah, na verdade, eu vou colocar aqui Var. Ah, na verdade, não Var, né? List. Vou criar uma segunda lista de categorias. Então, vai ser Domain Entity.Category.

**[03:05]** Category. E aqui vai ser... Na verdade, eu vou mudar esse exemplo aqui também, porque eu acabei colocando minúsculo, né? Aqui, Category. Beleza. Aqui também, Category. Ok. Esse carinha aqui, eu vou colocar ele como Related Categories. Ok. Vai ser o Exemplo Categories. Range de 0 até o 5. Belezinha. Então, para cada Related Category, eu vou adicionar esses carinhas do meu gênero aqui. For Each, né? Vou dar um For Each nesse cara. For Each. Beleza. Então, vou ter Categories. E vou adicionar o nosso gênero, né? Cadê o nosso gênero?

**[03:50]** Exemplo Gênero aqui. Target, na verdade, né? Target Gênero. Vou vir aqui. Target Gênero. Add Category. Ok. Na verdade, eu posso até fazer isso aqui, né? Eu acho que ele já vai ser espertinho. É. Na verdade, não vai não. Category. Ah, é verdade. Porque, na verdade, ele vai receber o ID, né? Category.id. Beleza. Então, ok. Eu adicionei o nosso Category, né? Na verdade, perdão. Nosso Target Gênero, né? Todos os carinhas. Mas só para ilustrativo, né? Porque o que vai fazer ele adicionar, de fato, é a hora que eu salvar os relacionamentos. Então, eu vou criar aqui uma nova lista. List. Genres.

**[04:37]** Categories. Acho que é isso mesmo, né? Isso. Lá no módulo. Que eu vou chamar de Relations. Relations. Vai ser igual a... A gente pega aqui o nosso... Vou pegar o nosso Gênero mesmo, né? Target Gênero. Categories. Select. Opa. Select. Deixa eu puxar o link aqui. Beleza. E para cada id de categoria. Category.id que vier. Eu vou criar um novo. Genres. Categories. Nesse Genres. Categories. Primeiro, eu vou passar o id da categoria. Que é o que veio. Opa. Category.id. E, em segundo momento aqui, eu vou passar o Gênero, né? Que é o meu Target Gênero.

**[05:22]** TargetGênero.id. Beleza. Então, eu vou só fazer isso aqui. Eu vou quebrar aqui. Belezinha. TargetGênero.id. Isso. Beleza. Ah, é. Na verdade, eu vou dar um toList nesse cara. ToList. Belezinha. Ok, então. Aqui eu já tenho os Relations, né? Então, eu também vou adicionar esse cara aqui. Relations. Opa. Relations. Ok. Adicionei esses carinhas. Beleza. Vou... O XDBContext. Belezinha. Coloquei o meu Degenerate Input, né? E vim aqui e dei o Handle dele, né?

**[06:09]** E aí, na hora que eu der esse Handle, eu quero alterar os relacionamentos também, né? Porque até aqui, ele esclavou, né? E eu já tinha certos relacionamentos. Eu tinha do 0 até o 5, né? Então, ok. Porém, o meu Input, ele não tem nenhum relacionamento. Ele tem... Na verdade, ele não passou nada, né? Então... É, outra coisa também que tem que verificar, né? Se eu não passar nada, ele não pode alterar os relacionamentos atuais, né? Mas se eu passar uma lista vazia, eu quero que ele rank os relacionamentos atuais. E a gente já faz alguns testes referentes a isso também. Mas, por enquanto, aqui eu vou querer alterar esses relacionamentos, né? Aqui eu já tinha um relacionamento para essa galera, né? Do 0 até o 5. E eu fiz aqui. Então, na hora que eu der o Update, eu quero que ele mude esse relacionamento para um...

**[06:59]** Vou criar aqui um New Related, né? New Related Categories. E eu quero que ele mude esse relacionamento para dar 5 até a 8. Ok? E esse dar 5 até a 8... É o que eu vou passar aqui no meu Use Case. No Input, na verdade, né? Porque aqui é o Category Ids. Então, o Category Ids é uma lista de bids, né? Vou trazer esse cara, né? New Related Categories. Dar um Select nele. Select. Nesse Select aqui, eu tenho um Relation, né? Relation. E eu vou pegar o quê? Eu vou... Só confirmar se esse cara é um Relation. Na verdade, não. São categorias, né? Então, são categorias. Category.

**[07:45]** Onde eu vou pegar o Id dele? Category.Id. Ok. Então, vou dar um Choose List aqui, né? Choose List. Belezinha. Então, eu vou pegar aqui uma lista dos Ids novos, né? New Related Categories. E executar ele. Aí, ao final aqui, eu preciso verificar, né? Que o meu Output trouxe certinho. Então, eu vou fazer aqui. Output. Category. Category, né? Ponto. Choose. Account. Tem que ter a contagem igual ao meu novo, né? New Related. New Related Categories. A contagem tem que bater com esse cara. Com a contagem desse cara. Account. Beleza. E também, né?

**[08:30]** Passar categoria a categoria pra ver se tá batendo. Então, eu vou fazer a mesma coisa. Output. Categories, né? O Categories aqui agora, ele é um... Ele é um... Aquele modelo. Tem Id. E, além do Id, ele tem também o Name. Então, eu vou fazer aquela transformação somente pra Id. Select, né? E aí, eu vou dar um Relation. Relation. Relation.id. Na verdade, Related Category. Related Category. Que seria o mais... O mais legal aqui. Eu dou um ponto to List, então, pra transformar esse cara numa lista. Beleza. E aqui, eu vou colocar esse carinha. Como um List, né? Um Guide.

**[09:15]** Um List de Guide. Que vai ser o... Related Categories Ids. Na verdade, Categories Ids from Output. From Output. Que vai ser igual ao nosso cara. Vai ser igual ao... O cara que a gente fez aqui na frente, né? Output, Categories, Select. To List. Beleza, então. Posso fazer isso aqui, só pra ficar mais fácil pra gente ler. E aí, eu posso fazer aquele Equivalent, né? Porque... Então, eu venho aqui. Related Ids from Output. Should be Equivalent.

**[10:04]** Be Equivalent to. E aqui, na verdade, eu também vou precisar, né? Do... Dos novos Ids. Porque ali eu tenho as categorias, né? Então, eu vou criar aqui. Related Category Ids Expected. Expected. Que vai ser igual ao nosso New Related Categories. New Related Categories. Vou dar um Select aqui também. Select. Esse cara vai trazer Categories. Categories. E aí, eu pego Category Id. Category.Id. Ok. Opa. Vou dar um To List também.

**[10:49]** .ToList. Opa. E essa daqui são o que eu espero, né? Que venha, né? Então, Expected está ok. E aqui, Should be Equivalent to Related Categories Ids Expected. Quero que ele seja equivalente, né? O que eu espero que está lá no meu... Na verdade, eu poderia até... Eu não precisava disso aqui, não. Porque era o Input que eu passei. Então, aqui eu posso passar os do Input mesmo. Eu espero que seja igual ao do Input. Então, vem aqui. Input.Categories. Categories Ids. Então, aqui pronto. Já está aqui os meus Ids que eu espero, né? Então, belezinha. Esse carinha aqui eu espero que seja assim. Que o Count dele bata, né? Cadê o Count? Que o Count bata. E depois, né? Que o nosso Related Categories...

**[11:34]** Os Ids que vieram do Output também batam com o que eu passei no Input. Ok? E aqui vai ser a mesma coisa. O que veio do Banco de Dados, né? O GenreFromDb. Na verdade, a gente vai bater no Banco de Dados de novo para trazer o relacionamento. Então, eu vou fazer aqui o nosso GenresCategories. Na verdade, vai ser uma lista. List GenresCategories, né? Que vai ser a RelationsFromDb. RelationsFromDb. Que vai ser igual ao nosso Banco de Dados. O nosso AssertDbContext. E aqui eu posso pegar os nossos GenresCategories. Aqui eu dou um As No Tracking. As No Tracking.

**[12:22]** Ok. Vamos fazer um Antiframework. Bom, após dar o As No Tracking, eu vou dar um Where. Where. Aonde o nosso... Vou colocar o Relation. Relation. Aonde o Relation GenreId. Opa! Relation. GenreId. Bata com o meu Target, né? Eu posso até usar o Input aí. Input.id. Beleza. Aonde bata com esse cara? Eu dou um ToList. ToList. Opa! ToListAsync. Beleza. ToListAsync. Aqui eu dou um Await. Await. E acho que é isso, né?

**[13:09]** Só quebrar esse cara. Beleza. Eu peguei o dbContext. Peguei o GenreCategories. Peguei todos que o GenreId é igual ao InputId. O InputId é o Input aqui, né? Que tem o Id do Genre. Beleza. Então eu já tenho esse RelationsFromDB. Esse cara vai fazer o relacionamento, né? Eu poderia já, então, transformar isso em um Grid, né? Pensando bem agora. Que eu vou fazer o B-Equivalent. Então aqui eu dou o Where. Logo na sequência eu dou um Select. Select. Nesse Select eu vou pegar Relation.CategoryId. Então ok. Então aqui eu vou retornar somente a lista do CategoryId, né?

**[13:54]** RelatedCategoryIdsFromDatabase. E aqui eu ponho RelatedCategoryIdsFromDatabase. Should B-Equivalent. B-Equivalent to. E aqui novamente eu posso dar o Input. Input.CategoryId. Ok. Tem que ser equivalente ao que veio do nosso Input, né? Então beleza. Estou testando o Output. Estou verificando os relacionamentos que veio do Output. Estou testando direto no banco. Estou verificando os relacionamentos que veio direto do banco. Beleza. Bom. Acredito que isso aqui já vai ser o suficiente. Vamos lá. Vamos rodar essa carinha. Vamos ver. Vou rodar esses dois, né? Já vou rodar os dois ali para ver se está tudo certo.

**[14:42]** Vamos lá. Ok. Um passou. Um quebrou, né? Ok. Vamos ver o que eu fiz aqui de besteira. Esse cara aqui eu pus do 5 ao 8. E em tese, né? Eu girei 10 aqui. Mas vamos ver se eu estou usando ele certinho. ExemploCategory. Fixed. We got ExemploCategory. List. 10. É para ele ter 10 itens, né? ExemploCategory. Fixed. We got ExemploCategory. List. 10. ExemploCategory. Fixed. We got ExemploCategory. List. 10. ExemploCategory. Fixed. We got ExemploCategory. List. 10. ExemploCategory. Fixed. We got ExemploCategory. List.

**[15:27]** 10. ExemploCategory. Fixed. We got ExemploCategory. List. 10. ExemploCategory. Fixed. We got ExemploCategory. List. 10. ExemploCategory. Fixed. We got ExemploCategory. List. 10. ExemploCategory. Fixed. We got ExemploCategory. List. 10. ExemploCategory. Fixed. We got ExemploCategory. List. 10. ExemploCategory. Fixed. We got ExemploCategory. List. 10. ExemploCategory. Fixed. We got ExemploCategory. List. 11. ExemploCategory. Fixed. We got ExemploCategory. List. 12. ExemploCategory. Fixed. We got ExemploCategory. List.

**[16:12]** 13. ExemploCategory. Fixed. We got ExemploCategory. List. 14. ExemploCategory. Fixed. We got ExemploCategory. List. Se eu passar novos relacionamentos, é para manter o que estava. Se eu passar um list vazio, é para zerar tudo. Então, talvez a gente faça esse teste também. Beleza? Então, bom, valeu. Muito obrigado por estar comigo mais uma aula e até a próxima, hein? Valeu. Abração.

---

← [Teste integrado UpdateGenre](../m09-genres-infra-interface-adapters/f336-m09-a32-teste-integrado-updategenre.md) · [Teste integrado UpdateGenre gerar exception quando id de categoria inválido](../m09-genres-infra-interface-adapters/f336-m09-a34-teste-integrado-updategenre-gerar-exception.md) →
