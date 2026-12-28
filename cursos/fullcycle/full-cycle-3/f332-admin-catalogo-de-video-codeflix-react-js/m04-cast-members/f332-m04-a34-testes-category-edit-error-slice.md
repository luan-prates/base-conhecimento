---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Cast members"
aula: 34
titulo: "Testes category edit error slice"
duracao: "07:11"
status: transcrita
conteudo_id: 9842
video_id: "7861263a-675a-4ea1-b828-5f5695b694eb"
temas: []
---

# Testes category edit error slice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Cast members](f332-m04-cast-members.md)

← [Testes category edit](../m04-cast-members/f332-m04-a33-testes-category-edit.md) · [Testes cast create member](../m04-cast-members/f332-m04-a35-testes-cast-create-member.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindos a mais uma das nossas aulas. Galera, pra você que me conhece, pra você que não me conhece, meu nome é Vito Valencar, eu sou engenheiro de software com mais de 10 anos de experiência, atualmente trabalhando e morando aqui em Berlim, na Alemanha, e hoje a gente dá continuidade aqui ao nosso cover de teste das funcionalidades do módulo de categoria, né? Então, se você lembra da aula passada, a gente já deu um cover muito bom no Edit Category, então a maioria dos nossos componentes e não está 100%, está 90%, o que já é muito legal, e aí a gente vai dar continuidade agora nos testes que estão faltando, pra que a gente consiga fechar esse módulo, partir pro próximo, e aí quando a gente terminar esses dois módulos de teste, a gente parte pra criação do próximo módulo, tá certo? E aí, agora que a gente já tem essa mentalidade de como criar testes e como criar componentes, vai ser tudo mais legal. Então, vem aqui comigo, sem mais delongas, deixa eu mudar aqui minha tela, olha só, então a gente está aqui no Edit Category e está faltando pra gente só um teste, é só lidar com o caso de erro. A gente já viu como é que se faz isso, tá certo? Então o processo aqui vai ser muito rapidinho, essa aula vai ser bem curtinha, e o mais importante pra gente aqui agora é tratar essa variante de erro, né? Então a gente quer que quando a minha submissão for falha, eu apresente a mensagem de erro corretamente. E voltando aqui, você vai ver que, por exemplo, até o slice que eu comentei anteriormente, ele começou a ser testado, então a gente não tinha um mutation aqui sendo testado, agora que a gente está importando e fazendo uso de

**[01:41]** fato da função, o meu slice inteiro já está sempre testado, o que a gente pode fazer mais lá na frente é testar esses if statements aqui dentro dessa função, mas aí é interessante depois que a gente extrai essa função aqui, tá? Para uma função genérica, e aí ela receba parâmetros, tá? Então, por conta disso a gente não vai aprofundar nesse branch de teste agora, mas a nossa coverage já está, 100% das funções já estão testadas, o que já é muito bom, é o mais importante pra gente, beleza? Vamos vir aqui no nosso código agora e fazer a tratativa de erro, no caso do editCategory, tá? Muito parecido com o handleSubmit, agora a gente tem que fazer o handleSubmitError. Então, vou vir aqui e vou criar um novo it, e aí o handleSubmitError, ele também é uma função assíncrona, e aqui, o Copilot já vai me ajudando, o que a gente vai fazer, a gente vai mocar o nosso servidor, para que ele retorne um resultado de erro, tá? Então, assim, eu posso vir aqui no server.use, e dentro do server.use, a gente tem o nosso rest.patch, e aí, vindo aqui com a nossa base URL, tá?

**[03:04]** AtegoryZoom, e aí, logo em seguida, a gente vai ter a função, que vai ser retornada aqui como segundo parâmetro, essa função, ela vai trazer pra gente o request, o response e o contexto, e dentro desse objeto, a gente vai ter o retorno. Então, aqui com o retorno, eu vou querer usar, na verdade, um status 400, a gente pode utilizar outros status, por enquanto, esse daqui vai servir o caso, então, a gente vai dizer que todos os requests, agora, todos os requests de patch pra essa URL vão ser capturados por esse servidor aqui, e ele vai retornar um status, no meu caso, de 400. Beleza, e agora, com isso, a gente vai fazer a mesma coisa, a gente vai vir aqui, primeira coisa, renderizar com os providers, o meu category edit, pra que a gente renderize o nosso componente, a gente vai pegar o name, a gente vai pegar o description, e a gente vai pegar o isActive, pra montar o nosso formulário. Então, a gente moca esses valores aqui, porque eles vão representar o nosso formulário, tá? Logo em seguida, a gente tem que esperar pra que os elementos estejam carregados na tela, então, eu espero pra que o meu nome tenha o valor categoria 1, ou seja, que eu esteja recebendo esse elemento da minha API, e logo em seguida, a gente vai mocar aqui as nossas mudanças, então, a gente vai dar um

**[04:45]** FireEvent.Change, passando como target o valor categoria 2, a gente vai dar um FireEvent.Change na description, passando como valor description 2, a gente vai clicar no botão de isActive, e por último, a gente vai submeter esse formulário. Então, vou dar um Submit aqui. E aí, pra finalizar com chave de ouro, a gente vai dar um AwaitFor, e eu quero que agora o meu erro esteja na tela de forma correta, e a minha mensagem de erro é CategoryNotUpdated, então, vamos ver aqui, vou mudar ela, e com isso, a gente tem um teste prontinho, certo? Eu vou salvar, e agora, o que a gente pode fazer é vir aqui e esperar, ver se o resultado do nosso teste passa ou não passa.

**[05:41]** Perfeito, bem maravilhoso. A gente tem aqui agora o nosso TestCoverage 100%, nesse item também. E agora, o nosso Coverage em si, dessa funcionalidade, está 97.77. A única coisa que falta testar aqui é essas duas funções aqui na lista de categoria, e eu deixo até como desafio pra vocês tudo o que a gente precisa pra testar esses dois elementos. A gente já viu dentro desse módulo, então, vou deixar aqui, pra caso você tenha curiosidade, você chegar e criar esses testes, tá? Mas não se preocupe, se tiver alguma dúvida, você pode me mandar também, a gente vai fazer isso junto, eu vou postar esses resultados no GitHub também. Então, com isso, galera, a gente termina o nosso teste, na suite de teste no módulo de categoria, e agora a gente passa ali pro nosso módulo do CastMembers, e a gente vai aplicar o mesmo conceito pra melhorar o TestCoverage lá, tá bom? Então, eu vou ficando por aqui, pessoal, tá certo? Deixa eu mudar aqui minha tela. Eu vou ficando por aqui, eu espero que você tenha gostado dessa aula, que agora a gente finalizou um módulo, e a gente tá bem pertinho de finalizar já o segundo ali.

**[06:48]** Se ficou alguma dúvida, não deixa de me mandar, porque a sua dúvida é muito importante, tanto pra mim, quanto pra você, tá certo? É muito importante pra mim saber o feedback das aulas, me manda, me adiciona em todas as redes sociais, vitormlnk, pra que a gente possa ter uma conversa, pra que a gente possa interagir, tá bom? Eu espero que você tenha curtido, eu vou ficando por aqui, e eu vejo você numa próxima. Tchau, tchau.

---

← [Testes category edit](../m04-cast-members/f332-m04-a33-testes-category-edit.md) · [Testes cast create member](../m04-cast-members/f332-m04-a35-testes-cast-create-member.md) →
