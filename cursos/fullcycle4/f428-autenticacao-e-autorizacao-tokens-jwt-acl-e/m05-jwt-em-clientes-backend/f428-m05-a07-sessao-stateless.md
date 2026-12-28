---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes backend"
aula: 7
titulo: "Sessão stateless"
duracao: "13:58"
status: transcrita
conteudo_id: 15730
video_id: "67c3d448-9768-4e90-8a7b-705af3800677"
temas: []
---

# Sessão stateless

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes backend](f428-m05-jwt-em-clientes-backend.md)

← [Sessão e cookie - logout](../m05-jwt-em-clientes-backend/f428-m05-a06-sessao-e-cookie-logout.md) · [Overview de aplicação front-end](../m06-jwt-em-clientes-frontend/f428-m06-a01-overview-de-aplicacao-front-end.md) →

## Transcrição

**[00:00]** Nós podemos ter um outro cenário de seção e Cooke, porém é chamado de Session Stateless. É um cenário bem interessante. Muitas pessoas às vezes não pensaram que isso pudesse existir. Vamos pegar essa parte toda aqui e eu vou fazer a duplicação desse cenário. Então vamos descer aqui. Então vamos descer aqui, vamos chamar esse cara de... sem seção na verdade, claro que a gente está fazendo em português sem seção.

**[00:55]** Enquanto esse aqui de cima, a gente já viu que vai se guardar os tokens aqui, e até agora eu vou colocar como id cookie, id da sessão, é isso que a gente tem aqui. Vamos colocar tokens aqui. aqui, então, o cenário sem exceção é que eu não tenho justamente isso aqui, não tem exceção mais. Mas como que eu vou garantir que o usuário está de fato autenticado?

**[01:48]** Nós vamos depender apenas do cookie. E aí fica uma responsabilidade maior para o cliente. Então quando eu faço aqui a minha autenticação processual mesmo, Então quando eu faço aqui a minha autenticação processal mesmo, aqui nós vamos gerar um cookie, e esse cookie tem que ser assinado, para a gente poder ter uma segurança. Mas dentro dele vai ter todo o conteúdo que a gente precisa. Então, esse cookie assinado, ele sempre volta, porque o browser vai acabar enviando.

**[02:43]** Então, toda requisição que eu recebo para poder renderizar minha página HTML ali e tudo mais, eu pego, descriptografo esse cookie, porque eu tenho a chave secreta ali que eu fiz a assinatura, então eu extraio esses tokens, posso fazer verificação deles, se ele está válido, se a inspiração está ok, para poder fazer as minhas chamadas passando ele no header authorization. Mas olha que interessante isso, porque enquanto a sessão acaba me onerando em cenários de escalabilidade, porque se eu estiver trabalhando com sessão em memória, eu não posso ter réplicas dessa minha aplicação aqui.

**[03:34]** Eu vou ter que centralizar essa sessão, vou ter que colocar ela no banco de dados. Aí eu delego essa responsabilidade para um cenário externo, mas mesmo assim, toda vez que eu recebo a minha chamada HTTP, aqui a gente trabalha com o cenário de stateful. Só as informações da request não são simplesmente necessárias para que eu processe ela. Vou ter que me recorrer a um storage stack. Aí sim eu consigo criar réplicas. Mas agora, aqui com esse cenário, eu consigo replicar a minha aplicação client o quanto eu quiser. Porque quem é responsável por fazer o armazenamento é o browser.

**[04:24]** Toda vez que ela recebe uma chamada, ela analisa ali aquela request. Então, está tudo dentro da request. Obviamente, nesse cenário eu tenho flexibilidade imensa, mas aí eu perco rastreadibilidade desse cookie. Se eu quiser invalidar, eu tenho controle porque não está sobre alçado do servidor. Mas esse cenário aqui de session status ou sem sessão ele pode ser um cenário interessante também que pode tornar as coisas mais simples então analise se isso aqui não é suficiente isso aqui tem sido utilizado por algumas aplicações principalmente nesse contexto de aplicações server-side rendering com essas novas tecnologias de front-end. E eu tenho essa implementação pronta aqui para poder mostrar para vocês.

**[05:11]** Ela é idêntica, esse AppSessionStatus, ela é idêntica à anterior. A única diferença é que nós vamos usar uma lib chamada de IronSession, que vai permitir a criação desse cookie com esse conteúdo assinado, e sim a gente tendo lá os dois tokens aqui. Então quando você vê esse nome ironSession, eu estou criando a sessão, mas ela é dinâmica, ela fica ali naquele instante que eu recebi o cookie. Então eu tenho o nome do cookie, a chave secreta que precisa ter pelo menos 32 caracteres, o tempo de vida dessa sessão e o tempo de vida do cookie. São dois tempos de vida. O cookie precisa expirar antes da sessão, então tem esse "-60", para que ele possa fazer o controle e invalidar quando ele receber esse cookie.

**[06:02]** Então, tem aquela questão do secure, que deveria ser true se tivesse em produção com o HTTPS, o same-site strict, o HTTP only, para ele não ficar acessível lá no JavaScript, enfim, são configurações parecidas com a anterior, mas ele não tem seção nenhuma guardada, não precisa guardar em lugar nenhum. Então, essa seção vai ser armazenada aqui em uma variável, que eu especifiquei. Então, tem uma mudança na request apenas para tipagem, então, tem o tipo URLSession com os dois tokens que vão ser armazenados. Então, é isso. O que acontece? Aquele middle de proteção, a única coisa que vai mudar vai ser onde está a session, nós vamos procurar pelo stateless session.

