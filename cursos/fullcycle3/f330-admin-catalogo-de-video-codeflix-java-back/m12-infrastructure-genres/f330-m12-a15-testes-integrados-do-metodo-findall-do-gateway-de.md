---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 15
titulo: "Testes integrados do método findall do gateway de genre"
duracao: "14:16"
status: transcrita
conteudo_id: 8802
video_id: "fbce6deb-92e7-4dbc-83bc-747df38ef533"
temas: []
---

# Testes integrados do método findall do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Implementando o método findbyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a14-implementando-o-metodo-findbyid-do-gateway-de.md) · [Implementando o método findall do gateway de genre](../m12-infrastructure-genres/f330-m12-a16-implementando-o-metodo-findall-do-gateway-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje vai ser uma aula bem legal, porque a gente vai fazer os testes integrados do FineJaw, do nosso agregado de gênero e do nosso MySQLGate, do agregado de gênero. E por que ele vai ser um teste bem legal? Porque a gente vai usar o CSV Search, então vamos pegar um teste parametrizado, assim como a gente fez para os testes integrados do caso de uso do Category, se eu não me engano. Então, a gente vai fazer agora aqui o nosso MySQLGate para ficar um teste mais limpo e mais bem testado. Então, bora lá! Vamos abrir aqui o nosso Infrastructure, Search, Test, Java, Infrastructure novamente, Gênero e MySQLGate. Vamos lá para baixo e aqui a gente vai criar quatro testezinhos. O primeiro deles é o seguinte, o primeiro deles é public void given, empty, generous, when call, find all, should, return, empty list.

**[01:12]** Então, se a gente não pré-persistir nada, o nosso querido FineJaw deveria retornar vazio. Então, vamos lá! Given, FinalVarExpectedPage, igual a página 0, FinalVarExpectedPerPage, vamos pôr 10 ou 1 e FinalVarExpectedTotal igual a 0, porque a gente não vai esperar nenhum valor. Legal! Então, Final, vamos criar agora a nossa query, aqquery, igual a new search query, a gente vai passar 0, 1, então, page per page, vamos até colocar aqui, expect page, expected per page.

**[02:11]** Vamos colocar aqui, expected, quais são os outros parâmetros aqui que eu esqueci? Terms, sort e direction, expected terms, sort, direction. Passaram aqui então, expected terms, expected, cadê, cadê, sort, expected, direction. Legal! Como eles são strings, vamos colocar aqui uma string vazia para o sort, name e a direção, ask. Agora sim, a gente vai chamar o nosso querido WAN, generalgated.findAllAquery, FinalVarActualPage, legal!

**[03:11]** E aí, a gente vai finalmente ir para os DEMs da vida e vamos fazer todos os assertions aqui, então, assert equals expectedPage, igual a actualPage.perPage, expected, opa, esse é o perPage, esse aqui é o currentPage, tem aqui perPage, expectedTotal, igual a total, e aí o expected, na verdade a gente vai esperar 0, vamos colocar total também, porque ele já é 0, e items.size, então, ele não vai ter retornado nada aqui, bacana!

**[04:01]** Vou copiar esse teste aqui para usar de parâmetro como os demais, e agora a gente vai fazer já os testes parametrizados, então, aqui vai ser parametrizedTest, CSVSearch, e a gente vai colocar aqui todos os cenários de teste que a gente vai testar. Então, quais serão os parâmetros para a gente colocar aqui? Vamos colocar os parâmetros primeiro, mas vai ser basicamente isso aqui. Então, vamos arrumar, através do ctrl-g aqui para mim, eu consigo selecionar várias linhas e tirar esse cara, vou colocar tudo como string, e aí a gente muda esses caras aqui para int, int, e o total, se não me engano, tem que ser long.

**[04:53]** Legal! Basicamente, a gente tem o expected, o primeiro deles vai ser o terms, depois a gente tem o page, vamos pôr até as vírgulas aqui também, tudo tem que ser vírgula, tirar os iniciadores, depois é o perPage, depois é o itemsCount, então vai ser itemsCount, depois vai ser total, vamos copiar isso aqui, total, o itemsCount é int também, e por último, vamos ter aqui o nosso querido name, expectedGeneralName.

**[05:42]** Legal! Então, isso aqui, vala, vala, vala, a gente vai deixar só o sort e o direction, que não vai mudar para esse teste. Como é o nome do teste? Como vocês já podem imaginar, então, given a valid term, a gente vai testar se os filtros por termo vão estar funcionando. When false, find all should return filtered. Legal! Agora, o que a gente precisa fazer aqui? Primeiro, pôr os insumos do teste, e segundo, corrigir, criar os mocks e corrigir aqui só o último assert. É o seguinte, a gente vai ter que acertar o itemsCount, que é basicamente esse aqui, expectedItemsCount, e o name, expectedGeneralName, que vai ser igual ao primeiro cara, .get0.name, para garantir que veio o cara correto.

