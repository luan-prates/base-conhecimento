---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 24
titulo: "Implementando o GetListByIds do GenreRepository"
duracao: "13:50"
status: transcrita
conteudo_id: 10361
video_id: "a8a4a4ed-406e-46e3-b6ea-ede1fb4a0183"
temas: []
---

# Implementando o GetListByIds do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando o get com os relacionamentos](../m17-videos-repository/f336-m17-a23-implementando-o-get-com-os-relacionamentos.md) · [Implementando o GetListByIds no GenreRepository](../m17-videos-repository/f336-m17-a25-implementando-o-getlistbyids-no-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai dar prosseguimento, na última aula a gente fechou ali a parte do GAT, lá no nosso vídeo repositório, e nessa aula a gente vai dar prosseguimento. Porém, a gente ainda não vai pra listagem, né? Eu sei que ali no final eu falei que o próximo passo é a listagem, e de fato, ali no repositório de vídeo, o próximo passo é a listagem. Mas, nos nossos use cases ali, né, do vídeo, a gente acabou precisando de alguns carinhas dos outros repositórios também. Então, eu acho que é uma boa hora da gente implementar esses outros carinhas. Por exemplo, se a gente vem aqui e pega o repositório do Gemr, por exemplo, a gente precisa implementar dois carinhas novos, né? Lembram que pra fazer os acionamentos, pra verificar, né, ali ao editar ou ao acionar, a gente tem que verificar o getIDs, listByIds, pegar os IDs, né, e também getListByIds, pra pegar os caras referentes àqueles IDs, né.

**[00:54]** Então, a gente vai ter que implementar esses dois carinhas aí. Então, nessa aula, vamos começar com o nosso getIDs, listByIds, ok? O que que ele faz? Eu vou passar alguns IDs aqui, e ele tem que me retornar, né, uma lista dos IDs, apenas IDs, né, que derem match, né. Ou seja, se eu tenho, se eu passo três, né, na verdade, se eu tenho ali cinco itens e passo três IDs, ele tem que me retornar os três IDs que derem match, né. Se eu passo um ID que não tem, de fato, ele vai me retornar só dois, e é isso que eu espero mesmo, é isso que a gente vai testar, beleza? Então, vou pegar esse cara aqui, vamos lá escrever um teste pra ele, vamos lá no teste do nosso carinha. Na verdade, acho que o zoom tá ok, né, pra vocês. Vamos lá nos testes de integração.

**[01:41]** Lá no repositório, aí a gente tem o nosso general repository. E aqui, né, a gente já havia colocado esses testes aqui antes do teste, mas, na verdade, perdão, né, colocaram esses métodos antes do teste, mas só pra gente não ficar bloqueado lá, né, quando a gente tava desenvolvendo ali os use cases. Mas, de fato, eles estão aqui not implementados, então, não tem importância. Agora a gente vai, de fato, implementar. Então, vamos lá. General repository testes. Vamos lá. Vamos ver se não tem nada sobrando aqui. Não tem, belezinha. Então, lá embaixo, eu vou criar esse cara. Tchã-tchã-tchã. E beleza. Esse aqui. Get ideas, wish by ideas, né, vai ser um cara. Bom, vai ser test, né, a gente pode colocar qualquer coisa.

**[02:29]** Public test. Ah, e aí o nosso carinha. Esse cara vai ser um sect. Vai ser um sect. Bom, na verdade, pode ser um theory, né, mas já já a gente dá uma analisada melhor. Vamos pegar aqui. Esse carinha aqui. Mais uma vez vai ser um sect, então. E aí o nome vai ser esse, get ideas by ideas. Na verdade, get ideas wish by ideas, né.

**[03:15]** E aqui, vamos lá, então. Esse carinha aqui a gente vai precisar primeiramente, né, inserir alguns caras no nosso banco de dados. E eu acho que a gente pode acabar usando esse carinha aqui. A gente acabou criando uns carinhas aqui, não foi? Vamos ver aqui. Get example list genres. Ele vai pegar, criar alguns ali pra gente, então beleza. Vou pegar esse cara. É, vai ser até aqui. Dá pra gente igual, já adiciona. Pega o repositório. Até aqui vai ser bem bem parecido. Então vamos continuar com esse carinha aqui. Então, belezinha, né. Criei o meu dbContext.

