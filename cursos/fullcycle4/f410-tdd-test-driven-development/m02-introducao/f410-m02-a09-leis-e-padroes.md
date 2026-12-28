---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Introdução"
aula: 9
titulo: "Leis e Padrões"
duracao: "10:58"
status: transcrita
conteudo_id: 14882
video_id: "f511bd22-a4f3-4e56-ad9a-6100b2bfbca9"
temas: []
---

# Leis e Padrões

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Introdução](f410-m02-introducao.md)

← [Por onde comecar](../m02-introducao/f410-m02-a08-por-onde-comecar.md) · [Quando usar e não usar](../m02-introducao/f410-m02-a10-quando-usar-e-nao-usar.md) →

## Transcrição

**[00:00]** agora pessoal, a gente vai falar sobre três leis entre aspas do TDD porque de forma geral, pelo que eu acabei de falar aqui pra vocês é bem simples, eu escrevo o texto passo, refatoro mas quais são os limites disso? existem nuances dessas coisas? existem então vamos falar sobre isso agora primeira coisa, não é permitido escrever código existem nuances dessas coisas? Existem. Então vamos falar sobre isso agora. Primeira coisa, não é permitido escrever código de produção sem antes ter um teste válido. Como assim? A gente vai assegurar que todo o código escrito está sendo direcionado por uma necessidade explícita definida por um teste.

**[00:48]** E quando eu falo código de produção, é o código que realmente vai fazer com que a sua aplicação rode. Esse é o ponto importante. Então, ele garante que todo o código escrito está sendo direcionado por uma necessidade. garante que todo o código escrito está sendo direcionado por uma necessidade. Então, não escreva o código antes de ter um teste com uma necessidade explícita. Segundo ponto, não é permitido escrever mais de um teste unitário suficiente para falhar. Como assim? A gente quer manter o foco num único problema. Como assim? Vamos imaginar. Imagina que eu escrevo um teste, e na hora que eu escrevo esse teste, eu tenho que fazer, o meu código tem que fazer muita coisa pra esse teste funcionar.

**[01:40]** Tá? E daí o que eu faço? Eu faço assim, olha, eu tenho que validar isso, depois eu já tenho que fazer isso, depois eu já tenho que fazer isso. Então o que que você vai fazendo? Você vai escrevendo testes e daí vai tentando ficar fazendo todos esses testes passarem, vai fazendo com que seu código fique o tempo inteiro ali mudando, tentando fazer passar esses testes. Então você não vai fazer isso. O ponto é, você vai escrever um teste com uma necessidade específica e vai fazer esse teste falhar para você fazer esse cara passar. Um problema de cada vez. Tá? Outra coisa, não é permitido escrever mais código de produção do que o necessário para fazer o teste atual passar. Vou dar um exemplo mais claro aqui para você. Imagina que eu vou fazer, eu estou dando um exemplo muito bobo, a gente vai botar isso na prática e vai ficar muito mais claro aqui para vocês.

**[02:34]** Mas vamos imaginar que eu sei que eu tenho uma função e essa função vai ser uma calculadora. Ela vai poder somar e multiplicar. E daí o que eu faço? Eu crio um teste para verificar se a minha função está somando. E daí eu vejo ali, ok, passei A, passei B, retornou A mais B. Mas, eu sei, Wesley, que essa função vai ter multiplicar. Então o que eu faço? Eu já faço um else ali e falo, olha, se não for soma, multiplica. Pronto, deu ruim. O que eu estou fazendo? Eu estou antecipando uma funcionalidade, onde aquele teste que eu criei não está prevendo.

**[03:23]** Então, se o meu teste fala verificar se essa função consegue somar dois números, eu vou fazer o meu teste passar simplesmente retornando a soma de dois números. Eu não vou retornar a soma ou a multiplicação em uma outra situação. Ou seja, o código que eu escrevo, ele tem que refletir apenas o que está sendo exigido pelo teste, tá? Se o teste fala, isso aqui precisa retornar 1, eu dou um return 1 e o teste passou. Simples assim, tá? Obviamente que a gente tem que ajustar a cadência e esse nível de flexibilidade. E é por isso que a gente tem que ajustar a cadência e esse nível de flexibilidade e é por isso que a gente tem que pensar no seguinte padrões vamos lá toda vez que você vai criar algo né e você precisa criar um teste e o seu teste precisa desse algo, de alguma forma você tem que fingir. Como assim?

**[04:35]** Vamos imaginar que eu preciso criar um teste pra eu, onde eu vou ter uma lista de usuários que vão vir de um banco de dados, por exemplo. E eu vou ter que conc de usuários que vão vir de um banco de dados, por exemplo. E eu vou ter que concatenar esses usuários num arquivo CSV. Beleza? Então, o meu teste é concatenar usuários. Mas, esses usuários, eles vêm de um banco de dados. Eu vou dar um open ali, de alguma forma, eu vou dar um load e esse cara vai carregar os usuários e eu vou rodar a função de concatenar. Mas o que acontece? Nesse momento do software, eu ainda não tenho, eu ainda não tenho o meu banco de dados implementado.

