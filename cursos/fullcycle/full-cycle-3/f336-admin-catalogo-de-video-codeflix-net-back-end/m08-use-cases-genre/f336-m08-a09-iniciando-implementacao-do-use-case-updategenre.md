---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 9
titulo: "Iniciando implementação do use case UpdateGenre"
duracao: "13:35"
status: transcrita
conteudo_id: 8298
video_id: "4982d7c3-15bb-4859-8112-0b4927d11f09"
temas: []
---

# Iniciando implementação do use case UpdateGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Primeiro teste do use case UpdateGenre](../m08-use-cases-genre/f336-m08-a08-primeiro-teste-do-use-case-updategenre.md) · [Casos de exception do UpdateGenre](../m08-use-cases-genre/f336-m08-a10-casos-de-exception-do-updategenre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Na aula que a gente vai dar para o segmento aí, é o nosso User Case, né, Update Genre. Que a gente iniciou, a gente fez o teste dele na aula passada. O teste dele é esse carinha aqui. E a gente testes... Ah, na verdade aqui todos agora estão esperando. Mas o que a gente fez foi esse carinha aqui, o Update Genre. Esse carinha nem vai rodar, porque ele está com um erro aqui no Update Genre. Essa namespace nem existe ainda. Então, a gente vai trabalhar aí para implementar isso. Cara, vai iniciar a implementação. Beleza? Então, vamos lá no nosso application aqui mesmo, né. A gente vem aqui no User Cases, Genre. A gente vai criar uma nova caixinha aqui que vai ser o Update Genre.

**[00:50]** Add. Folder, né. Update Genre. Ok, nesse Update Genre aqui, eu vou iniciar criando o meu input, né, que vai ser uma classe. Update Genre Input. Update Genre Input. Esse carinha vai ser público. Public. Public. E conforme a gente falou, né, eu vou ter dois carinhas aqui que eu vou receber. Props. Primeiro é o nome, que vai ser um String. Name. Bom, o nome vai ser o mínimo que eu vou receber, né. E o segundo carinha vai ser um booleão, que vai ser o IsActive. IsActive. Porém, esse IsActive, ele vai ser opcional.

**[01:44]** Talvez eu possa não passar. Ele fica sendo nu. Ele vai ser, na verdade, nullable, né. Então, vamos criar aqui o nosso construtor para esse carinha. Generate Constructor. Name IsActive. Belezinha. IsActive aqui pode ser nu, inclusive o default dele vai ser nu. Beleza. Ok. Deixa eu só passar esses propriedades para cima. Vai ficar um pouquinho mais legível. Correto até então. E bom, esse carinha, como a gente vai usar o mediator, ele tem que ser um IRequest.

**[02:31]** IRequest do mediator. E ele vai retornar um GeneraModelOutput, né. GeneraModelOutput. Vai GeneraOutputModel. Vai GeneraModelOutput. Ok. Então, agora a gente vai criar a nossa interface aí. New Item. Ok. Interface. Genre. Vai ser IUpdateGenre. Ok. IUpdateGenre é a nossa interface. Belezinha. Vai ser pública. Deixa esse setup aqui. Ok. E aqui ele vai ardar do IRequestRender do mediator, do próprio mediator, né.

**[03:30]** Esse IRequestRender, a gente vai ter dois carinhas. O primeiro é o input, que vai ser o nosso UpdateGenreInput. E o segundo é o output, que vai ser o nosso GeneraModelOutput. Ok. Então, isso é a configuração da nossa interface. Não tem muito mais além disso, né. Apenas isso aí. Update, né. O mediator já implementa tudo o que a gente precisa. A interface dele é mais pra ficar mais expressivo aqui, né. Isso é a interface aí do UpdateGenre, né. E não um IRequestRender com input e output sempre. Assim fica um pouco mais legível e mais fácil. Então, vamos lá criar agora o nosso UpdateGenre, né. O nosso user case de fato.