**[04:00]** Posso dar ele como um var aqui, né, só pra diminuir um pouquinho a verbosidade. Ok, meu dbContext ali. Na verdade eu vou pôr arrange dbContext, né. Arrange dbContext. Ok. Arrange dbContext. Aí eu criei uma lista de exemplos, né, de genres. Aqui na verdade é async, né. E aí eu vou lá e adiciono essa lista aqui. E dá um Save Changes. Ok. Repositório, beleza. Criei o repositório, porém agora não vai ser com a range, né. Eu vou criar um segundo cara. Vai ser o act, dbContext mantendo ali.

**[04:48]** E aí esse cara vai ser com o act. Belezinha. E aí, quantos eu criei aqui? Eu criei 10, né, eu passei 10 pra ele criar 10. Vamos só confirmar ali. Count, né, passei 10. Na verdade eu teria deixado depois, mas beleza. A gente criou os 10 e vai pegar os 10 ali e inserir. E aí o que a gente vai fazer? A gente vai pegar, na verdade, 3 caras aqui, né. A gente vai pegar 3 e tentar chamar passando esses 3 IDs. E aí a gente vê como que ele vai retornar. Beleza? Então vamos lá. Aqui no repositório. Então ali no nosso act vai ser, na verdade, var IDs. Na verdade é result ou response.

**[05:35]** Result mesmo. Var result igual a. E aí a gente pega ali o nosso repositório. Opa, até o que ele havia dado ali? Await repository. Acho que ele acertou aqui. Só que aí também a gente vai acabar pegando aqui os IDs, né. Var IDs to get. Esses IDs to get vão ser, na verdade, a gente vai pegar somente 2 aqui desse carro aí. A gente criou 10, a gente vai pegar 2, né. Vou pegar aqui. Example list. Vou pegar, na verdade, da Mac New. List int. Beleza. E aí eu vou pegar somente o 0 e 1. Não sei qual foi o critério que ele usou aqui, mas ele deu uma alternada, né. Eu vou pegar somente o 0 e 1.

**[06:22]** Opa, não. Não é int, não. Na verdade aqui é o nosso git. Belezinha. Então ele alternou, né. Ele alternou, né. Os 0 e 1 são os que eu vou pegar. A gente poderia pegar lá para o meio também, daria na mesma, só para ficar diferente. Então vamos pegar ali para o meio. Pouco mais no meio, né. Não estão no meio, mas, enfim, os 2 e 3. Belezinha. Aí os IDs to get. Ok. Venho aqui agora, né, e passo aqui, na verdade, os IDs to get. Aqui nesses três carinhas. E, ao final aqui, eu vou ter esse result, que ele vai ser um region list. E eu acho que eu posso fazer o seguinte. Region to list. Ponto.

**[07:07]** Should have count, né, o mesmo count. E aí, novamente, should be equivalent IDs to get. E vamos ver, né. Aqui eu não precisava mesmo ter feito aqui, né. Só o de baixo, para iludir. E aí ele tem que ser equivalente aqui. Acho que isso aqui é o suficiente para a gente. Vamos, então, lá no teste. Cadê o nosso repository-genre? Ok. E vamos olhar esse caso. Ok. Vamos lá. Opa! Quebrou aqui. O que eu estou falando? Note implementado. Ok. É o que a gente esperava. Realmente a gente ainda não implementou.

**[07:53]** Então, vamos lá implementar esse cara, né. Mas só para a gente dar um último teste. Beleza. Eu vou bater ali. Não preciso mais nada do banco. Belezinha. Vamos lá, então. Vamos implementar esse carinha aqui, então, no nosso getIDs. Na verdade, a gente não vai implementar esse cara aqui. Então, no nosso getIDs. Na verdade, ali no nosso category, acredito, né. Tenho quase certeza que a gente implementou algo muito parecido. A gente pode pegar aqui uma boa ideia. AddToCarry e getIDsBasedByIds. Vamos copiar esse carinha aqui. E vamos voltar lá no nosso repositório, agora. Degem o repositório. Beleza. Arrancar esse carinha daqui. Colocar aquele carinha lá.

