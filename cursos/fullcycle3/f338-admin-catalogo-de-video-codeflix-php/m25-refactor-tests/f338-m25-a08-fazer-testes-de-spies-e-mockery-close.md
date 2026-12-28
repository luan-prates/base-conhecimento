---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 8
titulo: "Fazer testes de spies e mockery close"
duracao: "06:43"
status: transcrita
conteudo_id: 8723
video_id: "cfbbedd6-c95c-4d38-bcc7-b6e0d358006d"
temas: []
---

# Fazer testes de spies e mockery close

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Testes unitários com data provider para validar upload em massa](../m25-refactor-tests/f338-m25-a07-testes-unitarios-com-data-provider-para-validar.md) · [Testes spies repositório](../m25-refactor-tests/f338-m25-a09-testes-spies-repositorio.md) →

## Transcrição

**[00:00]** Agora, então, a gente vai usar um dos mais complexos nesses nossos testes unitários aqui, que é a nossa parte técnica, que é também trabalhar com SPI's. E eu vou mostrar uma curiosidade bem interessante que talvez vai te pegar em algum momento e você até sacar que é exatamente este o problema, pode consumir muito do teu tempo. Então vamos lá. Eu vou começar um por um aqui pra gente trabalhar essa dinâmica. Então vamos primeiramente aqui nos nossos mocs, temos os nossos testes, os mocs separados, depois a gente vai abstrair tudo certinho, os data providers, tudo bonitinho, beleza. E aqui nós temos então o nosso moc do repositório. Posso começar por ele, posso começar por outro, o que você quiser. Então aqui, primeira coisa, eu vou trabalhar com a forma que vai ser dinâmico isso.

**[00:47]** Então, aqui no nosso moc, nosso create moc do repositório, eu vou receber aqui um inteiro chamado SPI's, pode ser o nome que você quiser, quantidade de vezes que, por exemplo, eu vou chamar esse cara aqui de action, porque depois a gente pode trabalhar com a dinâmica onde eu posso reaproveitar esse teste pensando no conceito de crude, embora isso não seja em crude, você não tem que pensar só em crude, embora isso aqui é um crude, mas é porque um use case não necessariamente é um crude, às vezes um use case ele trabalha com uma façade, por exemplo, ele trabalha com várias orquestrações, ele faz vários processos por trás. Então, eu vou deixar esse cara aqui dinâmico, mas vamos chamar esse cara de timeScaleAction, por exemplo.

**[01:36]** Beleza. Quantidade de vezes chamada a action. E o que agora eu faço com o nosso SPI's? Vamos retornar, eu passo aqui um times, eu podia fazer um monstro para verificar se chamou uma vez, mas no caso eu vou usar um times, onde eu passo a quantidade de vezes que o método insert foi chamado, porque a gente vai ter certeza que o método insert amante foi chamado. Aqui eu passo o nosso times, vamos dizer que eu estou deixando esse parâmetro como obrigatório. Vou fazer o mesmo aqui para o nosso update, eu passo aqui o nosso times também, e aqui eu vou então receber este parâmetro, marquem de timeScaleUpdateMedia. Perfeito. Ok.

**[02:25]** Vamos ver já o que eu estou obrigando, eu passo esses parâmetros no momento que vai criar esse mock, porque é isso que a gente vai criar na dinâmica, e vou rodar aqui só para a gente ver a bagunça. Então eu vou dar aqui um CTRL ALT F, e ver uma porrada de erros aqui agora. Veja, tem erro pra caramba. O que é que eu estou falando aqui? É importante a gente lembrar desses erros, na realidade nem foi um erro dos SPI's em si, mas porque o nosso mock está separando esses parâmetros e a gente não passou. Então por hora, só para não ter erro de implementação, e pegar o erro aqui do que eu estou falando, vamos em criar o nosso Serap, e aqui onde a gente criou o nosso repositório, vou passar os parâmetros. Aqui nós temos o nosso, os parâmetros.

