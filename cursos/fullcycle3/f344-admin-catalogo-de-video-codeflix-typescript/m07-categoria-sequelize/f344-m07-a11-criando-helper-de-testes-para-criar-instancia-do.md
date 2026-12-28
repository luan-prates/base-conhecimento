---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 11
titulo: "Criando helper de testes para criar instância do Sequelize"
duracao: "08:55"
status: transcrita
conteudo_id: 11545
video_id: "0e121408-0a98-4af6-8602-c2b484f7afac"
temas: []
---

# Criando helper de testes para criar instância do Sequelize

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Criando servico de configuração para os testes](../m07-categoria-sequelize/f344-m07-a10-criando-servico-de-configuracao-para-os-testes.md) · [Sobre casos de uso](../m08-categoria-casos-de-uso/f344-m08-a01-sobre-casos-de-uso.md) →

## Transcrição

**[00:00]** Continuamos a acessar aqui nosso CodeFlix, nosso admin do catálogo. Com o serviço de configuração pronto, nós vamos organizar outra coisa aqui na nossa aplicação, que é justamente essa necessidade de iniciar sempre o SQLite. Nós já criamos três testes de integração e sempre passando ali um new SQLite seria muito repetitivo ficar até usando o serviço de configuração para poder passar ali qual é o banco de dados, e outras configurações também. Então, uma prática muito recomendada para desenvolvimento nos testes é criar helpers, que vão ser funções que a gente chama ali dentro dos testes e elas já vão abstrair alguma necessidade nossa. Então, bora abstrair essa parte aqui do SQLite para poder contextualizar.

**[00:49]** A gente vai pegar essa partezinha aqui e ela vai acabar virando um helper. Aí a gente vai criar aqui na parte de infraestrutura, na parte de testing, a gente já tem um helper dos expects, eu vou criar aqui um helper, será que vai ficar um nome bom? Vou chamar de helper, se qualquer coisa a gente muda o nome depois. Então, vou exportar uma função que vai ser chamada de setup.sqlite, vou chamar de setup.sqlite, então é um bom nome, né? Então, ele vai ter já o comportamento incorporado que a cada teste eu vou criar a minha instância do SQLite, a ideia é justamente essa.

**[01:34]** Então, vamos importar aqui o SQLite TypeScript. Está importado ali em cima. E agora a gente tem que pensar aqui num ponto que no SQLite em memória a gente não precisa desconectar esse banco de dados, mas no banco de dados convencional, tradicional, a gente precisa fechar essa conexão, ela é muito importante para a gente não ter vazamento de memória e outros problemas. Então, a gente vai fazer o seguinte aqui, eu vou criar uma variável aqui em cima que vai ser o próprio SQLite. Então, a gente vai fazer aqui a criação dessa instância, mas depois que aconteceu os testes, eu vou fazer exatamente esse trecho de código aqui, que vai ser um awaiting SQLite.

**[02:42]** Close. Mas por que você não está utilizando o afterEach? Justamente para que a gente possa ter um pouco mais de performance. Eu quero fazer a mudança do beforeEach para o beforeAll porque a criação do SQLite pode ser apenas uma vez, o beforeAll e o afterAll, eles são executados uma vez antes de todos os testes que vão ser executados, e o afterAll depois de todos os testes uma vez só. Então, eu posso deixar a instância, o que me interessa em cada que seja executado sempre antes de cada teste uma vez, exatamente o sync, para poder matar o meu banco de dados e fazer o reset.

**[03:38]** Então, olha que interessante essa forma de organizar. Imagina ficar repetindo isso dentro de cada teste. Ele está chiando aqui porque o nosso SQLite está falando que é um N que está ali implícito. Vamos colocar aqui o tipo SQLite, ele não vai mais chiar. Agora, vem aqui a parte de colocar dialeto, storage, os models. A gente vai querer colocar qualquer tipo de model aqui. Nas opções desse helper, eu vou falar que eu vou receber um SQLite Options, lá do SQLite TypeScript, mas, a princípio, eu posso não querer fazer nada. Então, eu vou colocar um parâmetro, um objeto vazio para eu chamar ele sem que eu seja obrigado a fazer alguma coisa.

