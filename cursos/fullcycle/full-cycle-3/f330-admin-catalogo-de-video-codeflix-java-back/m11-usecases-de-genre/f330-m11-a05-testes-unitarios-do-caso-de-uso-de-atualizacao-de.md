---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 5
titulo: "Testes unitários do caso de uso de atualização de genre"
duracao: "10:01"
status: transcrita
conteudo_id: 8704
video_id: "3ba0cd4c-ed87-4525-9e9e-b6ff1a6d9e93"
temas: []
---

# Testes unitários do caso de uso de atualização de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Cobrindo com demais cenários de teste o caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Implementando o caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a06-implementando-o-caso-de-uso-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai começar com os testes unitários, o TDD, do método de update de Genera. Bom, vamos lá. Vamos começar aqui, então, abrindo o nosso project, vamos aqui para o teste. A gente até já tinha criado uma pastinha aqui. A gente andou trabalhando recentemente aqui na nossa funcionalidade de Create Genera, e agora a gente vai trabalhar na de Update Genera, então. Update Genera Use Case. Deixa eu colapsar aqui para a gente focar no centro. Então, Extends with Moquito Extension. Bacana. E como a gente não tem nenhuma classe pronta ainda, a gente vai criar tudo na próxima aula, porque a gente está começando com o TDD, o nosso build vai quebrar, vai ficar um monte de vermelhinho, a gente já sabe muito bem desse processo. Então, vamos lá.

**[01:04]** Private Default Update Genera Use Case. Então, esse é o Use Case Target que a gente vai testar e vai ter o Inject Mox nele. A gente vai precisar também do Category Gateway, para a gente fazer as variações das categorias, e vamos precisar do Genera Gateway, que é o nosso Gateway final aqui do nosso agregado. Bacana. Então, vamos começar aqui. Testezinho feliz. Então, arroba teste, public void. Beleza. Então, qual vai ser o nosso testezinho feliz? Given a valid command when calls update genera should return genera id, que no caso vai ser updated. Então, a gente vai ter o nosso gênero atualizado.

**[02:13]** Beleza. Assim como nos outros, vamos utilizar BDD. Então, given, when, then, apenas para separar muito bem aqui as fases do nosso teste. E vamos começar. Então, final var expected name igual a ação, o nome que a gente vai colocar depois de editar. Então, ação, final var is active, true, e final var expected categories igual a lista vazia de categoria. Vou colocar aqui, category id.

**[03:02]** Bacana. Como isso aqui é uma atualização, a gente precisa ter o nosso gênero criado. Então, vamos criá-lo aqui com uma informação errada, com um type. Vamos colocar acão e ativo true aqui também. Final var e genera. Show de bola. Agora, o que a gente pode fazer? Vamos pegar esse cara e vamos pegar o id dele. A gente vai usar actual id aqui. Ou melhor, expected id. Esse id a gente vai usar mais pra frente. Até pode quebrar uma linha aqui pra não deixar o gênero separado.

**[03:50]** E agora vem a parte dos nossos comandos. Então, update, genera, command, with, expected id, expected name, e aqui o id é a string. Então, é getValue. Expected is active e expected categories. Então, agora a gente tem tudo aqui. A gente até pode quebrar as linhas aqui pra vocês enxergarem melhor. Beleza. E final var e command. Show de bola. Agora, o que a gente vai fazer? Bom, vamos ter que mocar os gateways, assim como fizemos para o caso de criação. Então, moquito.when categoryGateway.existsById recebendo aqui um n.

**[04:50]** Deixa eu colocar como static import when pra ficar fácil de importar o n também. Beleza. Then, return expectedCategories. Show de bola. E agora, na verdade é o seguinte, como é uma lista vazia, esse cara nem faz sentido a gente mocar. A gente não vai estar usando. Então, vamos mocar só o do gênero. gênero.findById. Then, return optional.of a genre. Então, quando vier no findById a gente vai retornar esse cara. Beleza.

**[05:39]** Agora, a gente vai mocar também o nosso querido save, ou melhor, update. Então, return first arg. E aí, quando for o update. Show de bola. Agora sim, a gente vai chamar. Agora vem o when. Então, a gente chama useCase.execute passando o comando e actualOutput. Ele vai gerar um output aqui pra gente. Legal. Agora a gente começa com os nossos assertions. Então, assertNotNull, actualOutput.

**[06:28]** Agora a gente pode usar, diferente do notNull, a gente pode usar equals. Então, expectedId igual a expectedId.value, actualOutput.value, ou id. Legal. E o restante. Então, agora vamos partir para as verificações do Moquito. Então, genre.gatory.times1.findById e que expectedId. Então, beleza. Verificamos esse carinha aqui. Agora, a gente vai verificar times1 também, o update.

**[07:15]** Só que a gente vai usar o nosso querido arg.dat e aUpdatedGenera aqui. Então, quebrando uma linhazinha, a gente vai começar a colocar aqui as validações. Então, o que a gente vai pôr de validação? object.equals expectedId e aUpdatedGenera.getId. Então, garantir que é o mesmo cara que a gente está atualizando. ee object.equals name igual a getName. Legal. expectedCategories igual a getCategories. ee também expectedIsActive igual a isActive.

**[08:09]** Foi de bola. Vamos lá. Agora, ee equals também. Por que equals? Porque a gente vai fazer o seguinte. A gente vai devolver uma cópia desse cara. Então, a gente vai poder utilizar esse genre para verificar o createdAt. Então, aGenera.createdAt vai ser igual ao aGenera.createdAt aqui. Porque o createdAt não muda na atualização. Agora, vamos colocar aqui. aGenera.getUpdatedAt is before aUpdatedGenera.updatedAt Porque a gente atualizou a informação.

**[09:12]** Então, o updatedAt atual, que foi de quando a gente criou, tem que ser anterior ao novo. E agora, a gente vai colocar aqui o último, que é o object.null aUpdatedGenera.getDeletedAt Então, esse cara vai ser nulo porque a gente passou ainda o ativo true. Então, não tem porque ele ser diferente de nulo. Beleza, seguindo o praxe. Vamos rodar. Ele vai quebrar. E aí, na próxima aula, a gente vem fazendo toda a implementação da atualização do nosso genre. Espero que vocês tenham gostado.

**[09:57]** Vejo vocês na próxima aula.

---

← [Cobrindo com demais cenários de teste o caso de uso de criação de genre](../m11-usecases-de-genre/f330-m11-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Implementando o caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a06-implementando-o-caso-de-uso-de-atualizacao-de.md) →
