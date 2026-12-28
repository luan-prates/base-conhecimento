---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 7
titulo: "Testes integrados do método create do gateway de genre"
duracao: "09:02"
status: transcrita
conteudo_id: 8794
video_id: "e39e3a3e-d68c-42ed-bf2f-70aa3f176ae0"
temas: []
---

# Testes integrados do método create do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Corrigindo alguns probleminhas e criando a implementação do gateway de genre](../m12-infrastructure-genres/f330-m12-a06-corrigindo-alguns-probleminhas-e-criando-a.md) · [Implementando o método create do gateway de genre](../m12-infrastructure-genres/f330-m12-a08-implementando-o-metodo-create-do-gateway-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai começar o TDD, né, do método de criar categoria e a gente vai fazer dois testes que é o teste criar categoria, criar o gênero, né, perdão, com categorias e criar o gênero sem categorias. Então vamos lá. Então vamos primeiro aqui criar o nosso metodozinho public void given a valid gênero when calls create gênero should return a new gênero.

**[00:47]** Legal, então, este should return a new gênero, na verdade vamos mudar, should persist gênero, né, acho que é um pouco mais claro do que deveria acontecer. Vamos começar então criando aqui uma categoria, né, pra gente já fazer o teste persistindo um novo gênero já associado a categorias. Então vamos utilizar o category.newcategory e passar a categoria. Então, por exemplo, filmes, vamos sem descrição mesmo, ativo true. Então final var filmes igual a isso aqui. Legal, e a gente também já pode já persistir essa informação, né, então category gateway.create. A gente já deixa a categoria persistida aqui.

**[01:36]** Foi de bola. Agora vamos colocar, assim como todos os outros caras, expected name, vamos criar, né, então aqui, ação expected is active, true e expected categories, que vai ser uma lista, list.off, filmes.getid, bacana. Agora basicamente a gente vai criar um novo agregado, né, newgenre, passando o name, passando is active, final var agenre, legal.

**[02:25]** E aí no agenre a gente já vai adicionar, como é uma categoria só, a gente vai adicionar só ela aqui, adcategory. Foi de bola. Ou melhor, como a gente está trabalhando com a lista ali em cima, né, então a gente já pode chamar o adcategories, a gente já tem a lista de IDs também. Legal. Agora, a gente basicamente, né, vamos fazer o assert, que a gente sempre faz, assert equals zero igual a genre repository.count. Então a gente está verificando que só tem um e depois, que não tem nenhuma informação no banco e depois a gente vai verificar que tem uma informação persistida no banco. Legal. E aí agora sim a gente vai chamar generagate e create agenre, final var actual genre aqui.

**[03:15]** Foi de bola. Agora vem aquela sequência de assertions em cascata, né, então vamos lá. Assert equals expected name igual a actualgenre.name. Expected id igual a agenre.getid, actual.getid. Esses caras tem que bater também. Expected exactives.isactive. Expected categories.actual.getcategories. Foi de bola. E agora vem os referentes da data, né. Expected agenre.getcreatedat, actual.getcreatedat.

**[04:11]** Getupdatedat, getupdatedat, getdeletedat igual a o deletedat. Bacana. Ah, e assim também a gente pode verificar, por exemplo, o assert null, né, do nosso querido actual deletedat. Então verifica que é igual e verifica que garante que é nulo. Legal. Agora a gente vai fazer o assert com o que de fato foi persistido no banco, né, porque uma coisa é o assert aqui da resposta do nosso gateway, outra coisa é o assert do que de fato tá persistido no banco que a gente precisa fazer também. Então generarepository.findbyid.

**[04:57]** Esse cara aqui como a gente vai usar ele mais de uma vez, vamos colocar ele aqui. Agenre finalvar expectedid. A gente usa esse cara aqui. A gente vai usar esse cara aqui. .getvalue.get. Por que que eu vou usar o .get aqui, né, já expliquei, mas é basicamente esse cara deve estar persistido no banco, ele precisa estar. Se não tiver, que lance um null pointer exception ou null such element exception, que não vai ser diferente, o teste vai quebrar do mesmo jeito, então não faz diferença. Mas esse get a gente não usa na prática, né, no nosso código ponte verdadeiro.

**[05:45]** Finalvar persistedgenre. E a gente vai começar a fazer esses mesmos asserts aqui pro persistedgenre. O id é o getvalue. O id nem precisa ter, né, porque a gente já buscou por id, então não precisa ter. As categorias, é o seguinte, as categorias a gente vai converter esse cara pro valor real, pra comparar com o id de fato. Mas vamos fazer o seguinte então, vamos tirar esse size aqui, e vamos converter o que veio daqui para toCategoryId.

**[06:38]** Basicamente criou um métodozinho privado aqui, recebe um set, jpa, e a gente vai categories.string.map.eachCategoryId.fromEach.getId.getCategory.toList. Tô de bola. Podemos colocar essa lógica aqui dentro do nosso querido gnre.paint, né, porque se a gente for observar, ela tá duplicada aqui. Então vamos fazer isso, getCategoryId.

**[07:23]** Vamos passar ele mais pra baixo aqui, cadê, junto com o getCategories. A gente pode colocar ele aqui como um método público mesmo, então a gente usa tanto aqui quanto aqui. E a gente não precisa getCategoryIds. Legal, show de bola. Agora a gente pode rodar o nosso teste, ele vai falhar porque a gente não tem a implementação, e a gente pode fazer o segundo teste já, que é o que eu falei pra vocês, que é persistindo sem categoria, sem associação, pra garantir que também vai funcionar da mesma maneira. Eu posso persistir com associação e posso persistir sem associação.

**[08:12]** Então, given a value de gnre, without categories, when calls created, would persist gnre. Então a gente não tem isso aqui. Esse cara, ele é uma lista vazia de categoryId. A gente nem precisa chamar o add, né, porque a gente não vai usar pra nada. Beleza, vai estar persistido, vai estar igual e vai estar igual. Bacana, show de bola. Então, como a gente já sabe que nenhum desses testes está passando, eu vou até executar pra gente fazer todo o passozinho do TDD, mas a gente sabe que não está passando porque não tem a implementação. Espero que vocês tenham gostado. Na aula seguinte a gente vai de fato fazer a implementação.

**[08:59]** Vejo vocês lá.

---

← [Corrigindo alguns probleminhas e criando a implementação do gateway de genre](../m12-infrastructure-genres/f330-m12-a06-corrigindo-alguns-probleminhas-e-criando-a.md) · [Implementando o método create do gateway de genre](../m12-infrastructure-genres/f330-m12-a08-implementando-o-metodo-create-do-gateway-de-genre.md) →
