---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 14
titulo: "Criando teste de integração de genre"
duracao: "07:44"
status: transcrita
conteudo_id: 11430
video_id: "2a1e296c-03f8-4956-a5c9-912774553cd5"
temas: []
---

# Criando teste de integração de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criando teste para a entidade adicionar e remover categorias](../m15-genre/f339-m15-a13-criando-teste-para-a-entidade-adicionar-e-remover.md) · [Criando a api e testes e2e de genre](../m15-genre/f339-m15-a15-criando-a-api-e-testes-e2e-de-genre.md) →

## Transcrição

**[00:00]** Então, agora, a gente fez o nosso teste de integração para testar o comportamento de todos os nossos components, ou seja, de todos os nossos recursos, porque individualmente a gente tem testes unitários que garantem o comportamento individual, mas eu sempre não posso mostrar a imagem aqui por questões de direitos autorais, mas tem uma imagem clássica que é o seguinte, imagina que a gente construiu uma bicicleta, então fui lá, construí a bicicleta, fiz a roda, a gente fez o teste, funcionou certinho, aí a gente fez o guidom, a gente fez as outras partes da bicicleta, porém, elas individualmente são perfeitas, mas no momento que a gente encaixa uma na outra, a roda é desproporcional à outra roda de trás, o quadro da bicicleta não é compatível com a roda, e por aí vai, então o teste de integração é justamente quando a gente pega todas essas components, ou seja, pega todas essas partes e testa se elas em conjunto funcionam certinho, para o teste de integração, eu poderia, agora aqui nesse momento, bater no Elasticsearch, não tem problema algum, não tem mesmo, tem mesmo porque a nossa pipeline de CI, essa pipeline que ele sobe um container do Elasticsearch, faz o download dos dados para dentro do Elasticsearch, então estaria tranquilo fazer esse teste também, bater no Elasticsearch, não tem erro algum, ou eu posso trabalhar também com o Stubs, é o que a gente vai continuar fazendo aqui, porque no nosso teste de Defend, aí sim a gente bate no Elasticsearch, pega os dados para verificar como que está essa comunicação também com esse serviço externo, que poderia ser um banco de dados, caso que o nosso banco de dados é o Elasticsearch, enfim, então vamos criar agora esse teste, a gente novamente vai aproveitar o que já está pronto, porque não faz sentido ficar criando tudo do zero, vamos agora um teste de Feature, temos aqui

**[01:40]** em Core, tem aqui de categoria, eu vou duplicar essa faixinha Category, eu vou chamar ela de Genre, Rename, Genre, Precisa, temos o Dataset, esse Dataset que depende aí a gente pode, não, não pode, porque isso é um Dataset específico, por exemplo aqui, tem essa Description, também não precisa de Description, beleza, já arrumei meu Dataset, com apenas informações que ele vai retornar para mim, lembrando que tudo isso foi muito bem explicado nos nossos capítulos aí de categorias, vamos começar aqui pelo List, pelo GetCategory, para pegar uma categoria simples, então vamos começar dando Replace, como a gente vai categorizar, eu vou colocar Genre, a gente vai Categories, não tem nenhum, Category, Genre, Categories, não vai ter nada, beleza, aqui a gente tem o nosso Stub, lembrando que esse cara aqui está pegando esse Stub aqui, bem importante ele, porque esse Stub implementa a interface do repositório, aqui também está certinho, vamos dar esse primeiro teste aqui, para ver se ele está explorando a Exception, quando eu passo um ID fake, vamos dar esse aqui, passou, maravilha, o segundo aqui, ele não vai passar, porque não quer retornar esse

**[03:26]** cara aqui, aqui eu vou criando um NewElement que faz Stub, certo, tá certo, ok, vamos remover essa Description, perfeito, vamos dar esse cara aqui também, passou, funcionou, vamos dar todos os testes, tudo passando, maravilha, então esse aqui já funcionou, fazendo esse Find, aqui ainda está com GetCategory, vamos colocar GetGenre, GetGenre, FindGenres, quando teste PHP, porque eu não preciso criar Class, nada do tipo, até funcionaria, aqui esse cara, porque a gente criou uma classe anônima, legal, bacana, mas, eu vou deixar desse jeito aqui, por enquanto, mas depois a gente vai refatorar isso, porque a gente pode utilizar aquele mesmo Stub, a gente já tem um Stub que faz isso, para não ter que criar essa classe anônima que implementa a interface, a gente já tem um Stub que faz todo esse processo, beleza, então vamos, primeiramente, fazer o nosso Replace, vamos clicar no H aqui, onde for Categories, aqui é Coloca Genres, a gente está tentando aqui é Maiúsculo, Minúsculo, e Categories, não tem, onde é Categories, coloca Genres, beleza, e vamos testar, beleza, testando o comportamento, veja que eu estou saindo bem rápido, bem

**[05:06]** direto ao ponto, porque tudo a gente já fez, já explicou bastante, ó, passou, bonitinho, as outras versões aqui, põe agora esse Stub, nesse return aqui que eu vou mudar, eu vou remover esse Stub que a gente criou aqui, Stub Elastic, recebe new Elastic, Stub, search Stub, aqui no construtor eu faço um Array com os dados que eu quero que ele retorne, maravilha, vamos ver se continua passando, ó, já falhou, o que eu errei aqui, X e Return Response Data, vem desse Response que eu acabei passando aqui, pega o Response Data daqui, tá, vamos fazer aqui de novo, Stub Elastic, recebe new Elastic, Stub, e aqui no retorno

**[06:51]** eu retorno isso daqui, porém que eu não passo um Disresponse dele, simplesmente o nosso Response, eu não vou refutar o outro Stub que tem lá, no de categorias, porque ele é interessante pra gente, até mesmo pra ter duas técnicas aí diferentes de implementação, legal, tá ok, bem mais enxuto, que agora eu posso remover esse Stub dessa classe anônima, volta aqui de novo, e voilá, passou, vou dar um, vou dar aqui pra rotar todos os testes, e tá tudo passando, então agora a gente fez o nosso teste de integração, porém esse teste de integração a gente trabalhou com Stubs, pra não ter que bater diretamente com o Elasticsearch, no teste em stream, depois de implementar a API, o Elastic e o GraphQL, aí sim a gente bate nesses, no Elasticsearch, pra pegar os dados que estão no Elasticsearch, então é isso aí, e bora continuar.

---

← [Criando teste para a entidade adicionar e remover categorias](../m15-genre/f339-m15-a13-criando-teste-para-a-entidade-adicionar-e-remover.md) · [Criando a api e testes e2e de genre](../m15-genre/f339-m15-a15-criando-a-api-e-testes-e2e-de-genre.md) →
