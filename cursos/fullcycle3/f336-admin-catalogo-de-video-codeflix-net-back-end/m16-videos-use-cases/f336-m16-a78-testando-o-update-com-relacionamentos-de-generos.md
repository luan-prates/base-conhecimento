---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 78
titulo: "Testando o Update com relacionamentos de gêneros"
duracao: "13:14"
status: transcrita
conteudo_id: 10149
video_id: "8ed8df60-84bc-4d02-a724-d7cabf8f2363"
temas: []
---

# Testando o Update com relacionamentos de gêneros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando a validação de inputs inválidos](../m16-videos-use-cases/f336-m16-a77-testando-a-validacao-de-inputs-invalidos.md) · [Implementando o update com relacionamentos de gêneros](../m16-videos-use-cases/f336-m16-a79-implementando-o-update-com-relacionamentos-de.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula a gente vai dar prosseguimento, né, com o nosso Update Vídeo Testes aí. E nessa aula a gente vai fazer o teste com os relacionamentos, né. Ah, aqui, é, tava vermelho, mas era só Cache. E, bom, com quais relacionamentos, né? A gente tem relacionamentos com o Genre IDs, com o Category IDs e com o Cache Member IDs. Então, a gente vai começar com o Genre IDs e vai fazer aquele mesmo teste que a gente fez no Update Vídeo. Que vai ser verificando, né, se quando eu passo, né, os Genres ali, ele vai lá e atualiza os Genres, ok? Então, vamos lá. Eu vou pegar aqui esse primeiro cara que a gente criou aqui, duplicar ele. Ok, duplicado. Então, a gente vem aqui e Update Vídeos with Genre IDs.

**[00:55]** Ok, Update Vídeos with Genre IDs. Então, aqui, a gente vai pegar o Example Vídeo, até aí tudo bem. Também vou criar um var, né, Examples Genre IDs. Que vai ser igual, e aí a gente vai gerar 5 Genre IDs aqui. A gente vai usar de Range, Enumerable, .Genre, e aí no Genre a gente vai gerar de 1 a 5. E aí a gente vai dar o Selection aqui, e vai gerar uma Guide, né?

**[01:41]** Então, vai ser aqui um Skate, só. Guide, New Guide, Guide, New Guide. E aí acho que a gente vai precisar de um To List aqui, só pra ficar legal. Mas eu vou quebrar aqui, só pra ficar muito horizontal. To List, e aí fechou. Beleza, Examples Genre IDs, e fechou aqui, beleza. Aí no meu Input, na hora que eu for aqui, Create Value Input, eu vou ter que passar também o meu Genre ID. Os meus Genre IDs, né, pra criar ali. Então, eu vou lá no meu Create Value Input. Esse carinha aqui. E aqui, eu já vou quebrar, porque eu sei que eu vou precisar de mais algumas coisinhas. Aqui vai ser, eu também posso receber uma Lista de Guide.

**[02:30]** Opa, Lista de Guide. Nullable, que vai ser os Genre IDs, ok? Que é isso aí, só introduzindo esse cara. Perfeito, que aí se vier, e vai ser Nullable, e a gente já vai definir como Null logo a princípio. Então, se vier, a gente vai passar aqui, Genres IDs. Ok, e aí vai passar pra frente aqui os Genres IDs, lá pro nosso Update Video Input. Beleza, então vai passar, e aí vai passar pro Use Case. A gente ainda vai ter que implementar essa parte, porque a gente já passou uma aula, mas a gente pensa que já vai passar e já vai chegar lá no Use Case.

**[03:17]** Boa, vamos lá no nosso Update Video Test, né, voltar. Beleza, passei aqui, e aí vou passar também os meus Genres IDs. Vem aqui, Example Genres IDs. Na verdade, eu preciso quebrar esse cara. Example Genres IDs, ok. E agora, é, não precisava nem quebrar, né? Vamos voltar aqui, que é uma bolinha só, pequenininha, tudo tranquilo. No Impostor, a gente fez o Setup aqui, né, pra ele dar o Get. Quando ele der o Get naquele ID, vai trazer o vídeo. Tem questão? Inclusive não. É quebrado aqui, só pra ficar melhor de ver. E agora também, a gente vai pensar que na hora que eu passar os IDs, eu vou precisar também de um repositório, né, dos Genres, pra verificar se aqueles IDs realmente existem.

**[04:04]** Então, vamos lá. Eu ganho aqui, né, Genres. E a gente não tem ainda, mas a gente vai ter que criar. Vamos aqui em cima. São iGenreRepositório. iGenreRepositório, e aqui a gente chama de GenreRepositório. E aqui a gente já distancia ele. E Repositório igual a New. Belezinha? Então a gente segue até lá no nosso teste. Esse cara, né? E aí com esse Genre, a gente...

**[04:50]** É o GenreRepositório. Ah, na verdade só aqui, eu acho que eu não passei ele pra dentro do UseCase, né? Porque agora o UseCase vai acabar precisando, né? Ele vai receber o repositório do vídeo também, né? Vamos lá. GenreRepositório.org Vai receber esse cara também. Vai dar eu, porque realmente ainda não existe lá. E aqui no GenreRepositório, eu vou fazer o setup também. Setup. E aí, eu vou colocar um return spacing. Na verdade, ele vai retornar de maneira simples, né? O nosso exemplo de gênero da ids. Porque esse aqui vai ser o método que eu vou chamar para verificar se aqueles gêneros existem, né?