**[06:57]** Inclusive aqui, posso até verificar se eu não tenho o refresh token também, aí eu deveria redirecionar inclusive aqui para o logout. Peguei o token, fiz a verificação, aquela mesma verificação, joguei o payload ali para o usuário. Se expirou, faz o refresh da mesma forma, pega a duplinha de novo, e aí eu faço esse save aqui, né? Cuidado que esse save, ele apenas está gerando um novo cookie. Ele não vai guardar, morreu aqui a resposta HTTP, foi enviada, totalmente perdido. Aí eu pego o payload de volta, né, e coloco ali o usuário, extraio da partida a duplinha de novo de novo. Pode ter mudanças e tudo mais.

**[07:49]** E a diferença em relação ao arquivo anterior, e aqui nós acabaríamos fazendo um save da sessão, mas o save é esse que está sendo feito aqui, inclusive com a watch um pouquinho diferente. Poderia até ficar depois aqui, não tem problema nenhum. Pode até ficar aqui. Beleza. Então tem o login, a mesma coisa. Os dois espaços, eles não mudam em nada a não ser o armazenamento da variável, toda vez eu tenho que fazer o save. Tem a parte aqui do protected, que para poder fazer aquela chamada para a API, eu tenho que pegar sempre do state of session, e a parte do logout faz o destroy, que na verdade aqui é só a remoção do cookie.

**[08:48]** Enquanto na outra aplicação, como a gente estava armazenando a seção na memória, se eu fizesse qualquer Ctrl S para poder salvar, eu perdia aquela seção, aqui eu posso fazer Ctrl S à vontade, porque eu dependo tudo do cookie que está no browser. Então vamos ver que divertido isso aqui. Olha só, vou fazer aqui um logout, e tenho que ver se de fato a minha aplicação está funcionando, inclusive até, só para lembrar que você faz um npm install iron session. Então eu tenho aqui o dev session status, eu acrescentei isso também aqui, para poder rodar esse outro arquivo.

**[09:37]** Vamos fazer a execução, ele está rodando aqui na porta. E eu esqueci de fazer uma coisinha aqui preciso fazer um redirect para o login se não, não adianta nada então a princípio eu não tenho nada aí quando eu faço o meu login, olha só aqui eu já tenho um conteúdo de sessão bem maior. Então, esse conteúdo está criptografado. Ele não é um JWT ou algo assim, ele é apenas um hash. E estou usando essa Iron Session porque ele já tem o modo dele de fazer essa assinatura, mas não precisaria dele, eu poderia pegar o próprio Node, a própria linguagem de programação e fazer esse hash.

**[10:25]** O negócio é que eu tenho que conseguir recuperar essas informações quando elas são enviadas, porque quando ele fez aqui o redirect para o protected, ele acaba no header cookie enviando todo o valor. enviando todo o valor. Então o servidor vai descriptografar e pegar sempre os tokens, fazer toda aquela movimentação. Então é por isso que eu posso justamente fazer o que um save a vontade que eu vou continuar logado. Porque está armazenado tudo no browser. E quanto maior for aquele password, mais difícil é de fazer essa criptografia. Essa informação aqui é segura, porque você vai fazer uma criptografia com um password muito grande que um Brutal Force vai ser muito custoso, vai se demorar tanto tempo que não vai valer a pena.

**[11:25]** A questão de risco é justamente isso que a gente vem conversando aqui durante o curso. Então, um logout da vida vai fazer simplesmente a renovação do cookie. Se eu remover o cookie, eu não estou mais autenticado. Ele vai redirecionar para o login de volta. Então, tem aquela questão de renovação também que eu já expliquei, que eu não preciso voltar aqui novamente. E aqui é o erro que ele tinha dado ali, que o token tinha expirado. Vamos só fazer um teste para ver se a gente consegue fazer uma expiração. Então, essa é a questão aqui. Eu não tenho, o servidor não tem controle sobre esse cookie mais, uma vez que ele gerou responsabilidade do browser.

**[12:12]** Então, eu tenho que avaliar a vantagem e desvantagem disso. Isso aqui é muito flexível, mas se eu precisar centralizar, rastrear, invalidar, o servidor não tem mais controle. Está tudo no browser. Depois de 30 segundos ele já vai fazer o refresh aqui para a gente. Esse aqui que a gente está trabalhando é a nossa aplicação. Em algum momento aqui ele tem que fazer o refresh. Vou tentar mais algumas vezes.

**[13:01]** Ele ainda... ele ainda agora sim ele deu aqui o expiry e olha lá está o refresh token aqui então as requests depois, até completar os próximos 30 segundos, ele não vai precisar fazer o refresh. Então, essa aqui é uma opção interessante. E aí, claro, muitas vezes a gente precisa da seção no servidor, enfim, a questão é que nós temos que entender que existem várias possibilidades, não somente um jeito de fazer essas coisas.

**[13:47]** Por isso que eu estou trazendo esse conteúdo aqui para abrir a sua cabeça em relação às possibilidades que se tem em você fazer a melhor escolha para o seu contexto.

---

← [Sessão e cookie - logout](../m05-jwt-em-clientes-backend/f428-m05-a06-sessao-e-cookie-logout.md) · [Overview de aplicação front-end](../m06-jwt-em-clientes-frontend/f428-m06-a01-overview-de-aplicacao-front-end.md) →
