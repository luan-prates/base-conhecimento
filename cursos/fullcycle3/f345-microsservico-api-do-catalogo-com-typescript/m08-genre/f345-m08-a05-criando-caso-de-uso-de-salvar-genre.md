---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Genre"
aula: 5
titulo: "Criando caso de uso de salvar Genre"
duracao: "11:25"
status: transcrita
conteudo_id: 14817
video_id: "cfb486c7-a51c-4f47-9c51-bb4d407e2c70"
temas: []
---

# Criando caso de uso de salvar Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Genre](f345-m08-genre.md)

← [Criando repositório para Genre](../m08-genre/f345-m08-a04-criando-repositorio-para-genre.md) · [Terminando casos de uso de listagem e exclusão de Genre](../m08-genre/f345-m08-a06-terminando-casos-de-uso-de-listagem-e-exclusao-de.md) →

## Transcrição

**[00:00]** Salve, beleza? Conte na nossa saga que é a nossa API do catálogo. Agora vamos implementar o caso de uso que vai salvar o gênero. Vai ser bem simples também, mas tem um ponto agora que vai envolver ali as categorias. A gente vai precisar fazer um pouco parecido com o que foi no microserviço anterior, mas vai ser diferente ali por conta da questão dos excluídos. A gente vai implementar esses métodos juntos. Então, bora aqui para o nosso código. Eu já trouxe algumas coisas implementadas, então, primeira coisa, o nosso caso de uso de salvar, ele vai receber uma classe que tem o id do gênero que precisa ser um UID, ele é obrigatório, o nome do gênero, a listagem de IDs, tem o executivo que a gente já tinha feito essa partezinha aqui, e aí tem a data de criação, aquela mesma história, então isso aqui não tem diferença.

**[00:53]** Então nós vamos receber aqui esse input, e aí se o gênero existir eu vou atualizar, caso contrário eu vou criar. Mas claro, eu preciso saber se essas categorias que estão chegando aqui, elas existem no Elasticsearch, senão eu não posso permitir que se crie ou que se atualize. Então, tanto no caso da criação, quanto no update, nós vamos ter aqui um método para poder pegar os nested categories props, porque eu estou usando o método de sync nested categories. Ele vai receber ali as propriedades, vai montar o mapa com as nested categories.

**[01:41]** É difícil falar, posso acrescentar um S depois do nested categories, né? É difícil falar, posso acrescentar um s depois do nested, né? Então, ele vai pegar aqui e fazer a criação lá com o factory method, tá? Então, por isso que eu chamei exatamente disso aqui, porque eu não estou criando ele, né? Quem é responsável por criar é o próprio agregado. Beleza. Então, vamos fazer aqui o seguinte. Eu vou criar ele aqui embaixo. Vai ser um método privado. Get categories props. Dá para ver o que a IA está fazendo aqui? É, a IA está fazendo tudo errado, né? A IA, dessa vez, ela não acertou. Então, nós vamos receber os IDs das categorias.

**[02:29]** E aí a primeira coisa que eu vou fazer é this categoryRep que eu já recebi lá no construtor, eu quero usar aquele método findByIDs que a gente já criou, a gente já sabe o que ele faz. Então eu passo aqui um categories ID e eu tenho que passar uma coleção de objetos de valores, né? Então eu tenho que fazer a conversão aqui. Então, map para cada ID que eu tiver vou fazer um new category id que já tá importado lá em cima na minha aplicação, pronto então o que que ele tá chiando aqui comigo que eu eu não fiz aqui um new ah, tá faltando na verdade fechar uma chavezinha aqui Aí falta Quer dizer, parênteses, né?

**[03:30]** Então esse cara aqui Ele me devolve Os que existem e os que não existem É um pouco parecido com o que a gente já fez Lá no outro microserviço Então aqui Eu tenho o exists Que eu vou chamar de categoriesExists, e o notExists de notCategoriesExists. Pronto. Então se eu tiver alguma coisa em categorias que não existem, a gente pode fazer aquele Troll New Entity Validation Error, aí aqui eu passo um array, e aí vou falar aqui o field, aqui vai ser o categories ID, e aí eu falo aqui para cada uma que não existe, eu faço um mapa, para que a gente possa colocar o erro de not found para cada uma que não exista.

**[04:40]** A gente já criou esse formato aqui, então, aqui eu posso fazer um new not found error, que tem que ser o nosso. Acho que ele já está importado lá em cima. Está aqui. Então, ótimo. Então, aqui eu passo o c ponto... Na verdade, isso aqui é o objeto de valor, né? Vou colocar aqui vo.id e a entidade que é a categoria. A gente pega aqui a mensagem e passa pra cá. Pronto. É porque eu aceito aqui o id, né? Que eu tenho o objeto de valor aqui. Ou ele não tá... É porque eu não coloquei a weight pronto, então aqui agora eu tenho o category id, né, beleza e aí, no final das contas aqui eu tenho que retornar pra cada, na verdade, que existe, não é objeto?