**[04:27]** Então, aqui dentro, agora, nós vamos passar as nossas opções concatenadas nesse objeto. Porém, por padrão, a gente vai chamar aquele config da aula passada. Será que eu não consigo importar ele aqui? É por causa do Spread Operator. Então, aqui a gente chama o config.db. E todas as informações vão ser concatenadas. Então, isso aqui vai ter a seguinte ação. Se eu não passar nada, uso as configurações das variáveis de ambiente, mas eu, no momento do teste, por alguma necessidade, eu posso passar algumas opções que, como ela está depois do db, ela vai sobrescrever o que é repetido.

**[05:19]** Então, nós temos esse comportamento embutido no JavaScript. Está prontinho aqui, a gente fechou. Às vezes, também, a gente pode querer usar essa instância do SQLite. Então, a gente vai retornar. Agora, tem que tomar cuidado, porque, vamos supor, eu chego lá no teste e faço o setup SQLite. Poderia fazer um retorno aqui para poder pegar a instância, mas eu não vou conseguir pegar nada, porque logo de cara ele vai executar tudo isso aqui, mas só quando os testes começarem, que esses gatilhos vão ser executados, então, logo de cara ele vai retornar o undefined.

**[06:05]** Então, eu vou fazer o seguinte aqui. Eu vou colocar essa variável com uma anotação de variável privada, e a gente pode retornar um objeto com um getter. Então, aqui eu faço um getSQLite passando a nossa instância privada, só para a gente poder manter esse nomezinho aqui. Então, no momento que eu estiver executando o helper, eu quero pegar a instância, eu vou ter dentro do SQLite, mas como a gente vai tender a usar isso dentro do it ou do teste, então, eu vou ter acesso à instância que foi gerada, porque o teste é executado depois desses gatilhos aqui. Show de bola.

**[06:51]** Vamos chegar aqui, então, nos testes. Então, essa partezinha toda aqui, ela vai ser abstraída apenas por um setup SQLite. Acabou. O outro teste também do repositório, a mesma coisa. Na verdade, eu não vou tirar totalmente, porque eu tenho que iniciar o repositório, né? Então, eu tiro essa parte daqui. E esse beforeIt que está aqui, ele vai ser executado depois desse, tá? Ele é inteiramente sequencial. A gente olha os erros exatamente o que está acontecendo.

**[07:39]** Aqui eu posso remover tudo também. Então, setup SQLite. Vamos ver o que ele está achando aqui com a gente. Por que ele está achando? Porque a gente precisa chegar aqui e passar. Faltou um model, né? Models, categoria. Pelo menos uma configuração a gente tem que ter. Então, vamos voltar nos outros arquivos e jogar essa informação. Provavelmente o nosso teste tem que passar agora. Passou, passou e passou. Olhando aqui no terminal também. Tem algum console.log que está soltinho aqui. Vamos tirar esse console.log daqui.

**[08:25]** Pronto. Os nossos testes limpinhos. Passando. Certinho agora. Quando a gente chegar, a próxima etapa nossa são os casos de uso e os testes de integração. Como vai ficar fácil, né? Passou o setup SQLite. Ah, eu quero acrescentar o login igual a true para eu ver aqui no momento. Sem problema. A gente já consegue ver aqui também. Aí eu volto como estava antes. Show de bola. Então, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Criando servico de configuração para os testes](../m07-categoria-sequelize/f344-m07-a10-criando-servico-de-configuracao-para-os-testes.md) · [Sobre casos de uso](../m08-categoria-casos-de-uso/f344-m08-a01-sobre-casos-de-uso.md) →
