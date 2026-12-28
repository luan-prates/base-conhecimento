---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 19
titulo: "Acrescentando autorização no payload do JWT"
duracao: "15:08"
status: transcrita
conteudo_id: 15804
video_id: "6808375e-e07e-48fd-8d98-71a8866536a5"
temas: []
---

# Acrescentando autorização no payload do JWT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Exemplo com ACL e banco de dados](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a18-exemplo-com-acl-e-banco-de-dados.md) · [Sobre este capitulo](../m09-seguranca-e-boas-praticas/f428-m09-a01-sobre-este-capitulo.md) →

## Transcrição

**[00:00]** Uma vez terminado a parte de implementação com os três modelos de autorização que nós usamos, vamos falar da relação da autorização com o token JWT. Nós podemos pegar aquele modelo de autorização e jogar dentro do token, permitindo que as aplicações clientes, sejam elas back-end ou front, utilizem aquelas regras também. Então, nós vamos chegar aqui no Authentication Service e essas regras de autorização podem ficar apenas no Access Token como pode ficar no Access Token e no Refresh Token. Então, pegando aqui o caso do Generate Access Token, nós vamos receber aqui também as permissions.

**[00:45]** Se eu colocar N, eu não quero definir nenhuma tipagem para isso aqui, então eu coloco aqui permissions. Essas permissions então são public clients. A gente poderia chegar em um ponto que não vai ser abordado no curso, de ter permissões específicas para determinados sistemas. A gente poderia segmentar essas permissões aqui para o sistema front, ou qualquer outra aplicação. Então, entraria lá naquele conceito do private climbs, que aquelas informações só fazem sentido para uma aplicação específica, as outras vão acabar não utilizando. Então agora aqui no Access Token, na geração dele, nós vamos passar as permissões.

**[01:38]** Nós conseguimos extrair as permissões pegando as habilidades. Então uma vez que eu tenho aqui o usuário, vou fazer um define abilityFor passando o user que eu tenho ele, então aqui eu tenho a habilidade. Da habilidade eu consigo pegar as permissões que são as variáveis rules vou chamar ela de permissions assim então essas rules aqui vão ser exatamente essas regras que estão definidas aqui.

**[02:28]** Então, eu passo para cá e agora, ao testar o novo login, ele deu um erro aqui na authentication service que ele deu na linha 33, 906, aqui também no refresh token, então aqui também no RefreshToken, então aqui também nós vamos ter que pegar essa parte e passar para cá. Ok. Aqui na verdade eu não preciso mais desse login, deixa eu desativar ele aqui e deixar comentado.

**[03:31]** Então vamos fazer um novo plugin, a gente vê que o token de acesso vai cada vez crescendo mais, vamos inspecioná-lo no JWT.io. Então, JWT.io. Então, no JWT.io, eu até peguei uma interface antiga, deixa eu reduzir um pouquinho mais, tá aqui ó, manage all. Vamos pegar o login de um professor. Aí que nós já temos mais condições.

**[04:18]** E claro que aqui poderia ter um risco, se eu começasse a compartilhar IDs dos recursos, IDs autoincrementados não seriam legais para estarem aqui, então eu trabalharia em conjunto com o UUID ou alguma outra coisa, eu não usaria esses IDs autoincrementados, mas aí já é outra seara a gente tem que sempre lembrar que no token JWT as informações são públicas qualquer pessoa consegue capturar. Então, na verdade, esse rules que está aqui é uma informação que já vem um objeto prontinho para que a gente use aqui um Pact Rows eu importo ele lá no Castle então eu tenho que mexer aqui também para que ele coloque no formato sem surpresas ali vamos coloque no formato sem surpresas ali. Vamos pegar o professor que vai ser melhor, que tem mais coisas.

**[05:35]** Então vamos lá. Aqui. Então ele está colocando um array e aí eu tenho um array com todas as permissões. Isso aqui seria uma forma de colocar também, que isso aqui até ajuda na hora que eu for usar essas permissões direto sem consultar do banco. usar essas permissões direto sem consultar do banco. E aí está uma outra vantagem de colocar essas permissões aqui no payload. Vamos imaginar que até agora, no app.ts, eu aplico aqui o defineability for utilizando o usuário, que o defineAbilityFor utilizando o usuário, que vai pegar lá as permissões e também consultar o banco de dados, por causa da ACL que nós criamos.

**[06:37]** Mas se eu estou colocando essas permissões no payload, elas podem ser usadas por outras aplicações, e esse token é seguro, eu posso confiar nessas permissões que estão vindo do token. Então, olha só o que a gente pode fazer. Vou chegar aqui em permissions. E vou ter uma outra opção para poder definir essas habilidades, não somente do usuário, mas das regras. Então eu passo as regras, monto o builder das habilidades. E aqui eu faço unpack rules que aí ele vai converter e eu jogo aqui pro builder depois, na verdade aqui eu já tenho a instância da habilidade eu só faço o update, esse update permite que eu acrescente regras depois da habilidade estar pronta e aí eu retorno então eu posso fazer aqui, ao invés do Hack Ability, eu vou utilizar a outra opção que é o from pegando de payload permissions.