**[05:36]** Então, vamos lá. Primeiro aqui vai ser uma lista de ids, né? Vai ser um it.idsn, por enquanto. Mas já, já a gente vai alterar, só pra terminar pra vocês verem aqui. it.idsn Qualquer cancela que a gente alterar, a gente vai alterar também. Então, vamos lá. Só pra terminar pra vocês verem aqui. id.idsn Qualquer cancellation token aqui. Qualquer cancellation token. E agora está correto. Vamos ver aqui. Fiz o get, aí eu fiz o it aqui primeiro, aí depois eu fiz o it aqui.

**[06:22]** É, está correto até então. Vamos só ver aqui o que está reclamando de fato. Cannot convert system.gid to system.generic wish system.gid Get ids wish by ids Ah, eu recebo uma lista de ids aqui. System.gid Ah tá, nossa, eu estou vacilando aqui, né? Uma lista que eu não acerto. Então, primeiro uma lista de ids, depois um cancellation token. Então, até aqui tudo certo. Só que aí a gente vai dar o it is aqui, só pra gente fazer uma assertion nessa lista de ids. ids wish E aí, ids wish count Tem que ser igual, né?

**[07:15]** O nosso é exemplos de reais ids. E o nosso ids wish Ids Ids wish Agora já podemos quebrar aqui. Ids wish ponto E aí, a gente pode fazer um all mesmo. All E aí, aqui vai ser o id. Opa E aí, a gente pode falar exemplo reais ids Tem que conter todos ali, né? Contains ids É esse nosso cara, ok?

**[08:05]** Então, eu vou verificar se a contagem bate e se todos estão contidos ali no ids. Então, isso já vai ser o suficiente pra gente verificar que é aquele cara mesmo. Ok? Então, perfeito, fiz isso aqui, vai retornar os ids ali. Belezinha. E aí, ao final, no meu output aqui Eu vou verificar realmente se ele chamou Verificar também o repositório ali, se foi chamado Também vou verificar o nosso update Cadê o update? Repository Joint of work, ok Ah, é aqui, a gente está testando o update no repositório aqui Eu vou também chamar o nosso gem Gem repository ponto Verificar É pra verificar se ele chamou, ele viu que a gente setou lá em cima E, além disso, também vou verificar o output Output ponto Nosso gem id gemras ponto E aí, com certeza vai ser uma lista, então eu vou ter o first Perfeito. Mas na verdade o que eu farei aqui no gemras vai ser ponto select E aí eu vou selecionar gemra.id Eu vou passar esse cara todo pro dar uma lista, então Vou pegar somente os ids ali

**[09:45]** E vou dar um aqui stud equivalente E aí eu passo aqui o meu examples gemras.ids Tem que ser equivalente a esse cara Meu output ali, eu peguei tudo dentro do gemras, dos ids, fiz uma lista tem que ser equivalente ao example que eu tenho lá em cima no meu output E também, aqui, na hora que ele chama o meu update Na verdade o update vai acabar passando já, então vídeo.gemras Ah tá, ficou uma escura vídeo.gemras vídeo.

**[10:47]** Engraçado ele não tá gerando Entendi, é que eu fechei tudo aqui Mas, ah tá, show Agora eu deveria ter feito esse cara aqui dentro E vídeo.gemras .all E aí eu posso fazer aquele mesmo igual, que vai ser o meu gemras.ids E aí vai ser o meu examples gemras.ids.contains Então todos tem que estar contidos aqui no nosso gemras.ids Todos tem que estar contidos aqui Mas nem precisava desse parênteses aqui agora E aí além de todos estarem contidos ali eu preciso do vídeo .

**[11:51]** gemras.count ser do mesmo tamanho ambas count igual a nosso examples gemras.ids.count E boa, é isso Então aqui a lista de gemras.ids vai estar batendo Aqui eu vou voltar com meu parênteses igual eu vinha fazendo nos outros ali E belezinha E é isso, bater o gemras.ids aqui e retornar o gemras.ids também na resposta Enfim, é isso que a gente precisa Com certeza ainda não vai acontecer E aí na próxima aula a gente parte pra implementar esse carinha aí Beleza E na verdade vai dar sim alguns erros porque aqui a gente vai precisar fazer a nova dependência que também tem alguns outros erros ali vamos só ver aqui opa que faltou count aqui vamos ver se tem mais algum erro bobo desse é, e o construtor aqui que não tem parâmetros Então, perfeito esse era o teste na próxima aula a gente parte pra implementar Beleza, muito obrigado por estar comigo Valeu, até a próxima aula

---

← [Testando a validação de inputs inválidos](../m16-videos-use-cases/f336-m16-a77-testando-a-validacao-de-inputs-invalidos.md) · [Implementando o update com relacionamentos de gêneros](../m16-videos-use-cases/f336-m16-a79-implementando-o-update-com-relacionamentos-de.md) →
