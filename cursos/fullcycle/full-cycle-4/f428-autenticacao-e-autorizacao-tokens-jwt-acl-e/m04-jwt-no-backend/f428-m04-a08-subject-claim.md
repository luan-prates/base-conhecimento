---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT no backend"
aula: 8
titulo: "Subject claim"
duracao: "11:33"
status: transcrita
conteudo_id: 15661
video_id: "87ee98f8-65b8-4450-b74d-f0b0e05357a0"
temas: []
---

# Subject claim

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT no backend](f428-m04-jwt-no-backend.md)

← [Separação do erro de expiração do token](../m04-jwt-no-backend/f428-m04-a07-separacao-do-erro-de-expiracao-do-token.md) · [Algoritmo none](../m04-jwt-no-backend/f428-m04-a09-algoritmo-none.md) →

## Transcrição

**[00:00]** Você deve ter observado que a gente não utilizou em nenhum momento o ID do usuário. Eu posso colocar o ID do usuário aqui no payload? Sim. Nós podemos chegar aqui no nosso serviço de autenticação. Quando eu for aqui gerar o JWT, o Refresh Token, eu posso passar o ID. É igual a User IDId sem problema nenhum. Porém, nós já temos um headstartClient que já faz essa função que é o subject. Lembrando que a gente está manifestando o Client Redundante. Nós estamos trazendo esse Climber aqui como uma forma de fazer o token JWT demonstrar mais confiabilidade nas suas informações.

**[00:55]** Ele não é obrigatório. Mas eu posso passar aqui o subject que representa quem é o dono do token, para quem esse token está sendo gerado. É para o usuário ali, admin, admin.user.com. O subject, por padrão, é uma informação string. E essa informação deve ser uma informação que identifica aquele usuário, uma informação que vaiifica aquele usuário, uma informação que vai identificar ele em detrimento de outros. Ah, eu poderia colocar aqui o admin.com, o e-mail dele? Sim, desde que o e-mail no seu sistema não seja alterável, porque vão ter sistemas que o usuário pode mudar o e-mail. Então, isso gera problema nesse conceito. Seria mais adequado nós colocarmos aqui o id, no caso como o id é um número no JavaScript, é só fazer uma concatenação aqui com o string vazia.

**[01:58]** Então, vamos passar aqui para o RefreshToken também, No Refresh Token nós podemos ter essa informação. Mas às vezes, se você estiver usando um ID autoincrementado do banco de dados, expor ele aqui no Subject pode não ser legal. Então, a gente acaba tendo um outro tipo de ID único, como um UUID, ou um outro ID que seja único, que pode ser passado aqui também. Então, lembre-se desse detalhe sempre. Vamos fazer agora a geração de um novo par de tokens.

**[02:46]** Acho que eu não estou rodando a minha aplicação. Pronto. Agora, ao gerar, vamos inspecioná-lo aqui. Na verdade, eu não consegui copiar. Agora foi. Então está aqui o nosso 1 em formato de string. Então quando eu usar esse token para poder acessar a API, nós vamos ver que no payload, esse subject está lá também, além do issuedAdd, que já é padrão aí que o JSON WebToken está criando.

**[03:42]** o JSON Web Token está criando. Então agora eu tenho essa informação do ID do usuário. Fica bem legal para poder fazer a recuperação dele. Se eu quiser fazer a recuperação dele aqui no meu midware, por algum motivo eu posso, para poder colocar as informações no objeto de request. Mas também, naquela parte do Refresh Token, lembra que eu tinha falado que a gente ia acabar mexendo? Então agora aqui nós vamos ter o subject que é uma string, é importante colocar aqui string da forma que nós estamos trabalhando e aqui também que ele é uma string. Então aqui agora eu posso fazer a consulta do meu usuário pelo id. apesar de eu ter colocado...

