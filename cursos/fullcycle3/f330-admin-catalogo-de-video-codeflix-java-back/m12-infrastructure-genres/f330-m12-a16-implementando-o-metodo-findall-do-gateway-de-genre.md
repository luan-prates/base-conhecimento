---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 16
titulo: "Implementando o método findall do gateway de genre"
duracao: "06:42"
status: transcrita
conteudo_id: 8803
video_id: "87d9783b-f11a-4763-9dee-43453d585698"
temas: []
---

# Implementando o método findall do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Testes integrados do método findall do gateway de genre](../m12-infrastructure-genres/f330-m12-a15-testes-integrados-do-metodo-findall-do-gateway-de.md) · [Injetando implementação do gateway nos casos de uso](../m12-infrastructure-genres/f330-m12-a17-injetando-implementacao-do-gateway-nos-casos-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação, né? Vamos criar a implementação do find all do nosso genrom mysql-gateway. Então vamos lá até o genrom mysql-gateway. Aqui, cadê o nosso find all? Tá aqui embaixo, legal. Então vamos começar a implementar, né? Assim como a gente fez por categoria, não vai ter muito segredo, vai ser a mesma coisa, só que agora um pouquinho mais rápido. Então vamos gerar primeiro o nosso page request, que é a paginação para o banco de dados. Então, aQuery.page, aQuery.perPage, e aí a gente vai criar aqui o sortBy, e vamos criar aqui o sort, o direction, vamos colocar aqui ó, direction.fromString, legal, e aí aQuery.getDirection e aí aQuery.sort, bacana. Então a gente já tem aqui o nosso page request, findAllBar.page.

**[01:07]** Agora, a gente precisa criar a specification, né? Para usar como uma query, um where, um where clause dinâmico. Então vamos lá, optional.ofnullableQuery.terms, filter, a gente vai filtrar aqui str, str.empty, ou melhor, isBlank, a gente não quer o blank. Aí a gente vai mapear para praticamente um dis.assembleSpecificationOrElseNull, né? Então vai ser isso, findAllBar, where, e aí esse método a gente vai criar aqui, vamos criar private, ele vai devolver um specification de genre, ele se chama specification e ele recebe o terms. Ele vai retornar então o specification útils.likenamestr, que seria o terms aqui. Vamos ver o like, se ele já está bonitinho, upperHotKey, beleza, beleza, próprio terms. Ele já está bonitinho, certinho, então o nosso where já está criado. Agora a gente vai dis, vai chamar o nosso findAll de fato, né? Passando esses dois caras aí, então vamos chamar o findAll

**[02:49]** passando o page e passando o specification.where e o nosso querido whereClause aqui, legal. Opa, está invertido, né? Primeiro é o where e depois a página, a gente até pode fazer um import estático aqui, vamos ver se a gente criou esse método de fato. Acho que a gente nem chegou a criá-lo, então vamos basicamente fazer igual a gente fez para o de categoria, né? Então aqui na nossa camada de persistência, a gente vai copiar ele, vamos trazer para cá, para o nosso gênero, não tem muito segredo aqui, a gente só vai mudar então isso aqui, né? Que ele era categoria, agora ele aponta para gênero e se a gente vier aqui embaixo, ele já vai estar funcionando aí, vamos ver, findAll, page, specification de general JPA Entity, o whereClause e o página, vamos ver, ah tá, aqui ele está general, é general Entity, ok, agora sim funcionou, então findAll, page, ou melhor, results, e a gente vai retornar basicamente results.newPagination, porque a gente tem que devolver uma paginação, que é basicamente results.getNumber, PageResult, PageResult.getSize, PageResult.totalElements e por último PageResult.mapGNRE.toAggregate.toList

**[04:35]** Estou de bola, vamos aproveitar e ir lá no nosso MySQL de categoria e vamos fazer esse mesmo esquema que a gente fez ali que ficou muito bacana, isso aqui, a gente pode basicamente converter ele, passar ele para um método, né? Então, diz dois pontos, dois pontos, assembleSpecification, legal, e aí aqui a gente faz assim, assembleSpecification, dessa maneira, ele vai receber aqui, finalStringstr e não tem mais isso aqui, ele também não é um function, o IDE trollou a gente, é basicamente isso aqui, vamos colocar ele aqui embaixo e aí a gente nem precisa mais assinar para uma variável, a gente pode basicamente fazer isso e fazer isso direto, deixa eu ver se funciona.

**[05:41]** Category.jpa, o primeiro precisa ser, então vamos deixar ele assim bonitinho, dessa forma a gente só extrai para um método para ficar um pouquinho mais limpo, beleza. Agora vamos de fato voltar para o nosso GNRE e vamos executar todos os nossos testes aqui para ver se tudo está funcionando como deveria, né? Então, executando todos os nossos testes, vamos ver se o nosso findJS está funcionando como deveria, legal, excelente notícia, todos os nossos testes passaram com sucesso, vamos até executar de novo para garantir que não tem nenhuma intermitência, ficou de bola! Então, é isso, fizemos a nossa implementação para o findJS, todos os testes passaram, espero que vocês tenham gostado e aprendido bastante e vejo vocês então na próxima aula.

---

← [Testes integrados do método findall do gateway de genre](../m12-infrastructure-genres/f330-m12-a15-testes-integrados-do-metodo-findall-do-gateway-de.md) · [Injetando implementação do gateway nos casos de uso](../m12-infrastructure-genres/f330-m12-a17-injetando-implementacao-do-gateway-nos-casos-de.md) →