**[05:49]** Para cada um que existe. Eu tenho que retornar o categoryId. Eu tenho que retornar o name. Pois active. tem que retornar o name o isActive e o createdAt. E aí como não deu nenhum erro da tipagem aqui, poderia inclusive falar que eu vou retornar aqui uma promessa de um nested category constructor props array que eu garanto aqui que se eu tiver retornando alguma coisa errada, ele chearia aqui, então sumiu todo o erro aqui na barra onde eu estou passando o scroll, não tem mais nenhum errinho conforme o que eu estou passando. E aí eu já criei aqui um teste de unidade e outro de integração.

**[06:52]** Então tem aqui o repositório em memória de gênero e em memória de categoria também. Então caso se eu chamar aqui o createGenre quando a categoria, quando na verdade o gênero não existe também é o mesmo comportamento só que por update aí tem o get categories que eu estou olhando se ele vai lançar ali um erro de not found quando não existe, se eu passar um fake id ali para, estou acessando a função privada e se ele retorna exatamente os dados certinhos e aí um método aqui para poder testar o createGenre aí quando a entidade não é encontrada que ele vai acabar lançando um erro aí a criação dela e depois para o update enfim, esses são os mesmos testes que a gente já estava fazendo antes.

**[07:47]** Vamos só validar se está tudo ok. E agora no caso da integração, que eu vou testar já um outro nível, eu estou fazendo aqui a criação bonitinha, e depois avaliando se ele vai ter lá o mapa com o ID da categoria em questão, com o nested category, tudo bonitinho, com o object pra... que ele não tem problema pra poder fazer igualdade entre os objetos. E o update também, tá? Então, o que a gente já fez... aqui, ó, pronto. Tá, então, nós temos aqui a nossa lógica que acabou não mudando o que a gente já tinha feito, né, que é pra poder fazer a sincronia, mas o que mudou agora é justamente esse método. E eu posso até acrescentar um detalhe aqui, pessoal, que isso aqui é importante.

**[08:37]** É essencial, na verdade, que eu veja que os soft deleteds não estão incluídos, né? Veja que os soft deletes não estão incluídos, né? Porque se eu estiver tentando atualizar o gênero ali com uma categoria que já está excluída, eu já não deixo. A questão vai ser justamente essa, para poder ser revisto, por que eu estou tentando passar uma criação de um gênero de uma categoria que não existe, ou estou atualizando esse gênero, estou passando uma categoria que já foi excluída. É porque eu estou sincronizando as duas bases de dados. LASC, SEARCH, MICE e QL. Então, a gente faz esse ignore aqui. Vamos até rodar o testezinho de novo, para poder garantir que está ok.

**[09:25]** Show de bola. Então estamos com os testes passando. Deixa eu só rodar o teste em cima do próprio core do gênero aqui. Para poder... Ele não deixa eu pegar de novo. Vamos pegar aqui. ele não deixa eu pegar de novo, vamos pegar aqui prontinho todos os testes estão passando, agregado agora porque que ele não testou testou, ah não, tá certo certo ele testou aqui os testes mas tem o teste da do mapper que deveria ter feito, né por que ele não pegou esse teste aqui pronto acho que ele passou, ah ele pegou todos sim, é porque eu acho que ele passou, ah, ele pegou todos sim, é porque eu acho que não tinha aconteceu alguma questão aqui, peraí, deixa eu avaliar isso aqui, porque eu tenho que garantir que os testes estão passando todos, né ele deixou de pegar coisa aqui então aqui na verdade eu nem preciso passar isso.

**[10:48]** Agora sim, ele pegou todos. Pronto, eu tenho oito testes aqui. É porque eu tenho os de cima, por causa desses warnings aqui, eu não tinha visto. Então, show de bola. Passamos essa parte aqui. E vai ter também a parte da exclusão do gênero, mas é a mesma coisa. vai ter também a parte da exclusão do gênero mas é a mesma coisa mas depois a gente vai lidar com essa questão da exclusão fazendo um recurso mais avançado ali na busca pra gente poder garantir consistência eu vou ter esses subdocumentos que estão excluídos, mas o agregado em si não está, isso vai trazer umas outras decisões que a gente tem que tomar na nossa aplicação pessoal, mas vamos seguindo a nossa saga é isso aí, e até

---

← [Criando repositório para Genre](../m08-genre/f345-m08-a04-criando-repositorio-para-genre.md) · [Terminando casos de uso de listagem e exclusão de Genre](../m08-genre/f345-m08-a06-terminando-casos-de-uso-de-listagem-e-exclusao-de.md) →