**[04:49]** O que está faltando? Verify Refresh Token... Ah, aqui! Essas informações todas, elas vêm para cá. Deixa eu ver aqui de cima também, eu tinha colocado errado. Importante colocar a tipagem correta, poderia até criar um tipo novo, para não ficar duplicando a linha. E aqui eu converto ele para inteiro novamente. Então se eu não tiver usuário, vai que o usuário não existe mais por algum motivo ou algo assim, eu posso fazer um not found error tornar isso aqui melhor então eu tenho not found error no mesmo estilo e aqui a gente faz um try new exception, melhor, new found error, estou pensando em outra coisa, passando um message user not found.

**[05:58]** E esse erro aqui é diferente, aproveitando e falando um pouquinho do REST, porque quando eu tenho um erro desse tipo, meu status code vai ser diferente. Aqui vai ser 404, então aqui eu coloco not found error e aqui eu posso passar a própria mensagem do erro error. error.message ótimo então já estamos utilizando esse sub, vendo como que é importante, mas também aqui. Vamos supor que a gente tenha uma outra rota, colocar assim get, eu não tinha colocado barra protected, então aqui eu recebo rec res e aí nós podemos querer pegar aqui a instância do usuário autenticada, obviamente eu consegui pegar isso com o e-mail, mas estou aproveitando o ensejo com o subject, então

**[07:39]** aqui eu posso pegar o meu serviço de usuário, await create user service, aí isso aqui agora tem que ser um async, vou usar um await, eu pego aqui o meu usuário, faço um await userService . findById passando o mais payload sub. Porque eu tenho que converter ele para inteiro sempre. Então, uma vez que eu tenho esse usuário aqui, eu posso colocar usuário melhor, hackUser é igual a user.

**[08:26]** Aí aqui tem a questão do TypeScript, porque ele vai falar que o objeto hack não tem esse usuário aqui, mas aí eu posso mudar de página, eu não quero entrar em detalhes disso, mas aqui em cima eu vou criar uma robótipes com uma pastinha express e eu já tenho o código disso aqui pronto. Isso aqui é apenas um override da tipagem do REC do express. Então estou falando, isso aqui vai entrar depois, isso aqui é spoiler, mas estou falando que aqui eu tenho o usuário com as informações ali, o id, nome e e-mail. Então agora ele vai ter que sumir depois que eu tenho que mexer no test config.

**[09:23]** Então aqui eu já tinha, na verdade eu já tinha colocado a informação, mas também pode ser que ele tenha que reiniciar aqui o VS Code, acontece quando você faz a tipagem pela primeira vez. Ah não, o que está certo é que ele está falando que eu não tenho só essas informações em user. Na verdade eu posso colocar aqui que é do tipo user, que eu coloco só type e aí resolve o problema. Aí eu coloco aqui que eu tenho certeza que eu tenho esse usuário, que eu acabei de manipular ele aqui, preciso fazer a consulta, então aqui na parte de protected, a gente faz um res json passando o Hack User, obviamente aqui vai retornar já todo o usuário, então eu posso manipular, passar para a minha camada de serviços, fazer o que eu quiser.

**[10:22]** E tinha um detalhe que eu tinha negligenciado aqui, depois que eu acrescentei esse Hack User, eu tenho que continuar passando o Next aqui, senão o Node vai ficar eternamente esperando uma decisão. Como eu não coloquei Next, ele fica preso nesse middleware até que ele crash. Na verdade, ele vai acumulando as requisições até crashar. Então vamos fazer aqui uma nova chamada. Aqui agora com o barra protected que eu acrescentei, eu vou acrescentar o meu token e está aí o meu usuário. Então é assim que a gente faz, isso seria semelhante em qualquer aplicação, independente da linguagem de programação.

**[11:09]** Alguns frameworks vão ter serviços que você pode colocar o usuário, alguns já vão permitir que você tenha um user direto, você acaba colocando, enfim. Só para contextualizar agora o uso desse sub. E agora nós temos um token que fica bem bacana, já temos aqui três climbs sendo utilizados.

---

← [Separação do erro de expiração do token](../m04-jwt-no-backend/f428-m04-a07-separacao-do-erro-de-expiracao-do-token.md) · [Algoritmo none](../m04-jwt-no-backend/f428-m04-a09-algoritmo-none.md) →
