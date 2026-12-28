---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases cast members"
aula: 5
titulo: "TDD e usecase de listar o cast member pelo id"
duracao: "07:53"
status: transcrita
conteudo_id: 8067
video_id: "8857f80c-ef1a-4337-b423-cb3fae9bdf5b"
temas: []
---

# TDD e usecase de listar o cast member pelo id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases cast members](f338-m16-use-cases-cast-members.md)

← [Mais testes no usecase de criacão de castmember](../m16-use-cases-cast-members/f338-m16-a04-mais-testes-no-usecase-de-criacao-de-castmember.md) · [TDD e usecase de listar o cast member pelo id parte 2](../m16-use-cases-cast-members/f338-m16-a06-tdd-e-usecase-de-listar-o-cast-member-pelo-id.md) →

## Transcrição

**[00:00]** Então agora nós vamos fazer o nosso próximo user case, começando primeiramente, obviamente, pelos tests. A gente já fez aqui para o nosso inset, agora vamos fazer para o findById. Tomar um ctrl-j aqui, bash, vou criar esse novo ClashTest. PHP, item, make dos contos test, aqui vai ficar dentro de teste, vai ficar dentro de testes, unit, useCase, dentro de castMember, com o nome de, como a gente fez os outros, listCastMember, useCase, unit, teste, menos, menos, unit.

**[01:04]** Criou aqui o nosso teste novo, maravilha, vamos trabalhar nele então. Então, como de prática, a gente vem aqui e implementa o useCase. Criou, o nosso useCase vai se chamar listCastMember, useCase. Vamos definir um índice space para ele, vamos iniciar esse record, useCase, listCastMember, perfeito.

**[01:55]** Então, para parar de bairro aqui, vamos lá criar esse nosso Clash, que vai ficar aqui justamente dentro de, será que eu achei essa entidade? sourceCore, useCase, castMember, e eu vou criar o nosso novo Clash. Vou pegar o nome de space dessa outra, vou pegar o construtor já. O construtor é o mesmo, e esse que é o listCastMember, sempre no singular, cuidado com isso. O que eu uso aqui por enquanto é float, depois a gente trabalha neles, a gente vai utilizar o que por enquanto é float.

**[02:58]** Ali ficou errado o nome, cast, sobrou um R, o nome do arquivo é castMember. Agora sim. Aqui nós já vamos colocar o nosso repositor. Aqui eu já copiei desse aqui para adiantar, obviamente. Aqui, list. Importo o nosso marker, fecho ali embaixo. E eu passo o nosso demo.entidade, tem que marcar o repositor.

**[03:57]** E aqui eu passo no construtor do nosso listCastMember o repositor, perfeito? Importar essas classes aqui para não dar erro, importar essas classes. Nosso castMember é o repositor, castMember é o type, e tudo certo. Se eu rodo aqui, tem que passar. A falha aqui, vamos ver por que. Vou fazer esse teste, rodo de novo. Ó. Ent.castMember, aqui ó.

**[04:47]** Importar o nosso castMember, a nossa entidade, nomear ela certinha. Mas por enquanto eu nem preciso desse aqui, então deixa fora. E aqui a gente vai ter um método, agora para listar, que é o findById. Na verdade eu vou precisar sim, se eu dar um rotozinho aqui, eu vou precisar sim da entidade. Então, aqui a gente vai utilizar o findById, e eu vou garantir que chamou ela uma vez. Vou deixar isso com times, para ficar diferente. Eu vou garantir também que passou o ID correto. Qual ID quer, ou seja, qual entidade vai retornar para a gente.

**[05:34]** Então aqui, deixa eu gerar um ID. Eu só renomeio também antes disso, o castMember aqui ó, para castEntity, castMember. castMember. Vou gerar o nosso ID. E aqui eu gero um ID de for. Beleza. Então na hora de a gente marcar a nossa entidade aqui, eu vou passar também, ele espera um tipo ID.

**[06:26]** Vou marcar ela aqui direitinha. Então o primeiro parâmetro é o name, o segundo é o castMember, o terceiro é o new, o ID, que é o objeto de valor. Passando aqui o ID, perfeito. Então marquei minha entidade, com o nome, com o tipo, a gente implementou o ID, o createAt, perfeito. Marquei o nosso repositório, falei que vou chamar ela mais uma vez, o findById, e quando eu chamar o nosso findById, eu quero que passe, eu estou garantindo que realmente está passando o ID, é importante para garantir que está passando esse parâmetro, e ele retorna a nossa entidade. Se eu rodar, obviamente vai falhar, porque esse cara aqui não foi chamado.

**[07:18]** Então o que eu já vou fazer aqui. Fala que tem que ter um methodsEquals, lá não tem ainda. Vamos com o nosso methodsEquals. Aqui já não dá erro mais, porque agora tem um methodsEquals. Mais um methodsEquals, a gente tem o nosso DTO de entrada e saída, e eu vou pausar aqui, e na próxima aula a gente cria os nossos DTOs, com testes e tudo mais. Então, bora para a próxima aula.

---

← [Mais testes no usecase de criacão de castmember](../m16-use-cases-cast-members/f338-m16-a04-mais-testes-no-usecase-de-criacao-de-castmember.md) · [TDD e usecase de listar o cast member pelo id parte 2](../m16-use-cases-cast-members/f338-m16-a06-tdd-e-usecase-de-listar-o-cast-member-pelo-id.md) →