**[04:18]** UpdateGenre. Esse UpdateGenre aqui, ele é a nossa implementação, né. Vai ser o nosso user case de fato. Então, ok. É uma classe mesmo. Vai ser public. Vamos tirar esse carinha daqui. Ok. E vamos. Ok. Então, public class UpdateGenre, né. Vamos falar aqui que ele vai implementar a IUpdateGenre. Ok. Então, ele já vai reclamar aqui. Vamos criar o... implementar a interface. Beleza. Até aqui. Vou só quebrar aqui pra ficar um pouco mais vertical aqui no nosso código. Belezinha.

**[05:03]** Tá aí tudo certo. Então, o que vamos precisar aqui vai ser do nosso construtor, né. Primeiramente, ele vai precisar aqui de três dependências. Então, eu vou pegar aqui o nosso UpdateGenre. Que são as três dependências que a gente já tem aqui. Só pra ganhar um pouquinho de tempo. Ok. Então, aqui. Esse aqui é o UpdateGenre agora. UpdateGenre. Vamos importar desses carinhas. Opa! Acho que eu fiz esse erro aqui. Ok. Bom, importamos as dependências, né. A gente já está usando aqui. Belezinha, então. As dependências estão aí. Tá tudo certinho aqui. E vamos para a nossa implementação.

**[05:50]** Como que a gente vai proceder, né. Eu preciso pegar, primeiramente, né. Eu preciso checar se existe. Então, eu preciso pegar aí o meu Genre. Vamos por aqui para Genre. Vai ser igual ao nosso GenreRepository.get E aqui eu vou passar o ID e o Cancellation Token. Vou só ter que falar que esse carinha é Asynchronous. Então, o ID eu tenho aqui no Request. Request. Ah! Minto, né. No Update a gente vai precisar passar o ID. Então, vamos lá. UpdateGenre. UpdateGenre.input. Acabei não colocando o ID aqui, né. A gente precisa avisar qual que é o.

**[06:38]** Vai ser um Bid.ID. Isso é extremamente necessário. Vai ser, inclusive, o primeiro aqui. Vai ser um Bid.ID. E lá no nosso teste a gente contemplou. Vamos só verificar aqui. Aprendi em um teste. Acho que eu acabei também não colocando, né. Aqui eu peguei o nome, etc. Porém, eu não passei o ID, né. Depois eu até verifiquei se ele chama com ID, mas eu não passei o ID. Vamos só colocar aqui, né, o ExampleGenre.id, que vai ser o nosso primeiro parâmetro aqui. ExampleGenre.id. Ok. Agora está com o ID aí também. Perfeito. Então, vamos voltar aqui. Agora a gente recebe o ID. Só precisa jogar o ID aqui. ID igual a ID. Ok. ID e Names são o mínimo que a gente manda, né.

**[07:29]** O Exactive é ok. Pode ser Nullable. E beleza. Vamos lá, então, para o nosso código novamente. Eu vou vir aqui no nosso Update Genre. Perdão, não o teste, né. O Update Genre, a implementação. Ok. Agora, então, vou dar uma Wait aqui para ele buscar. Também vou passar o Cancellation Token para esse cara. Cancellation Token. Ok. Request.id. Agora temos o ID aí, então. E bom, eu não preciso verificar se é Null, porque assim como a gente fez lá na categoria, né, se for Null ele já vai anunciar um Exception lá no nosso repositório mesmo. Então, nem preciso verificar. Beleza. E bom, o que eu vou fazer aqui, né, vou fazer um Genre.Update e eu vou estar atualizando apenas o nome. Vamos colocar o Name aqui, que veio do nosso Request.

**[08:23]** Request.Name. Ok. E eu vou também atualizar o nosso Exactive, né. Então, eu vou fazer If Input. Na de Request. If Request.IsActive. Diferente do que já está no nosso Genre. Genre.IsActive. E também, né, se não for Null, né. Se for Null, cai por terra essa validação aqui. Request.IsActive. IsNotNull. E, se não for Null e for diferente, né, aí eu vou entrar aqui.

