---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração usecases categorias"
aula: 5
titulo: "Testes integrados do caso de uso de atualização de categoria"
duracao: "10:04"
status: transcrita
conteudo_id: 8476
video_id: "51b403e2-356d-48e0-9ea2-803f513781aa"
temas: []
---

# Testes integrados do caso de uso de atualização de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração usecases categorias](f330-m07-testes-integracao-usecases-categorias.md)

← [Testes integrados do caso de uso de delete de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a04-testes-integrados-do-caso-de-uso-de-delete-de.md) · [Testes integrados do caso de uso de listagem de categorias](../m07-testes-integracao-usecases-categorias/f330-m07-a06-testes-integrados-do-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai testar o caso de uso de atualização de categoria, o Update Category Use Case. Então, assim como os outros, a gente vai fazer da mesma maneira. Deixa eu até fechar aqui o Create, o Delete, o Retrieve. A gente vai focar no Update. Vamos até o Update Category Use Case Test. A gente vai ir até lá o topo. Vou copiar o nome aqui do caso de uso. Vamos na Integration Test. Isso aqui você já tem de cabeça. Private Update, o caso de uso que a gente quer testar. Private Category Repository.

**[00:46]** Então, isso aqui é a dependência do suporte. E o Category Gateway é para a gente fazer algumas brincadeiras com o Mox do Moquito. Auto Irid, e aqui é Auto Irid também. Bom, assim como os demais, a melhor maneira de a gente fazer esse teste de redundância integrada é copiar o real aqui. Então, vamos copiar o primeiro teste. Vou colar. Deixa eu colapsar o menu lateral aqui para vocês enxergarem melhor. E, pera aí, antes de colapsar, a gente vai copiar aquele metodozinho helper para cá também. Show de bola. Então, temos o nosso savezinho aqui. Então, give a valid command when calls Update Category should return Category ID.

**[01:39]** Ok, então aqui a gente tem a categoria. Então, eu vou dar um persist aqui na nossa categoria. Então, agora a gente salvou. Lá está no banco. Expected name, pá pá pá. Aqui gerou um comando. Esses mocs a gente não precisa mais. Vamos simplesmente deletar. A gente vai fazer agora um assert. Vamos usar assert="1", CategoryRepositoryCount. Então, a gente está verificando. CategoryRepositoryCount. Verificando que tem um cara no banco para a gente alterar. Vamos passar o comando aqui. Vamos fazer a atualização. E agora, esses últimos caras a gente também não vai precisar.

**[02:26]** O que a gente vai pôr aqui? Vamos lá no Get. Retrieve Get. A gente vai precisar desse carinha aqui. É ir até o banco passando o ID. Ou melhor, desses assertions aqui. Vamos colar aqui. É até melhor a gente pegar do Create, inclusive. No Create vai ter mais aqui. Beleza, show de bola. Vamos copiar isso aqui, que no Create ele vai até o banco para verificar se foi criado, com que valores foi criado. Então, é esse cara que a gente precisa. Fechar. Então, aqui. Vamos até o banco passando o ID do output. A gente até pode passar esse ID aqui. A category. Esse aqui, expectedId. Vamos passar esse cara. Ir até o banco e pegar por ID. Recuperamos. A gente faz os asserts.

**[03:21]** Agora, os asserts a gente pode modificar. Então, a gente quer fazer um assert equals do actual com o aCategory.getCreatedAt, que é o que a gente persistiu, com o que a gente mandou atualizar e buscamos do banco. Então, o createdAt tem que ser o mesmo. Agora, a gente vai usar o assertTrue para garantir que o que a gente persistiu anteriormente, isBefore, é antes do que a gente acabou de pegar. Ou seja, a gente atualizou e o campo updatedAt também tem que ser atualizado. Então, getUpdatedAt. E o deletedAt continua assertNull, no caso. Ele vai estar nulo aqui para a gente. Beleza. Então, vamos rodar o nosso teste.

**[04:11]** Enquanto ele está rodando o teste, passou. Vamos para o próximo. Vamos copiar e já vou aproveitar para colapsar ele, deixar ele reduzido para facilitar. Vamos passar o segundo para cá. Vamos ver. Given a invalid name, when calls update, then should return domain exception. Ok. Então, findById, a gente não precisa mocar mais. O que a gente vai fazer é simplesmente chamar o save aqui.

**[04:57]** Então, saveACategory. Vamos salvar. Igual no outro, que é bem aqui em cima. Ok, salvou. Chamou, ele vai retornar o erro e a gente tem depois até o verify aqui, falando que não chegou a chamar o gate no método update. Podemos deixar, não tem problema. Antes, ou melhor, vamos deixar rodando o teste e a gente já vai lá e já vai preparando o próximo. Então, o teste está rodando aqui embaixo. Vamos agora para o terceiro teste. O teste já passou aqui. Vamos para o terceiro teste. Colar. Vamos ver. Então, aqui a gente já sabe que precisa dar um save no aCategory. Ok. Esse mock não precisamos mais e tampouco deste. Esse teste é given a valid inactivate command, então a gente vai inativar uma categoria que está persistida como true. Então, é interessante. Assert no, delete the, beleza. Então, a gente está verificando que está true.

**[06:05]** Beleza. Esse findByEdge aqui a gente não precisa dele e nem esse cara a gente precisa dele. Vamos copiar o do primeiro aqui. Esse cara. Vamos colar aqui embaixo. E aí a gente vai ajustar aqui então. Vamos verificar para esse cara aqui assert not null. Por quê? Porque a gente inativou a nossa categoria. Então, vamos rodar o teste. Beleza. Enquanto roda o teste, a gente já pode ir para o próximo.

**[07:05]** Ok. Então, vamos dar um save aqui no aCategory. A gente não precisa mais deste mock. Deste aqui a gente vai precisar. Só que a gente vai precisar, como a gente já aprendeu, fazer ele da maneira invertida. do throw, when, category, gated, update, any. Update com qualquer parâmetro ele vai lançar a exceção. Beleza. E aí, aqui a gente está fazendo um verify. Nesse caso, o que a gente pode fazer? A gente pode também colocar esse cara para verificar que a informação não foi alterada.

**[07:50]** Então, a gente verifica que o que estava na categoria permaneceu persistido no banco daquele carro. Ou seja, a gente está garantindo que a informação que está no banco foi a informação que a gente previamente persistiu aqui do aCategory e que nada mudou. Afinal, houve uma exceção.

**[08:39]** Vamos deixar ele executando esse teste e ir para o último. Opa. Copiar direitinho aqui. Beleza. O teste passou. Está vendo? O teste passou aqui embaixo. E agora vamos colar esse último carinha aqui. Ok. Então, nesse caso, eu nem vou persistir nada no banco. Só vou apagar esse mock e a gente não vai precisar. Esses verifies a gente nem precisa e esse loopdate também nem precisa. Aí sim ele é meio inútil. Então, vamos rodar o teste. Garantir que ele está passando também e que ele retornou esse Not Found Show de bola.

**[09:32]** Então, todos os testes estão passando. Vamos abrir aqui o Gradle dentro de Tasks. Verification. Rodar todos os testes da aplicação para garantir que tudo está passando. Beleza. Já passou 31, 47, 50, 61 testes passaram corretamente. Show de bola. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de delete de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a04-testes-integrados-do-caso-de-uso-de-delete-de.md) · [Testes integrados do caso de uso de listagem de categorias](../m07-testes-integracao-usecases-categorias/f330-m07-a06-testes-integrados-do-caso-de-uso-de-listagem-de.md) →
