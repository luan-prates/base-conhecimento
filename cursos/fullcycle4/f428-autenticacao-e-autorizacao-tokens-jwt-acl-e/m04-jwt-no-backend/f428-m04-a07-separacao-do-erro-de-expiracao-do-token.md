---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT no backend"
aula: 7
titulo: "Separação do erro de expiração do token"
duracao: "06:29"
status: transcrita
conteudo_id: 15660
video_id: "293e0bec-3679-4756-bd60-744eee5cc103"
temas: []
---

# Separação do erro de expiração do token

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT no backend](f428-m04-jwt-no-backend.md)

← [Renovação de tokens JWT](../m04-jwt-no-backend/f428-m04-a06-renovacao-de-tokens-jwt.md) · [Subject claim](../m04-jwt-no-backend/f428-m04-a08-subject-claim.md) →

## Transcrição

**[00:00]** Agora que nós temos a nossa dupla de tokens, access token e refresh token, entendemos que um é usado para acessar a API e outro para poder renovar o acesso, vindo uma nova dupla novamente, vamos ver sobre o retorno dos erros, porque isso é importante. Claro que aqui eu estou mostrando no JavaScript e outras linguagens têm outras formas de trabalhar com tratamento de erros, mas a gente tem aqui uma resposta ruim. Por exemplo, se esse token de acesso estiver inválido. Vai pegando vou fechar todos os arquivos aqui chegando aqui na API de Users, vamos ver se eu consigo criar um novo usuário. Consegui, aqui já está, eu não consigo acessar mais, né, nem aqui.

**[01:14]** Esse invalid access token poderia ser mais utilizado como uma mensagem que você mandou um token no formato inválido, ele não tem as três partes, ou não é nem de longe o token JWT, mas quando ele expirou é importante mostrar que ele expirou. Inclusive eu poderia ter um erro mais formatado, mas aí seria questões mais em como que a gente construiria uma API REST, mas como que a gente poderia pegar esse erro de expiração aqui? Porque qualquer erro que está acontecendo, eu já estou jogando ele para o Invalid Access Token Error. Eu posso pegar esse erro e ver se ele é da instância JWT.

**[02:07]** Acho que agora eu não tenho a lib mais aqui em cima. Então, eu tenho que importar. From jwap tokens. Cadê o midware? Aqui. Tem o token expired error. Então, se foi erro de expiração que estourou, não foi nenhum erro que nós programamos, aqui eu faço um next, dá até para fazer assim, um return direto, para poder ficar um pouco melhor, eu já faço aqui um return new next new token expired error.

**[02:57]** E aqui eu passo a mesma coisa da causa, para que eu mantenha o erro original. Só que esse carinha aqui que ele está importando tem que ser o nosso. A gente tem que criar um novo aqui. Eu já tenho esse erro pronto. Vamos colocar ele aqui embaixo. Esse aqui é o nosso. Pronto. Então agora, quando eu fizer aqui a minha chamada, olha a diferença. Ele já deu um internal server error, que faz com que eu tenha apenas que fazer mais um if.

**[03:48]** Obviamente tem maneiras melhores de fazer esse tratamento para não ficar acrescentando esse emaranhado de ifs aqui, mas não é o nosso objetivo do curso ficar se importando com esses detalhes. com esses detalhes. Então aqui é mais uma vez o 401 com um JSON message token expired. Então agora quando eu fizer a chamada, aí o retorno já é totalmente diferente. Então eu posso fazer isso também, pegar aqui essa parte, e colocar aqui no RefreshToken, porque às vezes o RefreshToken também pode ter sido expirado.

**[04:42]** inspirado. E aí, da forma que nós fizemos aqui aquela questão da causa do erro, é interessante porque está vendo que a causa, token expired error, ele mostra que a mensagem, isso aqui é do próprio JWT. Agora, tem alguma coisa que ainda está escrevendo no header? Deixa eu identificar ela aqui. Está indo para o 500, provavelmente não coloquei return aqui. Vamos lá para baixo. Aqui faltou. Eu não posso ter duas escritas porque ele entrava no if aqui era executado também então, eu tenho todo o detalhe esse aqui é o nosso erro com a mensagem, aí tem toda a stack porque é importante que a gente entenda o cerne de tudo que aconteceu mostrando-se todas as linhas e tudo mais.

**[05:47]** Então é muito importante fazer esse tratamento diferenciado, quando o token não foi passado, quando o token é inválido, quando o token é expirado. A gente precisa deixar isso muito bem claro para os nossos usuários. Aqui quando nós estamos aqui já fazendo o Invalid Refresh Token, então por isso que nós não necessitamos fazer o disparo dele aqui, porque eu só vejo se é expirated que eu quero mudar o erro. Caso contrário estoura e vai aqui para o tratamento global.

---

← [Renovação de tokens JWT](../m04-jwt-no-backend/f428-m04-a06-renovacao-de-tokens-jwt.md) · [Subject claim](../m04-jwt-no-backend/f428-m04-a08-subject-claim.md) →