**[08:40]** E aí a gente só faz os devidos ajustes, né. Vai ser esse, então. getIDsBasedById. Vish, ids. Vou quebrar aqui sua pente. Consegui ver de maneira mais fácil. Beleza. E aí aqui, na verdade, né, vai ser generous. As onTrack. Nesse caso aqui, realmente, a gente quer as onTrack. Category, ids, contents. Category, id. Ok, ids. Beleza. Tá batendo, né. Tá dando um contents com os ids que a gente passou. Seleciona a... Opa. Mas aí tá... Vamos renomear esse cara aqui pra ficar melhor. Vai ser, na verdade, general.

**[09:26]** E aqui embaixo também, né. General. E aí... General, id, contents. General, id. To. Vish, async. Então, belezinha. Deixa eu tirar esse cara pra trás aqui. Em tese, é isso aí. Vai trazer os ids. E é o que a gente precisa, né. Vamos lá. Vamos rodar esse carinha. E vê se agora vai passar. Se vai trazer bonitinho. Vamos lá. Run. E perfeito. Passando, né. O que a gente precisava. Vamos voltar lá nesse teste. Ok.

**[10:12]** Bom. Para o primeiro teste tá ok, né. Get ids. Vish by ids. Tá belezinha. E agora vamos fazer, né. Somente um teste. Aqui. Que vai ser... Get ids. Vish by ids. Doesn't return. Na verdade, eu vou colocar aqui. When, né. When. Only two ids match. Ou seja, eu vou acabar passando aqui, tipo, quatro ids. Mas somente dois vão dar match. É pra me retornar apenas dois. E aí, a gente vai acabar pegando outros caras aqui.

**[10:57]** O três e o quatro. E mais, né. Mais alguns caras. Na verdade, aí a gente passa apenas um, então. Returns. Only. Vamos pôr three, né. Na verdade, porque aí é legal a gente mudar o número. Only three ids. By ids. Get ids. Vish by ids. When only three ids match. Beleza. Vamos deixar três, dando match, né. E a gente vai passar cinco. Três, quatro, cinco. E aí a gente vai passar mais dois caras aqui que a gente não precisa nem saber. E o Vish. E... Opa. E outro cara, né. id.newid. Beleza.

**[11:43]** Ele vai passar cinco aqui, né. E aí, ao final, eu quero que apenas três batam aqui, né. E should not, né. Should not. Not be equivalent. Ele não tem que bater com esse cara. Mas... Ele vai ter que bater com os três, né. Então, eu vou acabar criando outra lista somente com esses três. Ids. Expected to return. E aí a gente coloca só esses três caras. Esse cara. E aí, ao final, eu testo com esse carinha aqui. Na verdade, eu posso até fazer assim para ficar um pouquinho mais...

**[12:29]** E ok. Vamos rodar esse cara. Run. Opa. Quebrou. Vamos ver o quê. Expected result list. Então... Not to be equivalent to collection. Ah, mas se a collection está com três... Ah. Na verdade, eu acabei bastando aqui, né. Esse daqui, de fato, é o Ids to get. Ele não tem que ser parecido, né. Não tem que ser equivalente. E agora, a gente põe, de fato, o Ids expected. Porque esse, sim. Ids expected to return. Esse, sim, vai bater.

**[13:14]** Ok? Então, agora... Agora, sim, vai rolar. E está lá. Bonitão. Beleza? Então, bom. Nessa aula aqui, a gente fechou o nosso teste dos Ids. E na próxima aula, a gente vai acabar fazendo o próximo carinha. Que é o carinha de baixo aqui, né. Que é o get list by Ids. Que vai ser relativamente parecido. Mas aí, vai ter um acerto um pouquinho maior. Mas na próxima aula, a gente já parte e fecha esse carinha. E aí, fecha o repositório do general também. Belezinha? Obrigadão por estar comigo mais uma hora. E até a próxima. Valeu.

---

← [Implementando o get com os relacionamentos](../m17-videos-repository/f336-m17-a23-implementando-o-get-com-os-relacionamentos.md) · [Implementando o GetListByIds no GenreRepository](../m17-videos-repository/f336-m17-a25-implementando-o-getlistbyids-no-genrerepository.md) →
