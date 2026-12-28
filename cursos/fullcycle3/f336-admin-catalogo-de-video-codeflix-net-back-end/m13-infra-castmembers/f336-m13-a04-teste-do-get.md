---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 4
titulo: "Teste do Get"
duracao: "04:29"
status: transcrita
conteudo_id: 8904
video_id: "d26388a8-20e1-4f21-a684-a0291b4e4ba0"
temas: []
---

# Teste do Get

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Implementando o Insert](../m13-infra-castmembers/f336-m13-a03-implementando-o-insert.md) · [Implementando o Get](../m13-infra-castmembers/f336-m13-a05-implementando-o-get.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, sejam muito bem-vindos e muito bem-vindas a mais uma aula. Bom, nessa aula de hoje a gente vai partir, então, para implementar o nosso GET do repositório do Cache Member, ok? Bom, vamos lá, então. Aqui a gente, vamos primeiro no teste, né, conforme a gente vem fazendo aí, integration, infra, repository. Aqui a gente tem o Cache Member repository, ok? O teste dele já está aqui, a gente vem no teste. E, belezinha, a gente vai implementar, então, o teste do GET. Ah, esse warning aqui, só para remover, a gente vai falar que, na verdade, se passou daqui, a gente tem certeza que não vai ser nulo. Porque, bom, aqui ele teria dado um exception, né, se fosse nulo. Então, ok? Duplicar esse cara aqui. E vou fazer o teste, então, do GET. Vamos lá, GET.

**[00:45]** Aqui também vou, GET, né? E o GET, agora, a gente precisa inserir alguma coisa e depois verificar se eu consigo buscar, né? Então, eu vou pegar aqui, vamos lá, Cache Member Example, ok, eu criei um carinha de exemplo aqui, mas agora eu posso criar uma lista, na verdade, né? Ah, eu vou pegar aqui, Cache Member Example List, e esse cara, GET Example Cache Member List. Ok, vai pegar uma lista aí com vários, eu vou pegar cinco, cinco está legal, um número legal. Então, eu vou pegar o carinha do meio aqui, var, vou dar um targetCacheMember igual a, e aí eu pego a nossa lista, e pego o terceiro item aqui da nossa lista, vai ser o carinha que eu vou buscar.

**[01:36]** Na verdade, eu vou dar um exemploCacheMember mesmo, exampleCacheMemberExample, e aí a gente tem o exemplo list. Então, esse context aqui, ele já vai ser, na verdade, agora sim, ele vai ser um contexto somente do Arrange aqui, porque eu vou estar usando ele e eu quero limpar qualquer tipo de cache. Então, eu vou vir aqui no Arrange Context, né? Fixer, Create DB Context, aí eu deixo zerado pra ele recriar realmente o nosso DB Context, quer dizer, deixo, na verdade, vazio, né? Pra ele criar e limpar o DB Context que ele já tinha, e nesse Arrange DB Context, eu vou fazer isso. Await, Arrange DB Context, ponto, Add Range, Add Range Async, na verdade, e aqui eu vou passar a nossa lista, CacheMembersExampleList, aqui eu vou passar a nossa lista.

**[02:31]** Beleza. Então, agora eu inseri esses caras, na verdade, falta ainda eu salvar essa atualização, então eu dou um await, finalmente, Arrange Context, ponto, Save Change Async, belezinha. E, então, eu crio o repositório. Só que eu vou criar esse repositório com um cara novo. Eu vou criar esse repositório com um carinha nova que a gente vai criar, que vai ser o Fixer, Create DB Context. Provavelmente eu preciso guardar esse cara, eu posso afastar direto, e aqui eu dou só um true pra manter o estado, pra manter a memória certinha como está. Nesse cara, eu dou um botão em Search+, o que eu vou fazer vai ser var itemFromRepository, vai ser igual a awaitRepository, ponto, Get, e esse Get eu vou receber um ID também, pode ser o CacheMembersExample, ponto, ID.

**[03:27]** Vou receber também um CancellationToken, e OK. Eu nem preciso desse context aqui. E eu vou criar um contexto, ah, nem preciso criar um contexto pra assertão, eu só preciso verificar se o item que retornou está batendo. Então, eu vou vir aqui, pegar esse itemFromRepository, colocar ele aqui, e eu verifico se o item que veio do repositório está batendo com os itens que eu tenho. Vamos ver. Se eu rodar aqui esse cara, ele não vai dar erro, porque a gente já implementou ali, mas está com vários throws, então provavelmente ele vai dar um throw. Not Implemented Yet Here. Vamos ver. Exato. Acabou não passando, se eu vejo aqui, ele deu um Not Implemented Exception. Então, na próxima aula, a gente vai partir pra implementar esse cara. Essa aula aqui era mais pra fazer o teste do Get, na próxima aula a gente vai verificar realmente se esse Get aqui está trazendo o certo item que a gente esperava, e a gente faz as assertões aqui pra ver se está batendo. Beleza? Bom, muito obrigado pessoal que assistiu mais uma aula, e até a próxima. Valeu. Abração.

---

← [Implementando o Insert](../m13-infra-castmembers/f336-m13-a03-implementando-o-insert.md) · [Implementando o Get](../m13-infra-castmembers/f336-m13-a05-implementando-o-get.md) →