**[07:52]** Aí eu posso colocar no verify que eu vou ter essas permissions aqui que vai ser um nArray. Na verdade vai ser dessa forma aqui também. Pronto. Agora aqui não tem mais erro nenhum. Agora eu sou mais eficiente porque eu não preciso mais consultar o banco de dados, eu posso confiar no próprio token. E vamos brincar agora com as chamadas. Está aqui o admin, teacher1, teacher2. Então na hora de criar um curso, eu consegui criar o curso.

**[08:39]** Se eu tentar fazer aqui um teacher1 access token na hora de criar, ele está dando a permissão. Vamos ver se eu fiz exatamente de forma correta aqui, mas aqui eu acho que está certo. Ok. Eu não deveria ter permissão para poder criar.

**[09:31]** E é justamente nessa mudança que aconteceu alguma coisa. Tá. Vamos voltar aqui para o app. Aí eu passei as luzes para cá. Vamos fazer um console.log de Hackability. essa permissão aqui. Vamos ver se não é algum furo da nossa aplicação. Eu vou comentar esse aqui, vou deixar o outro.

**[10:20]** Então, deixa eu fazer o login novamente. Então, deixa eu fazer o login novamente. Então é algum furo nosso aqui no Cursoservice. Se eu tiver habilidade, se eu não tiver habilidade de criar curso. Aqui, na verdade, Tivemos a habilidade de criar curso. Aqui na verdade foi até bom que é falta de passar habilidade na criação. Foi até bom que eu vi isso aqui. Na verdade aqui vai ser ability, hackability. Fizemos o debug e a correção na aula. Então, ótimo.

**[11:10]** Vamos fazer aqui então, criação dos tokens, ok. Aí eu posso criar o meu curso. Olha, eu não posso mais. Agora, com admin eu vou criar o curso com a id 2. Isso que veio aqui. Então, consigo acessar aqui o curso 2 com o professor 2? Não. Mas com o professor 1 sim, que ele está autorizado. O curso 1 que o professor 2 sim que ele está autorizado. O curso 1 que o professor 2 consegue acessar. Da forma que estava, eu consegui acessar o outro curso, e na hora de fazer a atualização, eu consegui fazer a atualização, no curso 2 não, se eu passar para o teacher 2 sim.

**[12:04]** Então, pronto. Ele carrega sempre agora, sim. Então, pronto. Ele carrega sempre agora do token. Então, olha que interessante. Aí nós temos que entender o contexto. Nem sempre esse cenário, ele vai resolver todos os problemas, porque, às vezes, o sistema é tão grande, a gente pode ter um permission aqui que são tantas opções e esse token JWT vai se tornando inviável porque o token aumenta tanto de tamanho que isso influi nos dados que são trafegados ali em toda chamada que está sendo feita e às vezes eu até retorno um novo token que tem algumas aplicações que fazem assim na resposta, e aí aumenta-se a latência, são dados da requisição e da resposta que estão sendo aumentados.

**[12:54]** Então, vão ter muitas aplicações que acabam não colocando a autorização no token por conta disso, ou às vezes somente algum pedaço. conta disso, ou às vezes somente algum pedaço. E aí, a aplicação cliente, no momento que ela quer acessar essas permissões, teria esse outro endpoint para ela poder buscar, ela faria cache, enfim. Mas, nesse caso aqui seria interessante, porque eu não fico onerando o banco de dados mais, mas da forma anterior também, se eu quiser trabalhar com ela não colocando as permissões no token, posso trabalhar com o cache, para que eu não fique definindo essas habilidades sempre em toda chamada que eu tiver, eu coloco ali com o LRU, olhando sempre a última utilização, os mais utilizados vão permanecer, os mais antigos vão sendo removidos, porque também eu não posso criar um cache infinito, isso também tem que olhar a partir do número de usuários.

**[13:56]** A gente tem que analisar as estratégias em relação ao contexto. Então, tem o tamanho das permissões, o número de usuários, como que eu tenho que fazer aqui para poder manter as minhas chamadas eficientes. Mas é muito legal ter isso aqui. Imagina que lá no front-end como você não tem aqui a permissão de criar, aí o botão de criar pode ser desativado, pode não aparecer para o usuário. E aí você cria ali, por exemplo, seu front-end já usando essas regras de autorização. E mantendo o mesmo padrão com o back-end. Então, pessoal, fechamos a parte aqui de autorização e conseguimos fazer algo bem bacana, fazendo a resposta de várias dúvidas que com certeza você tem para as suas aplicações se você já desenvolvia se você até já implementou alguma coisa, tenho certeza que isso aqui esclareceu e abriu a mente em relação a diferença de autorização para autoindicação, os modelos e como implementar isso de uma forma sustentável nos nossos sistemas

---

← [Exemplo com ACL e banco de dados](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a18-exemplo-com-acl-e-banco-de-dados.md) · [Sobre este capitulo](../m09-seguranca-e-boas-praticas/f428-m09-a01-sobre-este-capitulo.md) →
