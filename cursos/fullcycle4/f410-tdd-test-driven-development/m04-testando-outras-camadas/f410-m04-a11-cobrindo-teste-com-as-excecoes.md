---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando outras camadas"
aula: 11
titulo: "Cobrindo teste com as exceções"
duracao: "07:53"
status: transcrita
conteudo_id: 15019
video_id: "ccbccc1c-715a-410d-b1ba-94cc2f4b12bc"
temas: []
---

# Cobrindo teste com as exceções

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando outras camadas](f410-m04-testando-outras-camadas.md)

← [Implementando create booking](../m04-testando-outras-camadas/f410-m04-a10-implementando-create-booking.md) · [Aprofundando teste até o domínio](../m04-testando-outras-camadas/f410-m04-a12-aprofundando-teste-ate-o-dominio.md) →

## Transcrição

**[00:00]** Bom, galera, agora que a gente já fez isso para o Create Booking Service, a gente vai fazer a mesma coisa, mas a gente vai melhorar um pouco aqui a nossa cobertura de teste. Por exemplo, e quando a propriedade não for encontrada? Por isso que os mocks são tão importantes, galera. Porque se a gente não conseguir manipular o resultado, a gente não consegue testar plenamente alguma coisa. Por quê? Porque nesse meu booking service eu tenho uma exceção. Se o property aqui, se ele não cair nesse property, eu nunca vou ter esse erro. Como que eu consigo testar que isso aqui é real? Então, a melhor forma de você fazer isso aqui, no final das contas, é trabalhando também com os nossos queridos mocs.

**[00:52]** Então, eu vou copiar esse cara aqui e eu vou colocar agora aqui o meu novo teste, que é, deve... lançar um erro quando a propriedade não for encontrada. Para isso, o que eu preciso? Eu preciso que o meu mock, a property service, tá? Então, eu vou colocar mock property service, tá? P eu vou colocar mock property service, tá? Ponto find property by id, o mock resolved é null. O que que significa? Que quando eu cair aqui e der um find property by id, ele vai retornar null.

**[01:42]** E daí se ele retornar null, ele vai cair obrigatoriamente aqui. Tá? É basicamente isso que acontece. Preciso, não preciso mais desse mock aqui. Beleza? O meu user aqui também eu não preciso, porque eu nem vou chegar nessa parte do meu programa. E agora, eu preciso do meu DTO. Né? E agora, eu preciso do meu DTO, né? E agora, aqui, eu vou fazer um simples cara da seguinte forma, né? Eu vou dar... Um. Await, expect, booking service, creating booking, passa no dto rejects to throw propriedade não encontrada era isso que eu tava esperando aqui, certo?

**[02:33]** então quando eu rodar esse teste ele tem que dar a propriedade não encontrada porque eu consegui manipular o resultado desse cara pra que ele venha nulo, e se ele vem nulo, a gente tem que ter esse erro. Então, perceba que eu estou testando ainda o meu Create Booking essa condição agora aqui. Legal? Então, vamos rodar esse cara aqui. E passou. Então, estou feliz aqui. Maravilha, rodou. Agora, eu vou fazer a mesma coisa, mas quando um user não foi encontrado. Então, eu vou colocar aqui, vou lançar o erro quando o usuário não for encontrado aqui para mim. Então, agora aqui eu tenho o mock property, eu vou precisar, const mock property, e o mock property eu vou precisar const mock property e no mock property o que eu vou precisar do método?

**[03:31]** get id, que vai ser retornar o value 1 as n, por que eu preciso manipular esse cara aqui? porque quando ele cair ele vai ter que retornar 1 aqui pra não dar erro nessa parte eu realmente preciso disso aqui agora legal? mas Quando ele cair, ele vai ter que retornar 1 aqui para não dar erro nessa parte. Eu realmente preciso disso aqui agora. Legal? Mas, no caso do userService, então mock userService, a .findUserById resolved value é nul. Por quê? Ele vai passar nessa parte aqui, não vai dar erro, porque o resultado é 1. Quando ele cair aqui, vai estar null, então ele vai dar erro e a gente vai forçar ele a cair nessa condição aqui pra mim. Agora, eu tenho o meu booking de TO, certo?

**[04:18]** Aqui eu tenho que fazer o mock property service, find property by id mock resolved, passando esse resultado aqui, né, do meu mock. E agora, eu vou dar um expect novamente to throw, mas eu vou colocar usuário não encontrado. Agora, perceba, galera, tem uma coisa aqui também, tá? E é importante eu falar nós demos aqui uns passos um pouco grandes porque que eu tô dizendo isso porque esse nosso programa aqui já tava tratando o if not property e not guest, concordam comigo? lembra que a regra do TDD é faça passar da menor forma possível e depois implemente, tá?

**[05:13]** Então, em tese, tá? Seguindo a ideia do TDD, a gente deu um passo maior que a perna na hora que a gente implementou esse cara. Em tese, a gente deveria implementar esse cara quando esse teste aqui falhasse. Aí a gente ia arrumar, o teste ia passar. Aí a gente ia rodar esse teste, ele ia fazer o quê? Falhar. A gente ia fazer o if e ele ia passar. Então, isso aqui, galera, é importante para vocês saberem. Às vezes, a gente faz isso, porque é óbvio na nossa cabeça. E nesse caso, tudo bem, mas poderia ter caso que esse passo a mais fizesse a gente digitar código que nós nunca iríamos utilizar.

**[06:08]** Você entende, galera, como é que o balanço do TDD, ele é um balanço assim, muito ali de seguir uma regra, mas evitar o óbvio, mas o óbvio, dependendo da situação, não é tão óbvio. Pra mim era claro que eu ia precisar validar. Então eu já validei desde o momento que eu precisava. Mas seguindo a regra do TDD, eu não precisava validar esse cara nesse momento. Eu precisava fazer o meu primeiro teste e passar. Aí eu ia criar o case onde ia dar um erro, um outro case para ele dar um erro, e aí eu ia implementar esses caras aqui, tá? Então, em tese, o que a gente fez aqui foi prematuro, foi prematuro, tá? Somente pra deixar bem claro, registrado isso aqui pra você, tá?

**[06:58]** Deve lançar um erro quando o usuário não for encontrado, e aqui, ó, expected, foi aqui, foi erro de digitação. Então eu vou colocar aqui, usuário não encontrado, vou rodar, usuário não encontrado, mais um erro de typo aqui. Eliá, hein? Usuário não encontrado. Vamos lá. Agora tem que passar. Show de bola, galera. Passou essa parada aqui. Beleza? Agora, no próximo vídeo, a gente vai pegar mais casos de teste tá, pra dar uma cobertura um pouco maior sobre as coisas que estão acontecendo fechou? então vamos nessa

---

← [Implementando create booking](../m04-testando-outras-camadas/f410-m04-a10-implementando-create-booking.md) · [Aprofundando teste até o domínio](../m04-testando-outras-camadas/f410-m04-a12-aprofundando-teste-ate-o-dominio.md) →
