---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 19
titulo: "Teste da busca textual no search do genreRepository"
duracao: "07:06"
status: transcrita
conteudo_id: 8488
video_id: "3a38cbec-1f10-4250-8de2-9e1746088248"
temas: []
---

# Teste da busca textual no search do genreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando a paginação no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a18-implementando-a-paginacao-no-search-do.md) · [Implementando a busca textual do search no GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a20-implementando-a-busca-textual-do-search-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui a gente vai dar prosseguimento aí aos nossos testes de implementações de search, né? A gente vai entrar aí no search textual, na música textual, ok? Então, bora lá! Eu vou criar aqui um novo teste. Aqui eu criei vários... deixa eu só tirar aqui alguns desses espaços. Ok. Vai ser um theory também, mas vai ser um pouco diferente desse aqui, mas vamos aproveitar esse aqui. Ok, então. Bom, esse aqui vai ser search by text. Search by text. Ok, search by text também. Esse carinha aqui a gente vai copiar, bem parecido com o que a gente fez ali também no nosso category repositório, ok?

**[00:48]** Porque a gente precisa de nomes, com as paginações, então ali a gente já tem bastante coisinha legal. Vai ser o último teste também, né? Inclusive esse aqui. Search by text, né? Ok, vou pegar esses carinhas aqui e vou pegar também esses carinhas aqui. Beleza. Vamos ver aqui. Então, a gente primeiro vai colocar os parâmetros que eu vou receber. E aqui eu coloco os parâmetros de entrada, né? E a gente vai colocar nomes iguais até. Ah, na verdade eu vou pegar os nomes lá também, né? Se a gente pegar os nomes iguais, eu vou fazer algo bem parecido com o que a gente fez aqui. Lembra que a gente fez uma fixture que recebia os nomes. Cadê? Aqui. Uma fixture que recebe os nomes para gerar a nossa listagem de gêneros de exemplo com esses nomes específicos.

**[01:39]** Então, a gente vai fazer algo bem parecido aqui. Deixa eu pegar esses carinhas. Beleza. Vamos lá então aqui no nosso gênero repositório test fixture. Perdão, aqui é o teste, né? Eu vou só fazer a mesma coisa que a gente fez lá. Fixture getExampleListGênerosByNames E aqui eu passo os nomes que eu quero gerar. Ok. Esses aqui são os nomes. Então vamos lá. Só quebrar aqui pra ficar mais vertical. Esse carinha. E ok. Então eu preciso criar um getExampleListGênerosByNames que vai receber uma rede de nomes e vai gerar a listagem com esses nomes que a gente precisa.

**[02:27]** Perfeito. Vou pegar aqui esse carinha. Deixa eu copiar esse nome. Eu vou lá na nossa fixture novamente. Solution. Vem aqui. Nossa fixture tá aqui. Pegar ela. Ok. Cadê o meu getExampleListGênerosByNames? getExampleListGênerosByNames Ok. Esse aqui é o gerar a listagem, né? O meu getExampleGênerosByNames, eu recebo aqui um boleão de série extrativo. Os IDs das categorias. E eu posso também aqui receber um name, né? Vou fazer assim. E também uma StringName. Por depois vai ser NULL. Ok. Essa String aqui é nullable. Ok. StringName, por depois vai ser NULL.

**[03:12]** E aqui eu verifico, né? Name ou um Gênero é NameValid. Ok. Perfeito, então. Vou criar aqui o meu próximo carinha, que vai ser o public ListDomainEntityGênero. DomainEntity.Gênero, né? Vai gerar uma lista de gêneros. Vou colocar aqui o nosso carinha. GetExampleListGênerosByNames. Ok. Esse carinha aqui, ele vai receber o nosso Array, né? Aqui, na verdade. List. Pode ser um... é, existe mesmo um List. Uma lista de String.

**[03:57]** Esse é o Names. Names. Ok. Até aqui, então. Esse Names, ele vai... vamos lá. Names.Select. E pra cada Name, eu vou fazer um GetExampleGênero. GetExampleGênero, passando aqui o Name. Name. Aqui um ToList. Ok. Em tese, então, pra cada Nome, eu vou gerar um gênero de exemplo com aquele Nome.

**[04:45]** É, é isso mesmo, então. Vou fazer assim pra ficar mais... mais legal a leitura aqui. Ok. Vou pegar os Nomes, dá um Select, né? Transformar o Name em um exemplo de gênero. E ok. E retorna o que eu preciso aqui mesmo. Vamos ver aqui, então, voltar no nosso GeneralImpositoryTest. Bom, então aqui eu estou gerando pra cada Nome um gênero de exemplo. O gênero é o Exemplos lá. Vou gerar eles. Ok. E aqui eu vou... vou colocar aqui as... as categorias, né, de relação. Ou eu posso até ignorar a parte de relação nessa parte. Mas, bom, vamos deixar ele estar aí. Ok. Vamos ver aqui o que está reclamando que eu não usei, né? O ExpectedQuantityItemsReturned. Mas isso aqui, Items, é esse carinha aqui que tem que bater.

**[05:32]** Vamos voltar lá. Também temos o StringSearch que a gente tem que usar, né, pra fazer a busca pessoal de fato. Mas o ExpectedQuantityTotalItems, porque o total de itens vai mudar conforme a busca que eu fizer, né? Eu posso fazer a busca por... ah, tem 10 itens que bateram com essa busca. Porém, dos 10 itens que bateram com essa busca, somente, digamos... somente a minha paginação é de 5, então eu vou ter somente 5. Então, aí vai mudar um pouco também. Ok. Então eu preciso desse carinha, do nosso ExpectedQuantityTotalItems, pra confirmar isso também. Confirmar se o total mudou. Então vamos lá, pegar aqui o total. Total should be esse carinha. Beleza. E vamos fazer o search, né?

**[06:17]** Aqui eu tenho o search que eu não usei. Então eu venho aqui, onde está o nosso input, e coloco aqui no search. Que é esse carinha aqui, ó. No search, coloco o search aqui. Bom, perfeito. Em tese é isso. Vamos rodar pra ver? Vou rodar. Claro que não vai dar certo, porque eu ainda não implementei nenhuma busca textual lá no repositório. Mas a gente vai ver que ele vai rodar, e vai dar alguns erros aqui, falando que os números não bateram, né? Poxa, esperava que fosse 3, mas encontrei 9. Esperava que fosse 3, mas encontrei 9. Esperava que fosse 4, mas encontrei 9. Então, na próxima aula, a gente parte pra implementar de vez ali, de fato, na verdade, no nosso Gema Repositório, essa busca textual. Beleza? Bom, muito obrigado por estar comigo mais uma aula.

**[07:02]** Espero você na próxima aula, e até a próxima, hein? Valeu!

---

← [Implementando a paginação no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a18-implementando-a-paginacao-no-search-do.md) · [Implementando a busca textual do search no GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a20-implementando-a-busca-textual-do-search-no.md) →
