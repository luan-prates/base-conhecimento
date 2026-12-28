---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 14
titulo: "Testes integrados do método findall do gateway de castmember"
duracao: "15:46"
status: transcrita
conteudo_id: 9121
video_id: "b1759531-e926-43fe-a006-bef70ea8ff19"
temas: []
---

# Testes integrados do método findall do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Implementando o método findbyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a13-implementando-o-metodo-findbyid-do-gateway-de.md) · [Implementando o método findall do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a15-implementando-o-metodo-findall-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o TTD, os testes unitários do FindAll, que é o nosso método com mais comportamento aqui, eu acredito, né, porque a gente tem que testar a paginação, tem que testar o filtro, testar um valor, retornar um ênfase. Então, é o método que mais gasta tempo aqui das nossas aulas, mas é um método muito rico, é um método muito importante, então bora lá. Vamos começar aqui com a nossa receitinha de bolo, e aí a gente vai criar três testes aqui, ou melhor, quatro testes, um para o vazio, um para testar a paginação, um para testar o search, e o outro para testar o que mesmo?

**[00:54]** Paginação, search, o filtro no caso, e search and direction, exato, um para testar a paginação, um para testar a ordenação, e um para testar o termo. Então, o primeiro é o seguinte. O segundo vai ser, given a valid term, when calls FindAll should return filtered.

**[01:55]** O terceiro, given a valid search and direction, when calls FindAll should return sorted. E, por último, given a valid pagination, when calls FindAll should return paginated. Bom, esse duente é mais simples de ser feito porque ele não precisa dos pré-registros criados, mas a gente vai criar logo em seguida.

**[03:05]** igual a string vazia, expectedSort, igual a name, e expectedDirection, igual a ask, os valores padrão. E aí depois a gente vai fazer um expectedTotal aqui, de zero, não vai ter ninguém. FinalVar, opa, FinalVar, aQuery, igual a newSearchQuery, searchQuery, beleza. ExpectedPage, expectedPerPage, expectedTerms, sortedirection. When castMemberGator.FindAllAQuery, FinalVar, actualPage, e agora os assertions.

**[04:06]** assertions.assert="expectedPage == actualPage.currentPage"; assertions.assert="expectedPerPage == expectedTerms.currentPage"; assertions.assert="expectedTotal == expectedTerms.currentPage"; Show de bola, agora a gente vai fazer os de baixo.

**[04:55]** Pra fazer os de baixo a gente precisa primeiro criar os nossos mocs, igual a gente fez pros outros caras. Então, vamos criar aqui um private void mocMembers, beleza. A gente basicamente vai chamar o castMemberRepository.saveAllInFlushList.off Beleza, vamos importar a lista aqui. E agora é basicamente castMember jpaEntity.from castMember.newMember O primeiro deles a gente vai criar aqui. Eu separei alguns nomes dos personagens de Game of Thrones e alguns outros nomes conhecidos do cenário.

**[05:52]** Então, primeiro Kit Harrington, beleza. E depois a gente tem Vin Diesel, não pode faltar o nosso querido Vin. E depois tem aqui o Quentin Tarantino, como um diretor, beleza. E depois tem o nosso querido Jason Momoa, como um ator de novo. E por último, não mais não menos que o Martin Scorsese. E um diretor, show de bola.

**[06:41]** Bom, beleza. Então aqui a gente já tem os nossos mocs. Agora a gente vai começar a criar os nossos tests. A gente colocou aqui ele como um arroba test, mas esses caras vão ser um outro que a gente já conhece, que é o parametrized test. E a gente vai usar CSV search. Então o primeiro aqui vai ser o teste busca por termos, então bora lá. Quando a gente buscar por Vin, na página 0, eu espero que venha um total de 10. E eu espero que venha um total de 1, um item count, um total 1 e que esse cara seja o Vin Diesel.

**[07:33]** Beleza, então vamos até já colocar aqui, final, string, expected terms, final, int, page, per page, items count. E aqui vai ser um long de total e por último uma outra string de expected name. Beleza, agora vamos para os próximos aqui. Então quando eu buscar por Taran, na página 0, per page 10, um total de items 1 e uma contagem 1, vai vir o Quentin Tarantino.

