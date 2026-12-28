---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Cast members"
aula: 37
titulo: "Testes cast list error state"
duracao: "08:54"
status: transcrita
conteudo_id: 9845
video_id: "50fe55be-4035-427b-a385-580deb2e6833"
temas: []
---

# Testes cast list error state

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Cast members](f332-m04-cast-members.md)

← [Testes cast edit member](../m04-cast-members/f332-m04-a36-testes-cast-edit-member.md) · [Testes cast list page change](../m04-cast-members/f332-m04-a38-testes-cast-list-page-change.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Pra você que me conhece, pra você que não me conhece, meu número é Vitor Alencar, sou engenheiro de software com mais de 10 anos de experiência, atualmente trabalhando e morando aqui em Berlim, na Alemanha. E galera, aqui, agora, a gente já tá no nosso segundo módulo, a gente já tá no Cast Members, nos membros do Elenco ali, trazendo a cobertura de teste, só lembrando aqui tudo que a gente fez, então a gente criou uma base de teste sólida e a gente tá aplicando essa base de teste pras partes ali dos nossos slices, e a gente fez tudo isso com categoria, e agora a gente tá fazendo tudo isso agora com membros de Elenco. A gente também já atacou ali o Create Cast Member e o Edit Cast Member, e agora a gente tem a função de vir aqui e trazer a parte de listagem, a listagem de Cast Member, pra que a gente possa trazer pro mesmo patamar que a gente tá tendo aqui os outros arquivos bem testados.

**[01:05]** Então, sem mais delongas, vamos aqui, deixa eu mudar a minha tela, olha só pessoal, a gente tá aqui agora tratando essa parte de list Cast Member, e aqui a gente tem vários testes a ser feito, tratar esse Delete, a gente tem que tratar o Page Size, o Filter, o Options e as mensagens, belezinha? Então vamos aqui, sem mais delongas, vamos começar a tratar os nossos elementos. A primeira coisa, como a gente já tá fazendo em todos os outros modos, a gente tá começando sempre com os imports, então a gente vai começar com um import aqui, eu já vou trazer tudo que a gente vai usar ali de teste também, pra gente não tá precisando reimportar esses caras. Então aqui, olha só, a gente vai tá importando esse aqui, a gente também vai ter o Base URL, Base URL, e aí, na verdade ele tá vindo de api-slice, api-traço, api-slice.

**[02:13]** Beleza, a gente tem aqui nossos Cast Members, e o que a gente vai fazer agora é criar os nossos Handlers. Então o primeiro Handler, a gente vai ter ali o nosso Get, onde a gente vai retornar um resultado ali mockado, tá bom? Então vou até pôr aqui esse carinha logo aqui, vou fechar esse requerimento aqui. Aqui dentro do nosso Get, a gente vai ter o nosso Return com Response, e aí, essa resposta aqui, ela vai ser o nosso mock ali de Cast Members Response. Deixa eu até copiar, já tenho preparado isso aqui pra gente não perder muito tempo.

**[03:00]** Então aqui a gente vai retornar, e eu vou importar o nosso Cast Members Response. Basicamente isso aqui tá na nossa pasta de mocks ali, onde a gente tem um dado mockado. Eu fiz a mesma coisa que a gente fez também na parte de categoria. E aí, a gente vai vir aqui agora, depois que eu tenho meus Handlers, a gente vai dar um Setup. Logo em seguida a gente vai trazer o Before All, o After All, o After Each. E aqui a gente começa os nossos primeiros testes. Então, o primeiro teste eu quero que a gente vai fazer exatamente como a gente fez na parte de categoria. Vamos fazer só um teste ali de, nosso Smoking Test, eu devo renderizar o Loading State. Então, eu espero que quando eu carregar, eu vou ter um teste aqui que nem vai ser assíncrono, tá bom?

**[03:47]** Então, quando eu carregar, a gente vai dar um Render With Providers. E aí, eu espero que o meu Progress Bar, esse carinha aqui não existe, deixa eu dar uma tela aqui. Eu espero que o meu Progress Bar esteja no documento. Então eu vou vir aqui e eu vou dizer que, olha, eu espero que o Progress Bar esteja no documento. Então eu vou fazer esse teste aqui pra verificar se o nosso Setup está concluído de forma correta. E, olha só, ele já tem aqui um Cast Members sendo chamado, sem que a gente tenha um Handler pra ele. Então, eu acho que o único probleminha aqui, Cast Members aqui tá errado. A gente teria ele assim, ele tem um Underline ali no meio, deixa eu vir aqui e colocar esse carinha aqui, prontinho.

**[04:34]** E agora, salvando, a gente pode concluir que o nosso teste deve passar. Beleza, teste passado, sucesso. Vamos partir pro nosso próximo teste, que eu quero que ele carregue o estado de sucesso. Então eu vou vir aqui, primeira coisa, e eu vou criar o meu It. It should render a success state. E aqui, eu vou esperar que um elemento esteja na tela. E aí, logo em seguida, eu vou dar um await, e vou dar um await for. E eu espero que um teste, que ele tá vindo do meu mock aqui, vamos olhar como ele tá chamando. Ele tá chamando de teste com T maiúsculo.

**[05:21]** A gente vai vir aqui, e eu espero que o meu teste esteja na tela. Vamos verificar se o nosso teste tá passando de forma correta. E agora, se tudo estiver certo, a gente começa a atacar algumas outras áreas do nosso teste. Então, olha só, já deu um errinho aqui, vamos ver qual é o erro. Então ele tem um newCastMember, mas ele não tá trazendo o teste corretamente. Deu algum probleminha aqui na hora de renderizar. Vou vir aqui, voltar pra cá. Ah, então, acho que tem uma barra aqui, tem um negócio estranho, mas tudo bem. Vamos esperar ele aqui. Vamos ver se agora ele vai retornar com sucesso. Se não tiver, a gente vai corrigir isso.

**[06:10]** Perfeito, tinha uma barra ali. Dá mais, show de bola. Então, vamos começar a atacar aqui os nossos cases conectados com a API, tá bom? Então, a primeira coisa que a gente vai testar, eu quero testar se o estado de erro, né. Então, as primeiras validações que a gente faz aqui, é justamente ter um erro aqui com um ponto de exclamação. É fácil a gente testar. A gente vai fazer esse teste agora. Então, a primeira coisa é ter que mockar o meu resultado do servidor, tá? Dentro dessa função de teste aqui, desse meu teste assíncrono. Então, eu vou vir aqui, e aí eu vou, agora, mockar um resultado. Aqui dentro, a gente vai ter o nosso server.user.get, e a gente vai retornar 500.

**[06:58]** E o que eu espero é que, ao renderizar, a gente dá uma renderizada com providers, eu vou esperar que o texto erro esteja na tela. Porque esse é o texto que a gente está trazendo aqui, como se tudo, se der errado o carregamento desse elemento, a gente vai mostrar esse texto, tá bom? Então, eu vou vir aqui, eu vou salvar. A gente adicionou mais um teste, vamos verificar nosso teste coverage. Tá, deixa eu vir aqui. Vou salvar aqui porque ele não atualizou. E aí, o que eu espero é que, ao meu teste passar, tá bom?

**[07:56]** O meu teste passar aqui, deixa eu ver. Ah, tá faltando um pedaço importante. Vou vir aqui. Prontinho. Agora aqui, nossa parte de erro, tá? Ela tá coberta, e o nosso coverage aumentou para 55%, beleza? Então, esse é o primeiro teste que a gente vai estar lidando aqui, na parte de listagem de Cast Members. E, pra essa aula não ficar muito grande, a gente vai encerrar, mas na próxima aula a gente dá continuidade. Então, eu espero que você tenha gostado. Deixe suas dúvidas, tá? Não esqueça de entrar em contato, é muito importante pra mim, é muito importante pra você.

**[08:44]** Me adicione em todas as redes sociais, é Vitor M. Alencar. Eu vou ficar muito feliz de responder todas as suas perguntas. Eu vou ficando por aqui, mas eu vejo você na próxima. Até mais.

---

← [Testes cast edit member](../m04-cast-members/f332-m04-a36-testes-cast-edit-member.md) · [Testes cast list page change](../m04-cast-members/f332-m04-a38-testes-cast-list-page-change.md) →
