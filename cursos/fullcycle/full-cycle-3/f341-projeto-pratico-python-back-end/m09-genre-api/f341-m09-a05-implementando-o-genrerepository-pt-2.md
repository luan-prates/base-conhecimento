---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Genre API"
aula: 5
titulo: "Implementando o GenreRepository pt 2"
duracao: "07:12"
status: transcrita
conteudo_id: 12454
video_id: "d2f9fd96-2270-4995-8c2a-6d905809315f"
temas: []
---

# Implementando o GenreRepository pt 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Genre API](f341-m09-genre-api.md)

← [Implementando o GenreRepository pt 1](../m09-genre-api/f341-m09-a04-implementando-o-genrerepository-pt-1.md) · [List API](../m09-genre-api/f341-m09-a06-list-api.md) →

## Transcrição

**[00:00]** Pessoal, agora que a gente tá começando a entender melhor essa parte do Django RM e como ele funciona com as relações, a implementação dos outros métodos vai ser um pouco mais simples. Você vai ver aqui, por exemplo, que a gente tem o getById, e o que é que eu tenho que fazer num getById, né? Eu vou ter que pegar, por exemplo, o GenreModel, vai ser igual a gen.objects.get, onde id é o meu id, beleza? E aí a gente só tem que fazer aquele tryExcept, por quê? Porque pode ser que o nosso gênero não exista, e aí a gente fez com que o nosso repositório faça o seguinte, se o gênero não existir, ele só retorna None, tudo bem? E se ele existir, eu vou retornar o Genre, e aqui na verdade não é Genre, é GenreORM, vamos lembrar disso, essa é a parte chata de lidar com o Django RM e entidades aqui, e o Genre é sim a minha entidade, beleza?

**[00:52]** E aí agora eu faço só o mapeamento, perfeito? E como que vai ser esse mapeamento? Eu vou simplesmente... Eu vou simplesmente pegar os atributos do meu gênero, inclusive eu acho que o Copilot tá fazendo algo que faz sentido aqui, vamos lá. Eu vou pegar o id, né? Eu quero adicionar um id que vai ser o id que veio do meu modelo, perfeito? Ou é claro que poderia ser simplesmente o id que você também passou, não faz diferença aqui. Eu vou pegar o nome, que foi o nome que tá vindo aqui do modelo que foi buscado, o executive, e a única parte de atenção aqui é a categoria, por quê?

**[01:39]** Porque pro meu modelo, ou melhor, pra minha entidade, eu tenho que passar um set de ids, então eu posso fazer aqui, por exemplo, olha só, eu tô iterando em cima de Genre.categories.all, isso aqui vai fazer a consulta no banco de dados, por todas as categorias associadas àquele gênero, tá bom? E em cada uma delas eu tô buscando o id, então eu tô simplesmente criando aqui um dicionário, não, eu tô criando um conjunto, um set de ids, e isso aqui já funciona pra gente, tá bom? Se quiser, se tem outras otimizações que a gente poderia fazer aqui, como por exemplo, ao invés de só fazer .categories.all, poderia fazer values.list, id.flat igual a true, é uma das opções, tá bom? Por quê? Isso aqui só basicamente tá falando pra você que você tá fazendo um select nessa tabela de categorias, e você só tá interessado no id, beleza?

**[02:28]** Então por simplicidade aqui na aula eu vou deixar assim, vou deixar o all mesmo, cadê? O category id for category in all, e mais pra frente a gente vai ver outras otimizações em outro módulo que a gente pode fazer, inclusive, nas nossas consultas, utilizando um repositório, tá bom? Porque é uma preocupação real quando a gente utiliza repositório. Então a gente tem aqui o nosso getById implementado, a gente vai implementar o delete, o delete acho que é o mais fácil de todos, ele simplesmente vai fazer genry.objects.filter id delete, então igualzinha como a gente fez o de categoria, tudo bem, a nossa listagem vai ser um pouquinho diferente também, a gente vai fazer o seguinte, a gente vai retornar uma lista, tá bom? De gênero, e vamos ver o mapeamento aqui do copilot, genrymodel.id, dessa vez ele já botou certo aqui, genrymodel.name, genrymodel.executive, e categoria id for category in genrymodel.categories.all, beleza, for genrymodel in genryobjects.all, então olha só o que a gente tá fazendo, a gente tá buscando aqui, tá criando uma lista, tá bom?

