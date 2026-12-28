---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT no backend"
aula: 4
titulo: "Separação do login e melhorias no tratamento de erros"
duracao: "09:43"
status: transcrita
conteudo_id: 15657
video_id: "dc41147a-8612-4a12-b48b-5b0344d92ef3"
temas: []
---

# Separação do login e melhorias no tratamento de erros

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT no backend](f428-m04-jwt-no-backend.md)

← [Validação do JWT](../m04-jwt-no-backend/f428-m04-a03-validacao-do-jwt.md) · [Expiração do token JWT](../m04-jwt-no-backend/f428-m04-a05-expiracao-do-token-jwt.md) →

## Transcrição

**[00:00]** Eu fiz algumas melhorias aqui na aplicação para que a gente possa separar, e é justamente isso que a gente está preocupado também, não só criar e usufruir dos conceitos de autenticação e autorização, mas fazê-los de uma forma bacana na nossa aplicação. Então, eu acabei criando um serviço de autenticação, a gente vai sempre colocando essas coisas na camada de serviço, e ela vai usar aqui o repositório do usuário lá, do type urm. Aqui embaixo tem a factory, que eu já tinha apresentado no user service, da mesma forma. Ela tenta criar a conexão ali, está usando o singleton, eu só vou ter uma conexão, independente do número de vezes que isso aqui é chamado, então não tem problema chamar várias vezes, está diluído pela aplicação afora. chamado, então não tem problema chamar várias vezes, está diluído pela aplicação afora. Então a gente pega aqui o repositório de usuário, toda vez que eu precisar do serviço de authentication, na verdade eu vou até mudar isso aqui, porque depois a gente vai ter um serviço de authorization, então para não confundir vou deixar dessa forma. Aí aquele login veio para cá, mas nós só recebemos e-mail e password, consulta se ali seu usuário existe, faz a comparação da senha.

**[01:16]** E aqui nós vamos trabalhar já com erros personalizados, porque algo que é muito ruim também é criar erros genéricos que depois para fazer esse tratamento se torna muito complicado para poder identificar qual é o erro e ficar se preocupando em como isso vai ser retornado lá pela API. Isso é da camada do Express. Então, se aconteceu um erro de comparação de seno, o usuário não existe, invalid credentials. E aí tem o generateAccessToken, que está separado. Inclusive é um método estático, ele não precisa de nada aqui da classe. E agora nós temos uma variável de ambiente para poder pegar ali a nossa chave secreta. Então aqui na raiz da aplicação tem um .env com o JWT secret.

**[02:08]** Ele é lido aqui no começo da aplicação por uma lib chamada de .env, que eu acabei importando aqui e ela está já instalada aqui no package.json, é só fazer um npm install ele tem install.env. Então eu tenho tanto o generateAccessToken quanto o verifyAccessToken também no método separado. Porque agora fica interessante na hora que eu faço aqui a verificação do token, eu chamo o serviço, tenho todos os detalhes dessa regra escondidos dentro do meu serviço e a parte do login fica muito pequena. Então eu crio aqui o meu serviço de autenticação, faço o login, me retorno o access token e eu retorno ele.

**[02:59]** Além disso, eu fiz algumas melhorias também no tratamento de erro. Como a Express trabalha com essa arquitetura on your style, sempre com os midders, a gente não precisa ficar fazendo um throw new exception, um error. Nós podemos passar o error para esse next, que eu estou continuando o processamento, que próximos midders podem ser executados. Então, passando o processamento que próximos midranges podem ser executados, então passando o erro para cá, como eu estou fazendo aqui se o token não foi provido, lanço esse erro de token not provided error caso contrário se deu um erro para poder fazer a inspeção aqui do token não conseguir verificar que ele é válido, então, invalid access token.

**[03:50]** Aí, isso aqui vai vir para cá. Eu posso simplesmente fazer aqui o tratamento nessa parte, delegando para ela. Então, por exemplo, se o token não foi provido, retorno um 401 com um token not provided. Na verdade, eu poderia até colocar eu tenho também o erro de InvalidAccessToken, que é aquele que está lá em cima, e o InvalidCredentials, que vem lá do serviço. Esse aqui eu tenho que importar, que ele estáidade, a gente não fica rateando, fazendo o tratamento de erros em vários lugares.

