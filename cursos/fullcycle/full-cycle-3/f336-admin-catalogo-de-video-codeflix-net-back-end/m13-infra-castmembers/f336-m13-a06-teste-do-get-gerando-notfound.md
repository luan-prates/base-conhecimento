---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 6
titulo: "Teste do Get gerando NotFound"
duracao: "06:16"
status: transcrita
conteudo_id: 8906
video_id: "f9ff5b25-08b9-454a-b66c-9699ecfe30ba"
temas: []
---

# Teste do Get gerando NotFound

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Implementando o Get](../m13-infra-castmembers/f336-m13-a05-implementando-o-get.md) · [Teste do Delete](../m13-infra-castmembers/f336-m13-a07-teste-do-delete.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais um aula. Nesta aula aqui a gente vai partir para o próximo teste, referente ainda ao GET, que é que o GET tem que soltar uma exception se ele não encontrar nada. Então, eu vou duplicar este teste que a gente já fez ali, o último teste que a gente fez, e vou GET throws when not found. When not found. Quando não é encontrado, throws, já é uma exception. Então, ok, a gente pode continuar usando o que a gente havia feito. Vamos só fazer algumas alterações, porque, bom, eu não preciso inserir mais nada. Eu preciso apenas de um GID aleatório, então eu vou pôr random GID aqui. E aqui eu vou colocar o nosso GID ponto.

**[00:48]** Deixa eu só importar aqui o system. E aí eu dou o create, na verdade new GID, né? Ok, aí ele vai criar um new GID aí para a gente. Bom, este arrange context, a gente já não vai precisar mais, nem inserir os dados. A gente vai precisar de um repositório, e aqui eu coloco falso para ele criar um novo zerado. Ok, e ali embaixo, na hora de dar o GET, eu passo um random GID aqui. E aí este cara a gente já nem precisa, porque a gente quer que ele dê uma exception, ok? Então aqui o que eu farei, vai ser jogar este cara para uma action, então eu venho aqui. var action igual a...

**[01:42]** Vou arriscar aqui. Vou dar este cara para o async. Ao reach, get repository, get random GID, ok. E aqui eu faço action ponto choose, choose async, ok. E aqui eu vou falar qual o tipo de exception que eu espero. Not found exception, para o lado da nossa application. Not found exception da application, beleza, trouxemos ela aqui. Então eu dou aqui, with message, qual a mensagem que eu quero nesta exception? Eu quero que ela fale, o...

**[02:31]** Cache member ID tal, que aqui eu posso colocar este cara aqui. Cache member, aquele random GID, random GID. Not found, não foi encontrado. Ok, e este carinha ele é async, então eu dou um await aqui. E boa, tudo certinho então, aparentemente tudo ok. Se eu vier aqui rodar, vamos lá. Se eu vier aqui e roda, ele não vai passar porque ele não está retornando nulo, ele está retornando... Minto, na verdade ele não está na exception, está de fato retornando nulo. Então ele vai acabar aqui, vai dar errado aqui, vamos lá.

**[03:17]** E ok, realmente quebrou né. Ele fala aqui, poxa, eu esperava uma exception né, mas nenhuma exception foi jogada. Então agora vamos voltar a nossa implementação e vamos aqui fazer ele retornar uma exception. Então este carinha aqui eu vou jogar para um retorno né, eu vou chamar de cache member mesmo. Cache member, igual. E aí aqui, este carinha ele vai ser async, então eu posso dar o await, ok. E aqui eu vou dar o nosso not found exception, lá da application, acho que aqui também não tem, vamos trazer da application, beleza. E ele tem um throw, throw if null. E aí neste throw if null, a gente passa dois carinhas aqui. Primeiro o objeto e o segundo a mensagem.

**[04:03]** Então o objeto vai ser o nosso cache member que a gente quer verificar. E a mensagem, caso ele não encontre, vai ser cache member, id tal, e aqui a gente coloca o id, que é o id que eu busquei. Not found, not found, ok. Belezinha, aqui deixa eu só ver o que ele está reclamando neste cara. Ah, é verdade, eu acabei async aqui. Bom, perfeito então. E aí passando aqui, não dando exception, eu vou aqui return o nosso cache member, cache member. Beleza. Vamos ver aqui só o que ele está reclamando, né.

**[04:48]** Maybe null, aqui eu posso dar uma exclamação porque eu tenho certeza que não vai ser null, por quê? Eu acabei de verificar aqui, se for null vai jogar exception. Vamos rodar este cara? Na verdade vamos rodar todos aqui, só para ver se está tudo ok. Na verdade com o repositório até então, de manejador geral. Vamos lá, está subindo a memória. E, foi. Nosso get, como está funcionando? Ah, o get true e not found deu um erro, vamos ver. Ele esperava que fosse cache member, id tal, not found ponto, mais cache member, id tal, not found ponto, dos not. Não bateu, não deu match. E o que não deu match? Not found, cache member, cache member.

**[05:35]** Ah, eu acabei colocando not be found here. Vamos ver daqui? É aqui, acabei colocando um typo, aí realmente complica um pouco o teste passar. Mas vamos rodar novamente para ver? Vamos lá. Isso aí, e bom, passamos. Então a gente fechou o get, o get era isso. Ele traga o item que a gente selecionou ali, que a gente buscou. Ou se não tiver, ele joga o not found exception para cima. E perfeito, fechamos então os testes do nosso get e do nosso insert. Muito obrigado por estar comigo mais uma aula e até a próxima. Valeu!

---

← [Implementando o Get](../m13-infra-castmembers/f336-m13-a05-implementando-o-get.md) · [Teste do Delete](../m13-infra-castmembers/f336-m13-a07-teste-do-delete.md) →