**[05:21]** E eu não quero perder o foco, porque o meu objetivo do meu teste é fazer passar trazendo usuários concatenando com aquela função. Então o que eu faço? Eu crio algum resultado estático, eu crio uma lista, eu faço o que for, uma classe, qualquer coisa, um arquivo, não interessa, pra que na hora que eu rodar esse teste, ele gere esse dado, esse input aí para mim, eu faço o meu teste passar e eu estou feliz. E, obviamente, quando o software evoluir e a gente tiver a comunicação lá externa, aí a gente vê como é que a gente pluga. Mas o ponto aí é, você quer testar a concatenação. Eu não quero testar o carregamento do banco de dados nesse momento. Então, eu finjo que eu tenho o meu banco de dados.

**[06:12]** Ok? Outro ponto, triangulação. O que isso significa? Você sempre vai introduzir novos testes com entradas diferentes para generalizar o código de uma forma mais segura. Vou dar um exemplo simples aqui para você. Vamos imaginar que eu estou fazendo uma função de divisão. E daí, nos testes que eu coloco, eu coloco, olha, divida 2 por 2, vai retornar 1. Divida 6 por 2, vai dar 3. E aí meu teste passou. por 2, vai retornar 1. Divida 6 por 2, vai dar 3. E aí meu teste passou. Mas e se eu mandar dividir por 0? O que vai acontecer? Ele vai dar um erro. Então, a ideia é sempre fazer com que você tente achar situações com que faça com aquele teste falhe.

**[07:06]** Tá? E se for uma situação tão específica, com uma regra de negócio, dependendo da situação, você pode até criar um teste específico para aquela regra. Mas a grande sacada, o ponto é, sempre tente trabalhar com entradas diferentes para conseguir simular ao máximo Sempre tente trabalhar com entradas diferentes para conseguir simular ao máximo padrões diferentes onde o seu código ali por baixo consiga se mexer e cair em ifs e em condições diferentes. Também ali para você. Legal? E outro ponto aqui é implementação óbvia. O que que é isso? Quando a solução, ela é evidente, implemente diretamente o código necessário para passar no teste sem etapas intermediárias.

**[07:59]** Tá? O que que isso significa? A... Vou fazer a minha função de dividir. E é claro que se a divisão for pro zero, vai dar pau. O que que eu já faço? Pô, é óbvio. Então, já faz o if da divisão por zero. Eu tô dando o exemplo da divisão por zero partindo do princípio que isso é óbvio pra todo mundo. Se você é desenvolvedor, acredito que seja. Mas o grande ponto é que quando você trabalha com TDD, se você também querer ficar fazendo uma funçãozinha que retorna a soma, depois essa mesma funçãozinha tem uma multiplicação, poxa, dependendo da situação, cara, você já implementa essa parada, porque é óbvio.

**[08:48]** Entendeu? E por isso que tem muito do bom senso na hora que a gente tá trabalhando com teste driven development. E esse bom senso, essa cadência de testes, ela vai ser muito mais sentida do que necessariamente está escrito em pedra. Por quê? Porque em casos, eu vou querer achar que algo é óbvio para mim, e daí eu já implemento essa parada óbvia, vou fazer os testes, e quando eu vi, eu comecei a me enrolar naquele código. Opa, se eu me enrolei naquele código, é porque ele não era tão óbvio assim. Então eu dei um passo a mais do que eu deveria ter dado. Mas, se eu faço algo tão pequeno, que é tão óbvio, eu tô sendo ridículo, eu tô sendo hipócrita, eu tô gastando tempo à toa, entendeu? Então, por isso que você tem que ajustar essa cadência. No TDD, normalmente a gente usa muito o termo de baby steps, ou seja, um passinho de cada vez.

**[09:54]** Por quê? Se você quiser dar um passo muito grande, você vai se complicar, o seu teste vai ficar mais complexo, às vezes você precisaria de mais testes pra cobrir aquela função, aquela classe, e você quis fazer muita coisa ao mesmo tempo. E aí você vai falar, ops, passei dos meus limites, vamos voltar. Mas se você for muito pequenininho, o que vai acontecer também? Você vai estar improdutivo. Então esses baby steps, ele vai ter quedutivo. Então, esses baby steps, ele vai ter que ser definido por você. Somente o desenvolvedor, na minha opinião, é capaz de definir o que é óbvio, o que não óbvio. Ele perceber quando ele deu um passo muito grande e quando ele deu um passo um pouco menor, que está deixando ele totalmente improdutivo.

**[10:46]** Então, esses aí são os pontos assim que são extremamente importantes você levar em consideração. Fechou? Então, é isso por esse vídeo aqui e vamos nessa, galera!

---

← [Por onde comecar](../m02-introducao/f410-m02-a08-por-onde-comecar.md) · [Quando usar e não usar](../m02-introducao/f410-m02-a10-quando-usar-e-nao-usar.md) →
