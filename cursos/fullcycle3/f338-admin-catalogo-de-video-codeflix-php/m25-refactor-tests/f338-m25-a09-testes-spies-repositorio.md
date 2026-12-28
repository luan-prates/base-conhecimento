---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 9
titulo: "Testes spies repositório"
duracao: "05:49"
status: transcrita
conteudo_id: 8724
video_id: "003254d0-9cca-4343-9dfb-b9b63fa27657"
temas: []
---

# Testes spies repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Fazer testes de spies e mockery close](../m25-refactor-tests/f338-m25-a08-fazer-testes-de-spies-e-mockery-close.md) · [Testes spies database transaction](../m25-refactor-tests/f338-m25-a10-testes-spies-database-transaction.md) →

## Transcrição

**[00:00]** Continuando a nossa parte de SPICE, aqui onde a gente vai verificar se realmente está chamando método ou não, e vai variar muito. Como esse caso aqui vai variar muito de um método para outro, por exemplo, aqui a gente vai ter um padrão, aqui nós vamos ter outro, aqui, ou seja, tem apenas dois testes, mas para cada teste vai ter um padrão diferente, para cada cenário vai ter um padrão diferente, então o que a gente pode fazer? É interessante, eu não queria mais ser use case dessa forma aqui, diretamente no Serapik, então eu não vou utilizar o mesmo use case, porque essas opções aqui do nosso SPICE, eu vou abstraí-las da forma que eu passo isso para o dinâmico, então para mim passar isso para o dinâmico, eu vou criar um método, posso criar aqui em cima mesmo, protected, chamado por exemplo, createUseCase, que vai criar a instância do use case para mim, beleza?

**[00:55]** Então eu vou dar um CTRL X nisso daqui, posso remover esse método Serapik, e aqui eu posso tratar nosso use case, tipo nosso use case, posso falar inclusive quem, tipo use case, não muda nada para a gente aqui, o grande ponto é que agora eu criei um método que vai fazer isso para mim, como eu criei um método, agora eu posso passar para cá valores dinâmicos, então quais valores dinâmicos eu posso passar? Exatamente esses times, desses SPICE, e como a gente vai passar vários times aqui, ou seja, várias coisas que eu quero SPIAR, que realmente aconteceu como eu queria, eu vou passar aqui um inteiro, eu vou falar aqui TimesAllMethod, é no caso aqui Method, eu vou chamar de Action, e eu vou passar qualquer recurso, o repositório, porque eu vou ter vários SPICE para várias coisas, ou seja, é uma dinâmica bem legal, aí eu posso deixar valores de FULL, por exemplo, deixar um valor de FULL de 1, para mim nem sempre precisa deixar mais caro, e aqui, agora eu passo essa variável, não tem problema a variável ser grande dessa forma, desde que ela esteja bem descrita.

**[02:00]** O próximo, vamos fazer um times com nosso call UpdateMedia, TimesCallUpdate, UpdateMedia, Repositório, deixar de FULL de 1 também, e aqui eu passo este valor, de forma que a gente vai fazer SPICE para várias coisas aqui, ou seja, para cada MOC, cada um vai estar um comportamento diferente, então a ideia é justamente essa, a gente vai passar aqui através do nosso CRATE, UseCase, esses valores, então por ora, o que eu vou fazer? Eu vou tirar esse teste daqui, para não testar este, para não testar esse cara, eu podia passar aqui um teste também, que ia dar na mesa, para indicar que esse cara é testável, mas não precisa, beleza, então só tem apenas um método de teste, deixa eu ver aqui se tem mais um teste, deixa eu remover esse teste, deixa eu ver se tem mais algum, o resto é tudo MOC, beleza.

**[03:04]** Então, eu vou fazer funcionar esse aqui, esse primeiro, que é o BASIC, o nosso UseCase eu não vou mais fazer simplesmente o UseCase, então eu vou criar o UseCase, para cada método eu vou criar ele diferente, porque cada um eu vou poder passar os parâmetros da forma que eu quiser, então eu faço um disso, CRATE UseCase, UseCase, e eu posso passar os parâmetros, mas a minha ideia é que neste caso aqui, o nosso INPUT e OUTPUT, seja os valores de INPUT e OUTPUT, vamos provar aqui de novo, teste esse arquivo, passou, maravilha, agora beleza, agora eu volto aqui no nosso EXCEPTION, teste EXCEPTION, e aqui já muda as coisas, então, no nosso EXCEPTION, eu vou criar nosso UseCase, para eu utilizar ele aqui embaixo, mas, nos parâmetros que eu tenho nele agora, se essa coisa me ajudar, eu já passo de forma dinâmica, então o nosso TIMES é o MET TIMES, ou seja, quantas vezes o nosso EXCEPTION do repositório vai ser chamado, 0, quantas vezes o nosso, agora o TIMES, o UPDATE MID vai ser chamado, 0 também, então nesse caso aqui do EXCEPTION, sempre vai ser chamado 0 vezes, então se eu rodo aqui de novo, teste esse arquivo, está passando, perfeito, então veja que a gente resolveu esse caso, simplesmente ele sai do nosso UseCase, vamos vir aqui para o nosso UPLOAD, um teste de UPLOAD FILES, só que aqui agora ele muda um pouco, não

**[04:45]** para esse caso aqui em específico, porque ele vai ser chamado da mesma forma, então ele vai ser chamado daqui da normal, mas depois quando a gente for fazer, por exemplo, a variação para ver se está chamando ou não o nosso evento de domínio, quando eu passo um vídeo, nesse caso aqui, a gente tem que validar isso também, mas por hora, ou simplesmente assim, já vai dar o que, porque ele vai chamar o nosso INSERT uma vez, e vai chamar o nosso UPDATE MID uma vez, só para abrir aqui o nosso UseCase, vamos abrir aqui, CREATE VIDEO USECASE, veja que de qualquer forma ele chama o INSERT e chama o UPDATE MID, sendo MID ou não, ele chama ele, e esse foi o comportamento que a gente definiu, rodo aqui de novo, está passando da mesma forma, perfeito, então para esse caso aqui, por enquanto está bem simples, a gente está usando o SPACE apenas no nosso módulo repositório, está passando beleza, mas a dinâmica para os demais SPACES, para a gente verificar os demais chamadas, vai seguir nessa mesma linha.

---

← [Fazer testes de spies e mockery close](../m25-refactor-tests/f338-m25-a08-fazer-testes-de-spies-e-mockery-close.md) · [Testes spies database transaction](../m25-refactor-tests/f338-m25-a10-testes-spies-database-transaction.md) →