**[03:34]** De gêneros, de onde estão vindo esses gêneros? Estão vindo do orm.objects.all, beleza, porque eu tô buscando basicamente todos os gêneros cadastrados no meu banco, e pra cada um desses gêneros eu tô pegando as categorias associadas, então basicamente eu peguei o que eu fazia aqui e coloquei num loop, tá bom? Coloquei aqui numa lista, então mais uma vez parecido com o que a gente fazia com categorias, a não ser essa parte específica aqui, que tem essa consulta aqui dentro da nossa consulta de fora. E o update é um pouquinho mais chato, mas também nada muito complicado, a gente vai começar aqui com o nosso try, genrymodel.get, então vamos primeiro tentar pegar esse objeto, a gente no caso de, por exemplo, não encontrar o objeto, a gente pode dar um return none aqui, tá bom?

**[04:19]** A gente pode fazer esse update com a lógica que a gente quiser, então no meu caso eu falo que olha, se eu não encontrar esse objeto que foi passado, eu simplesmente não faço nada, retorno none, e se der tudo certo, a gente pode simplesmente vir aqui, e lembra daquele nosso transaction atomic, a gente vai precisar dele aqui de novo, tá bom? E a gente vai fazer genrym.objects.filter, id igual genryid.update, tá bem? Então basicamente eu tô fazendo uma consulta aqui pra atualizar o gênero que tem esse id, tá bem? E aí eu coloco name igual genry.name, executive igual genry.executive, então até agora eu falto aí o nome, e até daí se tá ativo ou não. Falta eu fazer o que? Falta eu adicionar atributos, não, falta o que?

**[05:07]** Falta eu adicionar categorias nesse cara. Então eu vou vir aqui, esse genrymodel que eu tinha buscado, e vou fazer .categories.set, tá bem? E aqui eu passo justamente o meu genry.categories. Então só pra deixar claro, eu tô pegando o meu modelo, o meu genrymodel, tô pegando as categorias associadas, ou melhor, esse descritor, que é meio que um proxy pra conseguir fazer consultas e operações com essa tabela, com essa relação many-to-many, e aqui eu dou um set, que é basicamente, eu tô dizendo agora, olha, a sua relação com ele vem desse cara aqui. Então é como se eu basicamente tô inserindo naquela tabela de gênero e categoria todas as entradas. E aqui eu vou fazer o que?

**[05:54]** Eu vou fazer genrymodel.categories.set, genry.categories. O set, ele basicamente faz a mesma coisa que o add fazia, por exemplo, de adicionar categoria, mas ele recebe um conjunto de categorias e ele sobrescreve a relação que existia antes. Então se antes eu tinha, por exemplo, romance associado a filme, e agora eu dou um set de passando uma lista de categorias, só passando, por exemplo, documentário, ele vai sobrescrever aquela tabela de relação entre romance e filme para romance documentário, não vai mais ter aquela relação de romance e filme anterior, tá bom? Então o set, ele é destrutivo nesse sentido, ele vai simplesmente sobrescrever toda a relação entre esses dois objetos. Então com isso, a gente tem o nosso repositório funcionando, beleza?

**[06:41]** E você pode se basear, inclusive, no teste que a gente escreveu aqui para o test-save e escrever testes para esses outros métodos também. Eu acho que vai ser um exercício interessante para você entender, mais uma vez, como fazer operações tanto no nosso Django RM quanto com o nosso repositório, é claro, especialmente nessas relações de relação, né, many to many, por exemplo, do gênero com categoria. Então fica o exercício para você escrever os testes aqui para esses métodos que a gente implementou, tudo bem? E vejo vocês na próxima aula.

---

← [Implementando o GenreRepository pt 1](../m09-genre-api/f341-m09-a04-implementando-o-genrerepository-pt-1.md) · [List API](../m09-genre-api/f341-m09-a06-list-api.md) →
