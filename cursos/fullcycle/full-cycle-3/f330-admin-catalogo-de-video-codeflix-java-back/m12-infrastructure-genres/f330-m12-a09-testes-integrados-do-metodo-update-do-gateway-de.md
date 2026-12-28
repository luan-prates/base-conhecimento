---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 9
titulo: "Testes integrados do método update do gateway de genre"
duracao: "09:50"
status: transcrita
conteudo_id: 8796
video_id: "33478aab-2389-4592-876d-f07bde775e1f"
temas: []
---

# Testes integrados do método update do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Implementando o método create do gateway de genre](../m12-infrastructure-genres/f330-m12-a08-implementando-o-metodo-create-do-gateway-de-genre.md) · [Implementando o método update do gateway de genre](../m12-infrastructure-genres/f330-m12-a10-implementando-o-metodo-update-do-gateway-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o teste, o TBD, o teste unitário, ou melhor, o teste integrado do nosso update de Genra. Então, vamos lá, vamos abrir o nosso Genra MySQL Gateway Test. Aqui a gente vai criar dois testezinhos dessa vez, que é um teste alterando o nome para um nome correto, incluindo categoria, alterando um outro nome para um nome correto, criando com o nome varga, alterando o nome correto e removendo categorias. E também, depois vamos fazer o teste do update para ativo e nativo. Então, vamos lá. Vamos primeiro fazer o seguinte, vamos copiar esse de cima aqui, melhor, vamos copiar o... ah não, esse aqui sem categoria mesmo, a gente vai alterar ele incluindo categoria. Então, given a valid Genra without categories when calls update Genra with categories should persist Genra.

**[01:15]** Legal. Então, a gente tem aqui, expected name ação, expected isActiveTrue, e a gente vai colocar aqui um nome inválido, um nome qualquer que vai ser, sei lá, ACK, vou deixar ACK como se fosse um typo. E o isActiveTrue, ok, a gente mantém assim mesmo. O categories a gente vai criar, então vamos pegar lá em cima e vamos persistir umas categorias para a gente utilizar no relacionamento deles aqui. Então, vamos persistir aqui duas categorias, o filmes e os séries. Legal. E aí a gente vai criar ele aqui no nosso Genra sem categoria algum, então aqui a gente até pode fazer já uns Asserts, vamos verificar aqui, ActualGenraCreate, na verdade é o seguinte, a gente vai persistir aqui, então GenraRepository.save Genra.pa.init.fromAGenra FinalVar. Na verdade a gente nem precisa checar aqui, a gente só persiste essa informação mesmo. Depois que ela tiver persistida, a gente até pode usar o Save and Flush, para ele já persistir de fato. Aí aqui a gente vai verificar, então, vamos verificar que de fato o nome é AC, que é um nome inválido para o nosso Genra, GetName, e que de fato

**[03:04]** a quantidade de categories é 0. Legal, então a gente persistiu esse cara aí, show de bola. Agora a gente vai chamar o Update, passando o novo Genra.withAGenra, e setando, aqui a gente vai até chamar o método Update dele mesmo, deixa eu copiar isso aqui, vamos passar aqui embaixo, a gente vai passar o ExpectedName, o nome correto, o ExpectedExecutive e o ExpectedCategories. Então agora sim, a gente vai atualizar com todas as informações, a gente até pode já passar direto aqui para o Update, não tem problema, vamos passar ele aqui direto.

**[03:58]** O que é que o ActualGenra é o cara já persistido e atualizado. Então a gente vai verificar o ID, vai ser o mesmo, o nome, que é o ExpectedName aqui, beleza, e ele era AC antes, então o nome, as categorias, que agora está com as categorias aqui da lista e não mais categorias vazias, e a gente vai verificar o seguinte também, a Genra.getUpdatedAt is before o ActualGenra.updatedAt, assert true aqui, para a gente garantir que realmente a data de alteração alterou, então ela ficou agora posterior a data, beleza, e assert equals, ok, ficou de bola, esse cara aqui a gente nem precisa mais ter. Depois que a gente busca informação no banco, a gente vai fazer a mesma coisa, então vamos ver, assert true aqui, do UpdatedAt, do PersistedGenra, é posterior ao que a gente criou do agregado no começo, e esse cara, pode deixar esse cacho aqui mesmo, esse cara é importante, e ficou de bola, a gente está verificando as categorias aí disso também, se são pertinentes com o que a gente mandou alterar, bacana. Vamos criar agora aqui o próximo teste, o próximo teste aqui, given a valid Genra with categories, when calls UpdatedGenra in categories

**[05:42]** should PersistedGenra. Então, a gente vai criar já com as categorias, opa, peraí que faltou aqui o seguinte, ExpectedCategories, faltou a gente incluir aqui os IDs, então Filmes.getID e Séries.getID, legal. Agora aqui embaixo é o contrário, aqui embaixo a gente espera que ele esteja vazio, aqui no gênero a gente vai adicionar as categorias, então Filmes.getID e Séries.getID, vamos adicionar aqui no agregado o estado atual, para persistir já com esses caras, a gente vai esperar que ele tenha duas categorias aqui, e depois a gente vai fazer o assert com o ExpectedCategories, que no caso é uma lista vazia, show de bola, diferente daqui de cima que a gente agora setou, ExpectedCategories aqui, bacana, show de bola. Agora vamos fazer o último teste, que é o teste inativando a nossa categoria, então ela vai criar como ativa e vai inativar. Even if it is general, inactive, when caused to update general, activating should persist general. Ok, então por hora, só para não confundir, não vamos ter relacionamento algum, ele vai ser uma lista vazia e vai

**[07:26]** esperar uma lista vazia, o nome também, vamos trabalhar aqui com o ExpectedName mesmo, real, e ele vai persistir como falso. Show de bola, então aqui vai ter zero, vamos persistir, aqui o nome vamos apagar, assert equals false pro isActive, então a gente vai verificar que ele é ativo, na verdade a gente pode usar o assert false direto, vamos alterar para ativo true, ah, vamos verificar aqui também, é o seguinte, assert not null, o deleted at, que é aqui embaixo, a gente vai verificar, assert equals, aqui não pode ser mais equals, agora aqui é o assert null, at deleted at, porque a gente está passando do que está inativo para ativo, então ele era not null, ele tinha um deleted at, e o isActive era falso, e ele foi o isActive para true e foi, e moveu para null o nosso querido deleted at, aqui também verificando o deleted at do persisted, verificando o isActive aqui, beleza, bacana, show de bola, a mesma coisa a gente pode fazer para quando ele nasce como true e a gente muda para falso, given a valid genera active when update inactivating should persist genera, então ele vai ser falso

**[09:10]** e ele vai começar como true aqui, assert true, assert null, e aí depois é assert not null aqui, e assert not null aqui, show de bola, vamos executar aqui o nosso teste, esses últimos de update vão quebrar, e beleza, e aí a gente, when calls update quebrou, update, update, update, beleza, na próxima aula a gente vai implementar de fato o método update e verificar se tudo está passando como deveria, é isso desde vocês na próxima aula.

---

← [Implementando o método create do gateway de genre](../m12-infrastructure-genres/f330-m12-a08-implementando-o-metodo-create-do-gateway-de-genre.md) · [Implementando o método update do gateway de genre](../m12-infrastructure-genres/f330-m12-a10-implementando-o-metodo-update-do-gateway-de-genre.md) →
