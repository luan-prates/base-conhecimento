---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - API"
aula: 4
titulo: "Criando controller de genre"
duracao: "12:03"
status: transcrita
conteudo_id: 11946
video_id: "3c3733d6-181d-4dd1-8d03-127040dcfa18"
temas: []
---

# Criando controller de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - API](f344-m18-genre-api.md)

← [Registro do servico do unit of work](../m18-genre-api/f344-m18-a03-registro-do-servico-do-unit-of-work.md) · [Sobre reuso dos módulos genre e category](../m18-genre-api/f344-m18-a05-sobre-reuso-dos-modulos-genre-e-category.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuando a nossa saga aqui no nosso CodePix, nosso admin do catálogo. Agora vamos para o controller do gênero, que é o central aqui, a gente está fazendo a API do gênero. Então, bora para o VSCode, já. Não tem muitas diferenças em relação à categoria, apenas os próprios casos de uso. Estou injetando-os da mesma maneira. Aí tem o DTO na criação, tem o DTO na busca, a mesma validação quando estou buscando um gênero, ao fazer o update também tem o seu DTO, e ao fazer a exclusão tem o 204 como status code. E aqui a execução, também a validação e o serializing.

**[00:45]** Então, o corpo desse request, ou melhor, desse controller, é a mesma coisa. Vamos dar uma olhada aqui no teste de unidade dele. Então, cria-se a instância do controller. Aí eu tenho o output aqui do caso de uso de criação, que obviamente vai ter tantos IDs das categorias, quantas categorias consolidadas, já com os dados quase completos, parciais, mas com o suficiente para que seja usado lá no front-end. Então, quando acontecer que o nosso caso de uso, que na verdade é um objeto com um execute moqueado, eu tenho que ter o retorno do output com a promessa.

**[01:31]** E aí a gente faz a verificação ali. Então, inclusive essa linha aqui nem tem necessidade. O update é a mesma história. Não tem a exclusão também, a mesma coisa. Na hora de fazer o get e a listagem. A única coisa que vai mudar realmente é a questão dos dados. Então, vamos até tirar esses comentários daqui, que eu acho que eu copiei lá de categoria. No caso da integração, que vai ter algumas diferenças, que a gente já viu na aula passada, na hora de criar o módulo, eu preciso criar ali, estabelecer o Unity Worker como dependência, porque ele é um scope request, que é um teste de integração.

**[02:18]** Eu não tenho request aqui e ele seria criado quando é find, então a gente basicamente recria ele novamente. Esse valor aqui que vai ser compartilhado em todos os meus testes, obviamente cada teste é recriado, porque tem um before each. Mas aí a gente pega o repositório de gênero e de categoria, e na hora de realizar aqui os testes, a gente vai precisar de fazer algumas coisas também com repositório de categoria. Na hora que eu vou fazer aqui o create, para poder criar gênero, eu já tenho que ter categorias no banco de dados, porque nós temos lá aquela integridade referencial no banco.

**[03:07]** Então, vamos dar uma olhadinha aqui nas fixtures. Temos as keys em response, então na hora que eu for responder alguma coisa, eu tenho que ter id, nome, categories.ids, categories, isActive e createdYet. Então, na hora que for criar aqui o arrangeForSave, eu estou gerando uma instância de faker para o gênero e uma categoria. Aqui eu não estou preocupado muito com a variação dela, poderia criar mais de uma, e a gente vê aqui como o Teste da Era Builder ajuda. Imagina, sem o Teste da Era Builder, você tem que toda vez fazer um construtor, o construtor mudou e vai causando um monte de problemas ao longo das refatorações. Se refatora alguma coisa em categoria aqui, dificilmente a gente vai mexer nesses métodos.

**[03:56]** Então, nós vamos enviar os dados com o nome e o id de categoria. Aqui, no caso, eu estou colocando o relation para poder capturar aqui. Se eu tiver vários relations, eles viriam aqui, eu uso o repositório outro relacionado e faço a inclusão. Então, tem os dados esperados, e aqui eu estou usando mais uma vez aquele arrayContainer, nem precisava, por causa que é uma categoria só, mas eu já estou deixando preparado. Então, lembre-se que banco de dados, a gente não está estabelecendo uma ordem, poderia até colocar ordenado por padrão pelo nome da categoria de forma ascendente, mas como não tem nenhum padrão, então não sei o arrayContainer, se contém, ele vai passar o teste.

**[04:50]** Aqui também, para o categoriesId, diz a mesma coisa. Aí tem o... Ah, não, eu fiz mais de um caso, achei que eu tinha feito só com uma categoria, eu fiz várias aqui, na verdade. Eu criei aqui nesse primeiro caso, que eu coloquei case1, eu passei uma categoria só aqui, eu já passei com várias, a gente tem que testar com várias. No final, aqui tem o case1 e case2, que vai ser interagido com o testeId, e acaba acelerando os nossos testes também, faz a veriguação se o que nós estamos recebendo aqui está condizente com o que está lá. Aí eu fiz até a separação da verificação das categorias. Fiz a primeira verificação aqui dos dados básicos, e depois fiz a verificação aqui do presente como um todo.

**[05:48]** Daria até para a gente poder, porque eu não expecto aqui... A gente tem o caso das categorias, vamos colocar aqui o teste. Vou rodar esse teste. Poderia até acrescentar aqui... Categories, vai ser... Expected Categories. Aí aqui ele vai criar... Ah, não, porque eu estou fazendo um 2JS, ah, estou fazendo um 2JS, pronto, está certo. Eu não tinha olhado aqui, está certinho.

**[06:39]** Estou achando que isso aqui é o presente. O presente está sendo checado totalmente aqui embaixo, porque a gente está pegando aqui as relações, mais a entidade que eu consultei do banco de dados, e avaliando se os dados são iguais. Então, tem o update, é a mesma história também. Aí é interessante na fixture ter as variações, aqui tem o caso quando a request é inválida, que isso é testado lá no end-to-end. Aqui tem os casos que você vai variando os dados, array containing, para poder fazer a avaliação depois. Aí tem a exclusão, que é a mesma coisa da categoria, inclusive aqui eu tenho que mudar para gênero, depois eu tenho que fazer um rastreamento desses nomes aqui, que provavelmente deve ter ficado algum nome para trás.

**[07:34]** Já na listagem, que fica simples por causa das fixtures, vamos pegar aqui um caso do list. Eu estou usando o mesmo esquema de categoria e castmember. Cria-se quatro ali entidades, eu estou criando uma categoria aqui, aí eu tenho as relações, e no caso aqui, acho que eu coloquei uma só, para que a gente possa fazer o test aqui com esse incremented, aqui eu já estou criando mais quatro, quando eu estou trabalhando com o unsorted, que aí eu posso fazer os filtros mais específicos.

**[08:20]** Então, a gente tem ali o primeiro gênero, o segundo, o terceiro, o quarto, e aí o primeiro caso, se eu não passar nada, ele vai ter que ordenar pela data de criação de forma decrescente, então ele vai ter que inverter os quatro, uma página só, total de quatro, aquela mesma história, mas aí a gente passa os relations, e aqui na hora que eu estou fazendo o before it, escolher esse lugar para poder pegar as relações, values, porque eu estou usando aqui um map, para poder lidar com elas, como aqui. Aqui também eu estou usando um map.

**[09:11]** Às vezes, se a gente quiser pegar os valores dos IDs, então é igual aqui. Agora, se eu estou fazendo o expector do presenter, aí no caso das categorias, eu estou pegando todas que eu tenho ali na entidade de gênero em questão, estou mapeando para poder pegar o ID, que aí eu posso pegar a categoria em questão ali no mapa através do ID dela, e não fico dependendo necessariamente do índice, então fica mais fácil para poder fazer a montagem aqui do nosso expected presenter, que vai fazer a verificação com o presenter que foi recebido daqui do search.

**[10:02]** Então, são apenas algumas questões mais específicas para que a gente possa fazer esses testes. Então, aqui também está ok. Vamos dar uma olhadinha também em providers, porque em providers, o que vai ter de diferente é o Unit of Work, que a gente está pegando ele com o nome, ao invés de usar lá o tipo do SQLite para evitar que a gente fique dependendo ali das referências da infraestrutura, mas tem o caso da categoria também. A gente precisa registrar em categoria a parte do validator, que agora eu estou colocando assim, Validations, e aí eu registrei a classe, e ela vai ter que ser acessível aqui no nosso módulo.

**[11:02]** Então, eu estou importando o módulo de categoria para poder acessar o serviço. Eu vou falar disso na próxima aula. E dentro do provedor, e dentro do provedor, a gente está importando aqui o repositório e também o validador em algum lugar. Por isso que esses nomes são importantes, porque aí a gente não fica dependendo de saber qual é o nome que foi registrado lá. Os nomes aqui, apesar de alguns ficarem grandes, mas fica tudo registradinho, fácil para poder buscar com o autocomplete. Então, tem que puxar aqui o provide dele também.

**[11:50]** Maravilha, pessoal. Então, estamos aqui com esses testes. Depois a gente vai lá para o end-point separadamente. Restou aqui os DTOs e essa parte do módulo para a gente poder fechar. Então, vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Registro do servico do unit of work](../m18-genre-api/f344-m18-a03-registro-do-servico-do-unit-of-work.md) · [Sobre reuso dos módulos genre e category](../m18-genre-api/f344-m18-a05-sobre-reuso-dos-modulos-genre-e-category.md) →
