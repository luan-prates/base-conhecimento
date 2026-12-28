---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 9
titulo: "Criando caso de uso de listagem de gêneros"
duracao: "07:28"
status: transcrita
conteudo_id: 11902
video_id: "a271fe62-89d8-4f28-8821-774386c68154"
temas: []
---

# Criando caso de uso de listagem de gêneros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Criando caso de uso de pegar um gênero](../m17-genre-casos-de-uso/f344-m17-a08-criando-caso-de-uso-de-pegar-um-genero.md) · [Criando caso de uso de exclusão de gênero](../m17-genre-casos-de-uso/f344-m17-a10-criando-caso-de-uso-de-exclusao-de-genero.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando a nossa saga aqui no nosso CodeSafe, está se juntando o catálogo, vamos para o caso de uso de listagem. A gente já meio que viu aqueles parâmetros de busca lá com repositório, então o caso de uso não vai ter tantas mudanças, exceto ali na hora de consolidar todas as categorias que têm que ser retornadas, porque a gente vai retornar um conjunto de gêneros e tem que retornar todas as categorias desse conjunto de gêneros. Então, bora aqui para o VSCode, nós vamos ter o repositório de gênero no caso de uso e o repositório também de categoria. Então, a gente recebe ali o input que tem page per page, sort, sort year, o filter com a validação ali no categórios id, e aí nós criamos o parâmetro de busca, passa para o repositório e vai para o output, na verdade é que tem mais lógica.

**[01:01]** Olha só, quando a gente recebe aqui o search result, eu estou pegando aqui os itens e a gente vai trabalhar com eles aqui embaixo, mas eu estou extraindo todas as categorias relacionadas, é porque a gente vai, por isso que aquele find by id, ele é importante, porque a gente vai fazer aqui a consulta, está logo aqui embaixo. A gente extrai todos os ids de categoria, então estou usando o reduce, porque aí eu posso gerar aqui a minha coleção de categorias, a gente vai concatenando aqui, e aí eu passo para poder fazer a consulta.

**[01:54]** Inclusive aqui, eu poderia até fazer uma otimização, aqui seria tão útil para poder fazer, retirar duplicados, que aqui se eu tiver os gêneros com os seus categorias id, duplicado aqui, ele acaba fazendo a... se bem que não vai vir duplicado aqui, porque na hora de fazer o where, se eu passar o in com valores repetidos, ele vai acabar constrando, mas é desnecessário. Então seria uma otimização aqui, aí se eu tenho então as minhas categorias relacionadas, aí eu tenho que extrair a de cada gênero, então estou fazendo aqui um map, para poder ver em cada gênero, quais são as categorias que eu tenho aqui na minha listinha.

**[02:58]** Aí a gente faz a conversão de cada gênero com a sua devida categoria, que é as categorias do gênero que eu consegui capturar aqui com o filter, e depois consolida ali o pagination output, que é o que a gente já fazia antes. Então, na verdade, o output tem mais lógica, claro, porque o nosso objetivo aqui é retornar uma consulta consolidando esses dados, que são mais complexos, o output vai ter mais lógica mesmo, que a lógica da busca está toda abstraída aqui dentro do search. Vamos para o teste de unidade, então eu não tenho esse... por enquanto, depois a gente vai acrescentar esse fake aqui do Unit of Work, beleza.

**[03:50]** Aí vamos salvar aqui, deu tudo certo. Então, no caso do teste de unidade, a gente vê lá o ToOutput, então estou passando aqui um vazio para ver se ele vai consolidar tudo bonitinho. Aí agora chegou a hora de brilhar ali com os relacionamentos, então eu gero um gênero com duas categorias e vejo se ele consegue... aqui eu tenho um gênero, aí ele vai ter que ter um item com os dados do gênero e as categorias ali. Aí depois a gente faz a avaliação, ele faz a ordenação quando eu não passar nada pelo created yet, e depois pelo nome, aí observe que sempre vai ser mais complexo do lado de categoria quanto do relacionamento, então a gente adiciona aqui as categorias, depois verifica se está tudo bonitinho, se ele retorna aqui o que a gente precisa, porque o output vai ter que ser...

**[04:53]** aí eu estou usando o ToOutput, aí vai retornar o gênero 0 e o 2, mas aí vão ser essas duas categorias a princípio, então estou fazendo aqui a comparação com o output de saída, então o ToStilketEqual vai garantir que está tudo ok. Aí tem o filtro somente pela categoria ID, aí aqui eu já estou criando alguns gêneros, um com uma categoria, outro com dois, outro com três, então na hora de fazer a filtragem, a gente passa ali quantos IDs de categoria a gente quiser, mas se eu passar esse 0 aqui, então espero os determinados gêneros e sempre a gente está vendo se o formato está ok.

**[05:38]** Aí depois vai ter o paginate com sort, e a combinação do filtro com sort paginate, depois do categoria ID com sort paginate, o filtro com ele, e aí a combinação de todo mundo, filtrando por nome, por categorias ID e sort paginate. Eu estou sempre utilizando aquelas mesmas lógicas, os testes são bem parecidos com os do repositório, e aqui eu poderia usar o testheet também. Na verdade eu já estou utilizando o testheet aqui nesse caso, especificando os parâmetros. Vamos dar uma olhada aqui no int, provavelmente tem alguma coisa para poder ser ajustado, que são os models, então vou retirar aqui, retirar aqui também, só importa o repositório, importa o repositório, importa models, beleza.

**[06:44]** Acho que não tem mais nada aqui, porque não tem nada vermelhinho aqui do lado de cá, então deu tudo certo também. Então aqui a mesma lógica, inclusive eu já comentei, acho que eu já comentei disso no curso, esses testes que são bem repetidos, a gente poderia criar aquela ideia de fixture aqui para os use cases, aí a gente acaba deixando os testes menores e toda a entrada e saída fica nessas fixtures também. Então o código fonte vai estar aí, mas é basicamente só a lógica acrescentando aí o relacionamento, só falta aqui o de exclusão, mas o de exclusão também é muito simples pessoal. Então vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Criando caso de uso de pegar um gênero](../m17-genre-casos-de-uso/f344-m17-a08-criando-caso-de-uso-de-pegar-um-genero.md) · [Criando caso de uso de exclusão de gênero](../m17-genre-casos-de-uso/f344-m17-a10-criando-caso-de-uso-de-exclusao-de-genero.md) →
