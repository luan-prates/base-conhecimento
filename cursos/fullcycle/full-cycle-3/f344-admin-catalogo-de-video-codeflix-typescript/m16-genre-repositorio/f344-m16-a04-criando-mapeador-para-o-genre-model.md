---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Repositório"
aula: 4
titulo: "Criando mapeador para o genre model"
duracao: "07:00"
status: transcrita
conteudo_id: 11892
video_id: "59a74619-b730-4724-9100-088b9dae513b"
temas: []
---

# Criando mapeador para o genre model

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Repositório](f344-m16-genre-repositorio.md)

← [Criando model Sequelize de Genre](../m16-genre-repositorio/f344-m16-a03-criando-model-sequelize-de-genre.md) · [Criando repositório sequelize de Genre](../m16-genre-repositorio/f344-m16-a05-criando-repositorio-sequelize-de-genre.md) →

## Transcrição

**[00:00]** Salve, dessa beleza? Continuando a nossa saga aqui no nosso Codefix, assistindo o catálogo, uma vez que a gente tem lá o nosso módulo de gênero, nós vimos na última aula ali que é o SQLite TypeScript, exige que a gente crie o módulo Pivot, ele tem que ser especificado, e a gente está preferindo trabalhar com ele, habilitando lá os dois relacionamentos, nós temos que criar o mapeador do repositório. O repositório a gente vai começar a ver na próxima aula. Então, nessa aula, eu quero mostrar para vocês aqui o mapeamento, então nós vamos ter os dois métodos, um é para converter para a entidade quando eu tenho o módulo vindo, e outro para converter para o agregado de gênero, poder chamar a entidade de agregado, enfim.

**[00:45]** Então, vamos dar uma olhadinha. Quando eu estou convertendo da entidade para um módulo, que eu consigo fazer o toJson muito útil, que eu pego todas as propriedades. Então, lá em gênero, basicamente eu tenho, na entidade de gênero, tenho todas as propriedades que são idênticas, exceto o categoriesId que está sendo tratado lá como um mape, então nós podemos concatenar as outras propriedades, pega-se o categoriesId e converte ele para uma coleção de genreCategoryModel, ou seja, o nosso módulo intermediário, passando ali o id do agregado e o id aqui da categoria.

**[01:40]** A gente está recebendo aqui o array, não estou recebendo o mape, não tem que lembrar que nós estamos quebrando o mape, transformando num array de ids de categoria. Esse formato aqui, então, para a gente poder criar, por exemplo, é só passar, isso aqui já vai funcionar, como eu falei na última aula. Se a gente passar isso aqui para um create, ele já faz a criação ali, a gente tem que prestar atenção depois no número de transações que estão sendo envolvidas ali, mas ele faz com um método só, não significa que ele está usando o modo transação. Cuidado com isso, cuidado com qualquer ORM, que às vezes você não tem certeza se ele está fazendo isso.

**[02:29]** Então, beleza. Então, o outro método aqui, que é converter para entidades, recuperei lá um gênero do banco de dados. Como que a gente faz a recuperação? Passar as propriedades comuns, os relacionados, é ok, então eu posso pegar o módulo, fazer o mesmo toJson, as propriedades, eu passo aqui. Em relação ao id do gênero, tem o id, zero ali o objeto de valor. Mas, em relação às categorias, a gente pode criar mais linhas para poder garantir que está tudo ok. Então, eu estou separando aqui o categories id igual a um array vazio, por quê?

**[03:17]** Às vezes, a gente pode fazer lá um find, um find by pk, qualquer find, esquecer de fazer o include do relacionamento, ou não ter nenhum relacionado. Então, ele não coloca isso aqui como um array vazio. A gente vem aqui, se eu não me engano, até um undefined. Então, essa normalização aqui é importante, porque eu não teria o valor se eu não tenho relacionado. E, às vezes, pode acontecer, meu banco de dados é a fonte da verdade, mas por que não a gente ter uma validação nesse sentido? Então, estou pegando aqui cada id, convertendo para o objeto de valor, beleza. Então, eu posso criar o notification, porque agora eu tenho um cara que eu consigo empilhar regras de validação.

**[04:08]** Se eu não tiver nada aqui, poxa, então é um erro, né? Ele não pode ser vazio. Estou aproveitando o mesmo erro lá do class validator e adicionei um campo. Então, aqui eu já adiciono, não fiz o lançamento da exceção, passo para o meu agregado, vou passar ali o map, e faço o validate. Então, a gente copia. Por isso que é bom ter lá o copy errors do notification, porque eu posso copiar coisas de um notification para o outro. A gente pega qualquer outros erros que possam existir aqui no gênero, com catena com que a gente criou aqui em cima. Olha, se tem erros, e aí costa ali um anti-validation erro, e nesse caso, acabaria se transformando num erro 500 lá no nest, que agora a gente sabe tratar isso com os filters, né?

**[05:02]** E aqui retorna o gênero. Eu já tenho os testes disso aqui também. A gente tenta criar aqui um módulo inválido. A mesma coisa que a gente fez na categoria. Aqui, no caso, tem um nome que tem mais de 255 caracteres e categories vazio. Então, se eu passar um toEnt fazendo esse makeModel que nós criamos aqui nesse arrange, que eu poderia testar várias possibilidades, ele vai ter que lançar o erro, porque se ele não lançar, o nosso teste vai falhar, aí eu vejo se é um anti-validation erro, e se tem os erros, a gente colocou aqui, a categoriesId não pode ser vazio, e o nome precisa ser até 255 caracteres.

**[05:58]** E aí faz o teste da conversão. Então, eu tenho a criação de um gênero já passando os relacionados. Aí, no create, se eu quero que o retorno dele aqui já retorne com o módulo com os relacionados, eu tenho que colocar um include, tá? Não é porque eu estou passando relacionado aqui, senão no módulo, se eu colocar .categoriesId, ele não vai ter essa informação ali. Então, eu passo o módulo, aí vejo se tem esse formato, se tem o id do gênero, o nome, os dois relacionados aqui, que é o que eu incluí. Eu estou fazendo aqui o toJSON para poder fazer uma comparação simples aí para não comparar os dois objetos e correr o risco do Jest não passar igual.

**[06:50]** Então, esses detalhezinhos, eles contam demais. Agora, uma vez criado isso aqui, é só fazer a festa lá com o repositório, pessoal. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando model Sequelize de Genre](../m16-genre-repositorio/f344-m16-a03-criando-model-sequelize-de-genre.md) · [Criando repositório sequelize de Genre](../m16-genre-repositorio/f344-m16-a05-criando-repositorio-sequelize-de-genre.md) →