**[09:15]** E bom, se é diferente, então, eu vou verificar. Se for, se o Exactive aqui for verdadeiro, é porque é para eu ativar. Então, é para eu ativar, né. Ele está reclamando aqui. Ah, na verdade, ele está reclamando porque ele pode ser Null. Na verdade, ele não poderia ser Null aqui, não. O canal aqui se converte Null to Null. Eu vou só transformar ele em um booleano normal, sem ser Null. Ok. Então, se ele veio ativo, né, e ele é diferente, é porque ele, pelo menos na minha entidade, estava inativo. Então, eu preciso ativar. Aí, eu vou fazer Genre.Activate. Caso contrário, é porque eu já estava ativo e eu acabei recebendo para desativar.

**[10:00]** Genre.Deactivate. Ok. Então, é isso aí que a gente vai fazer aqui, na verificação do nosso, do IsActive. Então, beleza. Ao final aqui, eu vou chamar o meu repositório. Vou dar um await aqui. E vai ser o GenreRepository.Update. Nesse Update, eu vou passar o nosso Genre mesmo. Genre. E o Cancellation Token. Ok. Na sequência também, eu vou dar um await para o nosso JointOfWork.Commit. Vou passar aqui o Cancellation Token também. Cancellation Token. Ok. Bom, tudo certo. Então, eu vou retornar. Então, vou dar um return. Aí, a gente tem ali o nosso GenreOutputModel.

**[10:56]** Só ver se ele já está aqui. GenreOutputModel. Será que ele não está pegando? Vamos só pegar aqui o nome certinho. GenreModelOutput. Ah, é a hora de invertir. GenreModelOutput. E aqui eu dou um from, que eu criei nos últimos efeitos que a gente fez. From Genre. E vai pegar o Genre que a gente passou aqui. Em PAD, esse carinha vai dar certo. Vamos ver no Update Genre. Opa! Boa! Nosso teste está passando, então. Ou seja, ele realmente conseguiu atualizar certinho. Beleza. Bom, eu vou rodar geral nos testes para a gente ver se está tudo certinho.

**[11:57]** Só para garantir. Enquanto ele roda aqui, a gente só dá uma revisada. Então, o que eu fiz? Eu peguei, busquei ali no repositório, dei um GET para trazer o Genre. E se ele não existir, vai acabar soltando um exception, mas daqui a pouco a gente vai fazer um teste referente a essa questão. Inclusive, a gente vai fazer mais testes e vai ter bastante evolução aqui. O próximo ponto que eu fiz ali foi verificar se realmente a gente passou um isActive ali, se foi diferente de novo. E esse isActive do input é diferente do isActive do meu agregado. Se for diferente, é porque eu tenho que mudar. Então, se o que eu passei é um true, isActive true, é porque eu preciso ativar. Se o que eu passei é um isActive falso, é porque eu preciso desativar.

**[12:48]** Então, fiz isso aqui. Continuo aqui, dou um update no meu repositório para atualizar na minha persistência. E dou um commit para, de fato, comitar toda essa atualização na persistência. E retorno o Genre alterado. E é isso que a gente fez. É isso que deu certo fazendo o teste. Belezinha, passando. Vamos ver aqui todos os testes passando. Todos os testes aqui deram bom. Então, tudo certinho aí. Bom, muito obrigado por estar comigo mais nessa aula. Na próxima aula, a gente continua para os próximos testes e implementações do nosso Update Genre. Tem bastante, ainda tem os IDs das categorias, depois tem a questão do exception de domínio. Tem bastante testes para a gente fazer aí, vai ser bem legal. E até a próxima aula, então. Beleza? Obrigadão. Abração. Até.

---

← [Primeiro teste do use case UpdateGenre](../m08-use-cases-genre/f336-m08-a08-primeiro-teste-do-use-case-updategenre.md) · [Casos de exception do UpdateGenre](../m08-use-cases-genre/f336-m08-a10-casos-de-exception-do-updategenre.md) →