**[06:50]** Legal! Agora, vamos colocar aqui, qual é o insumo. Então, quando a gente filtrar por a cedilha, a gente espera da página 0 que venha 10 por página, e o itemsCount desta página vai ser 1, porque a gente vai criar só um mock chamado ação, que começa com a cedilha. ItemsCount total vai ser 1, no caso, e o nome vai ser ação. Vamos fazer a mesma coisa para dr, que vai ser drama. Vamos fazer a mesma coisa para com, de comédia romântica.

**[07:41]** Vamos fazer a mesma coisa aqui para cien, e aí vai ser o valor dele, ficção científica. E por último, vai ser o ter, de, como vocês já podem imaginar, terror. Show de bola! E aí, aqui no given, a gente vai criar o mockGenerals. A gente já vai criar um métodozinho helper, que ele já, basicamente, vai criar para a gente todos os gêneros do nosso teste. Então, generalRepository.saveAll.list.off.general.jpaint.from.general.newGeneral.

**[08:27]** Vamos lá, então o primeiro vai ser comédia romântica, e ativo o true. Vamos já colocar aqui os outros, ponto, vírgula, e aí vai ser o segundo cara. Ação, drama, terror, e ficção científica. E aí a gente remove o ponto vírgula aqui. Atenção para criar na mesma ordem que eu, porque a ordem aqui vai impactar em alguns testes, principalmente no teste que o sort é por createdEdge, e é onde mais impacta.

**[09:14]** Beleza, então mockamos ele aqui, já temos o nosso teste, agora a gente pode partir para o próximo teste, já estamos acabando, agora a gente vai fazer um teste para acertar o sort e o direction, para garantir que o sort e o direction estão funcionando. Então, given a valid sort and direction, when caused to find false, should return filtered. Então vamos lá, o que vai ser o CSV search aqui agora? Deve mudar um pouquinho, vai ser propriedade, direção. Então, expected sort, expected direction. Aí depois vai ser o page per page, there is count, total, e o nome do gênero. Aqui a gente não vai ter nada, vai ser só o termos que vai ser vazio.

**[10:09]** Tô de bola, expected sort, expected direction. Então, name, ask. Fazendo ordenação por sort deveria retornar ação. Fazendo ordenação e pegando o desk deveria retornar terror. Fazendo ordenação por created at, que é o que eu falei que impacta, o primeiro deles lá é o comédia romântica mesmo, created at e ask. E fazendo por created at desk, o último que a gente criou lá é a própria ficção científica, então até vamos checar, comédia romântica e ficção científica. Legal, ação e terror, é isso mesmo, show de bola. E aí aqui a gente tem que mudar que o expected per page é 10, o expected items count e total, na verdade todos eles são 5, porque a gente criou 5 no banco, então eles vão retornar 5 aqui.

**[11:09]** Legal, vamos para o último teste então, que é o nosso querido teste de paginação. Então aqui a gente vai esperar o page, o per page, items count, total e o nome. Então, expected genras, no plural. No csv search a gente vai passar direto a pagina e vamos esperar o nome aqui, então pagina 0, pagina 1 e pagina 2. Por pagina vamos pedir só 2, para que na primeira pagina retorne 2 itens, na segunda pagina retorne 2 itens e na última pagina retorne apenas 1 item.

**[11:55]** E aí o nome do que vai ser retornado na primeira pagina é ação e comédia romântica, na segunda pagina é drama e ficção científica e na última pagina é o nosso querido terror solitário, show de bola. A gente tem que mocar aqui o sort e o direction, o sort a gente vai fazer por name e o direction a gente vai fazer por ask e não vamos filtrar por termo algum. Aqui na verificação a gente tem que fazer uma tratativa diferente, igual a gente já fez no outro cenário, então vamos lá, int index igual a 0.

**[12:46]** Vamos iterar basicamente, expected genus.split por ponto vírgula, a gente vai iterar, iterate over, então vamos iterar sobre esse cara, esse cara aqui é o expected name, final var expected name. Vamos lá, actual page.items.get0, ou melhor, getindex.getname, esse cara tem que dar match com o expected name aqui, então vamos colocar ele aqui.

**[13:42]** Final var actual name, expected name tem que dar match e por último index mais mais. Show de bola, então agora ele vai bater o nome, vamos executar esses testezinhos aqui, eles obviamente vão falhar e na próxima aula a gente vai fazer a implementação do nosso Angel. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método findbyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a14-implementando-o-metodo-findbyid-do-gateway-de.md) · [Implementando o método findall do gateway de genre](../m12-infrastructure-genres/f330-m12-a16-implementando-o-metodo-findall-do-gateway-de-genre.md) →