**[08:32]** Quando eu buscar por Jess, vai vir o Jason Momoa. Quando eu buscar por Mar, vai vir o nosso querido Martin Scorsese. E faltou um, que é quando eu buscar por Kit ou por Hare, vai vir o Kit Harrington. Deixa eu só ver se tá certo. Tá certo. Beleza, então a parte aqui de given, a única coisa que a gente vai fazer é basicamente chamar o mock members e criar os caras que estão faltando.

**[09:25]** Então expected sort igual a name e o expected direction igual a ask. E aí basicamente instanciar aqui o nosso query, na verdade eu vou copiar isso aqui tudo porque é basicamente tudo que tá faltando aqui. Beleza. Ah tá, e aí a gente tem que também usar o expected name aqui né. Então, items get0.getname, deixa eu garantir que são os mesmos nomes. E aqui o items count a gente usa aqui. Bacana, então esse cara vai ser muito parecido aqui pro debaixo, e esse cara também vai ser muito parecido aqui pro debaixo.

**[10:19]** Então eu vou trazer pra cá, e a gente vai corrigir aqui agora. Agora como é sort and direction, então name, ask, 0, 10, vamos fazer uma paginação de 5. A paginação vai vir 10, o per page é 10, só que a gente só cadastrou 5, então tem que vir 5 pro total e 5 pro items count. Aqui basicamente a gente vai ter, deixa eu copiar isso aqui pra facilitar. Mas o primeiro cara na verdade vai ser o expected sort, o segundo expected direction.

**[11:10]** E aí o terms aqui, final, term vai ser uma string vazia, a gente vai mocar ele aqui. Beleza, então bora lá. Name, ask, e aí o primeiro cara vai ser o jason momoa, porque por nome e por direção é ele. Name, ask, 5, 5, e o último cara é justamente o Vin Diesel. Agora vamos buscar por created at, ask, 5, 5, e o primeiro a ser criado lá foi o Kitty Harrington.

**[12:06]** E agora por último, created desk, 5, 5, foi o Martin Scorsese. Então esse teste também está pronto, agora vamos para o último, vou passar pra cá. E esse teste é o de paginação, então vamos lá. Do mock a gente vai precisar agora de outros parâmetros, vamos deixar eu copiar isso aqui pra cá. Sort direction não vai ter, expected page, per page, items count, total e name haverão.

**[12:57]** Então basicamente, page, per page, items total e o name. O name ainda vai ser o nome, serão dois nomes, então vamos lá, deixa eu remover isso aqui tudo. O primeiro cara, página 0 com 2, 2, 1. Nessa a gente vai trazer 2 por página, e aqui vamos continuar trazendo 2 por página, só que a página 1 e a página 2. Como o 5 não muda, items count vai vir 2 e aqui o 1, beleza. E o primeiro cara que vai vir é o Jason Momoa seguido do Kitty Harrington.

**[13:45]** Depois vai vir o Martin Scorsese, porque o padrão é nome ASCII, com o Quentin Tarantino. E aí por último o Vin Diesel. Então vamos lá, deixa eu copiar isso aqui porque vai ser muito parecido. Beleza, mock members, expected term, e a gente vai precisar mockar esses dois caras também porque eles não estão lá em cima. Sort and direction, quando chamar a paginação, ok. O sort vai ser por name, ASCII, e o term vai ser um filtro vazio.

**[14:36]** E aqui a gente vai fazer aquele truque que a gente já fez antes. Então int index igual a 0, for final var expected name, 2 pontos, expected names, ponto split, isso aqui. E aí o expected names vai vir aqui, que são esses dois aqui. A gente está splitando por ponto e vírgula e verificando que o name é igual ao index. E aí depois a gente vai dar o index mais mais aqui. Beleza, então show de bola.

**[15:22]** Vamos executar aqui todos os nossos testes, eles vão obviamente quebrar. Na próxima aula a gente vai implementá-los e garantir que todos os nossos testes estão passando corretamente. Beleza, quebraram. Então pra aula de hoje é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método findbyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a13-implementando-o-metodo-findbyid-do-gateway-de.md) · [Implementando o método findall do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a15-implementando-o-metodo-findall-do-gateway-de.md) →