**[05:01]** A gente pode ver aqui também uma outra situação, deixa eu até mostrar os erros pra vocês. Em versões mais novas do JavaScript, eu gosto de trabalhar dessa forma, apesar que isso aqui não é um curso de JavaScript, mas eu só quero explicar porque que eu fiz aqui esses erros personalizados aceitando parâmetros dessa forma aqui. Eu posso passar a mensagem, parâmetros nenhum deles vão ser obrigatórios, eu posso passar a mensagem, os parâmetros nenhum deles vão ser obrigatórios, eu posso passar a mensagem ou as opções, porque às vezes aconteceu um erro, estourou um erro aqui por conta de token expirado, a gente vai falar disso depois. Então eu posso fazer um invalid access token error, passando a causa do erro, porque aí eu pego todo o histórico do que aconteceu e aí eu posso fazer algum outro tipo de tratamento, então pode ter vindo uma stack enorme de erros, aí eu não perco todo esse histórico, então isso aqui é em versões mais novas a gente já tem esse cause aqui pra poder fazer a nossa a gente já tem esse cause aqui para poder fazer o armazenamento desses erros.

**[06:10]** Eu quero fazer outra coisa também, acho que eu vou colocar isso aqui para cima, porque se eu tiver o erro, eu já posso sempre mostrar o erro que aconteceu e aqui ele vai acabar fazendo toda... ele faz um stringify aqui no erro details, justamente a gente está passando esse objeto aqui, né, então posso passar ele aqui para cima, mas se caso não entrar em nenhum desses ifs, eu retorno um erro 500 com internal server error. A gente pode até brincar agora com os erros que podem acontecer aqui no projeto. Ah, outra coisa também que eu fiz, eu peguei a pasta http, eu não estava achando legal aqui dentro da pasta source, mudei ela aqui para a raiz, para poder ficar melhor. Não faz parte da source, na verdade.

**[06:57]** Então agora, se eu fizer um login inválido aqui, ele deu invalid credentials e fez um crash. Ah, eu tenho que fazer outra coisa também. Além disso aqui, essa partezinha, como ela pode lançar um erro, então aqui eu pego o erro e faço um next nele. Eu posso receber mesmo nas rotas, esse parâmetro next não é obrigatório passar ali, mas eu posso usar ele aqui. Então agora se eu passar inválido, inválido de credentials, porque é nosso erro global que está fazendo o tratamento. Também vindo aqui, que eu tenho um token válido ainda, mas a gente pode colocar alguma coisa assim, invalid access token, ou se eu prover qualquer coisa aqui, ele tem que dar aquele token not provided.

**[08:07]** Na verdade aqui eu tenho que tirar authorization fora. Pronto. Agora nós podemos fazer várias coisas interessantes durante as próximas aulas. Nós vamos construir muita coisa vendo como como funciona todo esses conceitos de autenticação envolvendo JWT, depois vai envolver também autorização, então essa organização aqui vai nos ajudar bastante. E como fica o comit das aulas? Então eu não preciso mais dessa parte, dessa parte, inclusive na última aula, não sei se vocês lembram, ele estava mostrando uma parte aqui que ele estava tentando reescrever o header novamente. Era exatamente porque a gente, no momento de não conseguir fazer a expressão do token, ele determinava que a response, mas eu não tinha o return aqui. Aí ele fazia o next e tentava escrever outras coisas no head. Uma vez que eu já escrevi a resposta definitiva, aqui eu já enviei ela, não posso fazer outras coisas. Então, return aqui, para que ele passe o processamento lá para o tratamento de erro e retorno.

**[09:25]** Aqui só vai acontecer se o processamento deu totalmente correto, ou também se eu quisesse até passar esse next para cá também não tem problema. Mas também tem o commit, você pode acompanhar todas as mudanças que eu fiz, mas todas estão descritas aí na aula.

---

← [Validação do JWT](../m04-jwt-no-backend/f428-m04-a03-validacao-do-jwt.md) · [Expiração do token JWT](../m04-jwt-no-backend/f428-m04-a05-expiracao-do-token-jwt.md) →