**[03:12]** O Express Code me ajuda. É o TimeScaleAction, deixar com o valor de Default de 1, e o TimeScalePageMedia, com o valor de Default de 1 também. Beleza. Vamos rodar de novo, e passou bonitinho. Não chegou a pegar o erro que eu queria mostrar. Em algum momento vai pegar esse erro que eu quero mostrar. Talvez algum cache, enfim. Mas sim, já para prevenir esse erro, o que que acontece? Quando a gente trabalha com SPI's dessa forma, por qual motivo sinceramente eu não sei dizer, mas a gente está fazendo aqui, verificando se realmente chamou o método incerto, a gente verificou que agora está chamando, pelo menos uma vez, chamou o nosso método update, então seja, a gente está conseguindo validar se realmente está chamando o método específico, isso é importante.

**[04:02]** Porque por exemplo, quando a gente faz o upload do vídeo, da mídia do vídeo, automaticamente ele tem que chamar o nosso Method Path, ou seja, ele tem que separar a nossa Transact, então a gente tem que garantir isso também. Então veja que tem essa dinâmica, que em alguns casos é chamar e em outros não. E o grande ponto é que quando a gente trabalha com SPI dessa forma, muitas vezes pode dar alguns problemas que você fica por entender, e é que eu não consegui simular, não sei porque, talvez cache de outros projetos, enfim, mas o grande ponto é que faltou a gente fechar o nosso Mocker, faltou fechar esse cara. Então como que a gente pode fechar, já que eu estou utilizando em vários lugares? Assim, aqui no final, fazer o nosso Protected, Function, Pair Down, eu passo um Pair, Pair Down, aqui eu passo um Mocker, Close.

**[04:56]** Sempre faça isso, só de fazer isso aqui já vai evitar uma porrada de erros para você. Vou rodar aqui de novo. Ctrl Alt L para rodar todos os nossos testes. Está dando um erro aqui agora, vamos ver por que. Já tem outros erros, justamente por conta que a gente fez aquela implementação. Mas aqui agora é justamente erro de SPI, veja aqui, está falando que o método insert não foi chamado. Por que não foi chamado? Justamente no nosso teste exception. Aqui no exception realmente não chama, então a gente tem que criar uma dinâmica para passar esses valores de forma dinâmica. Então veja, só de fazer um Mocker Close, ele já separa um Mocker do outro. Então já separa aqui uma criação de um Mocker do outro. Então veja que isso aqui já pegou um erro que a gente não teria pegado de forma tão simplista.

**[05:45]** Então qual que é o ponto? Aqui onde a gente fez o nosso teste de Transaction, disse que nesse caso não chega a chamar o método insert. E não tem que chegar mesmo, porque a gente passou ID's em vários. Então ele estoura um exception antes, ou seja, estoura o nosso Not Found Exception. Então não chega a chamar. Então o que é que vai ser o nosso desafio? A partir de agora esse desafio vai ser bem grande, então assim é um ponto bem detalhista. A gente tem que trabalhar com esse cara aqui de forma dinâmica. Então para trabalhar com esse cara aqui de forma dinâmica, depois a gente vai abstrair isso aqui. Por enquanto eu queria simplesmente mostrar aqui que a gente pode fazer o SPI dessa forma, diretamente no nosso Mocker, na criação dele, que vai facilitar bastante para a gente. E depois então a gente tem que trabalhar nessa questão dessa dinâmica, que onde num método vai chamar, no outro não vai chamar, quando mandar um arquivo vai chamar, quando não mandar um arquivo ele não vai chamar.

**[06:36]** Então tem muita dinâmica que a gente tem que trabalhar a partir de agora, inclusive para mudar o nossos Providers.

---

← [Testes unitários com data provider para validar upload em massa](../m25-refactor-tests/f338-m25-a07-testes-unitarios-com-data-provider-para-validar.md) · [Testes spies repositório](../m25-refactor-tests/f338-m25-a09-testes-spies-repositorio.md) →
