---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 22
titulo: "Refactoring do ListGenres para melhor legibilidade"
duracao: "06:14"
status: transcrita
conteudo_id: 8381
video_id: "8a14cbe1-d82b-45be-8ada-41df16096219"
temas: []
---

# Refactoring do ListGenres para melhor legibilidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Implementação da listagem básica do ListGenre](../m08-use-cases-genre/f336-m08-a21-implementacao-da-listagem-basica-do-listgenre.md) · [ListGenre deve retornar uma lista vazia quando o repositório retorna vazio](../m08-use-cases-genre/f336-m08-a23-listgenre-deve-retornar-uma-lista-vazia-quando-o.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E nessa aula aqui a gente vai dar para o segmento, né? Na verdade, nessa aula a gente vai fazer um refactoring rápido. A gente fez aqui o ListGenus, tá passando, bonitão. A gente implementou ele aqui, ListGenus. Mas se a gente for ver, né? Esse método aqui ficou um pouquinho grande, né? Muita atribuição de valores aqui. A gente poderia simplificar até para ficar mais legível, mais fácil, né? Ficar perdido aqui o search, o resto é atribuição de valor que a gente... Talvez não precisaria estar assim, né? Beleza, eu poderia até diminuir aqui por uma linha só, mas aí talvez ficasse muito grande. Enfim, para simplificar um pouco, vamos fazer um pequeno refactoring aí, né? Aqui no Search Input, a gente vai transformar o nosso ListGeneralInput em um Search Input. Porém, a gente não precisa, de fato, fazer aqui, né?

**[00:45]** Isso é algo que a gente vai fazer bastante em todos os nossos use cases de listagem. Então, o que eu posso fazer é pegar esse cara aqui... E trazer ele para o nosso common aqui, o PaginatedListInput, na verdade. Eu vou criar aqui um cara, um public, que vai retornar um Search Input. Search Input. E vai ser o TrueSearchInput. Bom, aqui ele está dando erro, né? Porque eu não criei, na verdade, eu nem preciso do corpo. Eu posso fazer assim. Esse cara vai ser um novo. E eu não preciso disso aqui, né? Vai ser dele próprio. Então, não preciso de...

**[01:31]** Receber nada. E sendo assim, até ficou menor aqui, dá até para eu simplificar um pouco. Opa. Isso. Então, beleza. Dá para eu gerar aqui direto. Então, eu não preciso mais daquele carinha grande aqui, né? Eu posso fazer... E sendo assim, eu também não preciso nem disso. Eu posso fazer direto aqui, então. Nosso Input. Input, né? .TrueSearchInput. E ele já vai trazer um Search Input para a gente. Ok. Então, beleza.

**[02:17]** Aqui já ficou um pouco mais legal, né? Um pouco menor aí. Dá para a gente ficar bem mais fácil de ver o fluxo, né? E também o nosso return aqui, né? A mesma coisa. A gente faz aqui toda uma... Assignment aí de valores, né? Acertando os valores aqui. Quando a gente podia fazer esse cara direto no nosso ListOutput. Esse cara é um cara que não vai caber aqui no ListOutput. Porque esse cara, ele usa muitos generics. E vai acabar ficando um cara um pouco difícil da gente... Fazer ele, né? Abstrair em um lugar único aqui. E pode ter um mapeamento diferente para cada entidade. Então, alguma coisa assim. Então, a gente vai fazer ele direto no nosso ListOutput. Ok? E o que eu farei? Eu vou pegar aqui o nosso cara. Esse cara aqui. Vou voltar aqui no nosso... Nosso carinha aqui.

**[03:02]** Vou fazer mais um dos estáticos. Vai ser public. Static. Vai retornar ele próprio. Sim, né? Um tipo dele próprio. E aí vai ser o nosso from... Pode ser fromGeneral. Na verdade, fromSearchOutput. Vai fazer mais sentido. FromSearchOutput. E esse cara vai receber um SearchOutput de Gêneros, né? Então, eu vou colocar aqui. Que esse cara vai receber. Vai ser um SearchOutput de Gêneros. De Gênero. Ok. Aqui de Gênero também. Na verdade, eu vou precisar importar o Domain aqui. Porque é uma namespace. Então, eu vou ter que fazer aquele...

**[03:50]** Aquele trabalho aqui de importar ele. Catalogue.Domain.Entity. Ok. E aqui a gente põe DomainEntity. DomainEntity. Igual. Beleza. DomainEntity. E a gente bota aqui. DomainEntity.General. E aqui a gente chama esse cara de Search... Opa! SearchOutput. Ok. E aqui então eu vou trazer aquele carinha que a gente tem. Esse cara aqui. Que vai retornar um SearchOutput. Ok. Até aqui tudo certo. Deixa eu ver se ele já consegue... Vou usar o modelo de expressão.

**[04:35]** Só ver onde ele está fechando. Meio estranho aquele fechar tão longe. Ok. Na verdade, eu vou acabar dando mais um FAB aqui. Só para dar para ver o que é o retorno dele. E aqui também eu nem preciso desse cara. Eu posso já mandar um new direto. E ok. Então ele vai mapear certinho. E é isso que a gente precisa fazer então. Aqui no meu ListGerm. Esse cara, ao invés de fazer tudo isso aqui. Eu vou fazer isso aqui apenas. Ponto. From SearchOutput. E aqui eu passo o nosso SearchOutput. Ok. E ele retorna esse cara. Então ficou bem menor.

**[05:20]** Bem mais fácil de eu entender. Eu estou no repositório. Eu estou dando um Search. Então eu pego o Input. Transformo ele em um SearchInput. E depois o retorno que veio do SearchOutput. Cria um ListGerm as Outputs. Pegando do nosso SearchOutput. Ok. Então ficou bem menor. Ficou bem mais fácil. Vamos só confirmar se continua aqui passando. Belezinha. E fica bem mais legível. Então é legal fazer Refactorings assim. Para dar uma melhorada na legibilidade. Também na manutenção. Vai ficar um pouco mais fácil. Fechou. Está passando aqui. Belezinha. Então é isso. Essa aula aqui era para fazer apenas esse Refactoring. Apenas ajeitar um pouco. Deixar um pouco mais legível. Ficou bem legal. E na próxima aula a gente volta a fazer os nossos testes e implementações.

**[06:07]** A fim de fechar o nosso ListGerm. Beleza. Muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Implementação da listagem básica do ListGenre](../m08-use-cases-genre/f336-m08-a21-implementacao-da-listagem-basica-do-listgenre.md) · [ListGenre deve retornar uma lista vazia quando o repositório retorna vazio](../m08-use-cases-genre/f336-m08-a23-listgenre-deve-retornar-uma-lista-vazia-quando-o.md) →
