---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes backend"
aula: 5
titulo: "Sessão e cookie - renovação dos tokens"
duracao: "14:23"
status: transcrita
conteudo_id: 15728
video_id: "0719d0a9-d290-4e7e-8cd3-e8b97c66fca2"
temas: []
---

# Sessão e cookie - renovação dos tokens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes backend](f428-m05-jwt-em-clientes-backend.md)

← [Sessão e cookie - processo de login](../m05-jwt-em-clientes-backend/f428-m05-a04-sessao-e-cookie-processo-de-login.md) · [Sessão e cookie - logout](../m05-jwt-em-clientes-backend/f428-m05-a06-sessao-e-cookie-logout.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre o processo de renovação do token de acesso nessa aplicação de sessão em cookie. Nós já vimos que o que garante a princípio que o usuário está autenticado é a geração da sessão no servidor e do cookie lá no browser. Então, a princípio, quando chega aqui, ok, eu tenho essa sessão, chega aqui, ok, eu tenho essa sessão mas aí, eu acrescentei a verificação do token que eu já tinha falado pra vocês, é importante que se delimite aqui o algoritmo, depois a gente vai falar de um ataque se eu não delimitar esse algoritmo aqui poderia acontecer, um ataque de RSA256, HS256 mas aqui eu sempre garanto RSA256 as HS256.

**[00:50]** Mas aqui eu sempre garanto que o token de acesso, eu já verifiquei que ele existe, se ele não existir, ou se o first token não existir, ele vai ser retornado para o login. Esse token tem que estar válido. Tem que considerar que o usuário pode não estar trabalhando com a minha aplicação, a minha aplicação não é muito dinâmica, ou seja, aplicação multi-page, application convencional, o usuário fez o login, aí ele está mexendo com outras coisas no computador, aí quando ele volta daí um tempo, pode ser que aquela sessão que está armazenando aquele token, dependendo do tempo de vida do token, meu token já expirou. Então, se isso aqui, dezebra, a gente já viu que vai cair no catch, então, se eu vejo que é o erro de expiração, inicio o meu serviço de Client Token Based HTTP e faço um Refresh Token, que é justamente essa operação aqui. Se eu não tiver o Refresh Token, então eu falo que, inclusive isso aqui está errado, no RefreshTokenAvailable.

**[02:09]** Aí eu passo o RefreshToken, inclusive aqui eu tenho que passar o RackSessionRefreshToken. Eu tinha mudado aqui por algum motivo. Então, ele vai fazer aqui o processo de enviar aquele bar RefreshToken passando esse RefreshToken. aí se aconteceu qualquer problema por precaução aqui nessa minha classe eu faço um clear token que vai jogar nul nos dois, para que eu não continue reusando por algum motivo, mas se deu certo eu vou lá e jogo o meu token de acesso aqui e tenho que jogar também o meu RefreshToken.

**[03:15]** Aqui. Eu tenho uma nova dupla de tokens. Então, depois que eu fiz esse do RefreshToken, que eu poderia inclusive até retornar os tokens se eu quisesse, aí aqui eu vou ter que mudar a tipagem para tokens, eu salvo eles novamente na minha sessão. E só depois de eu tiver o sucesso do salvamento é que eu faço um next, que o meu processamento vai continuar. Então isso aqui vai ser executado, na verdade esse catch vai ser executado de tempos em tempos. Isso depende do seu tempo de vida do token. A gente pode até ver aqui um update para ver como ele vai se comportar.

**[04:10]** Na verdade estava errada a informação, agora eu fiz aqui o login, daqui a pouco o token vai expirar porque ele está com expiração de um minuto, a gente pode ver se ele vai fazer o refresh corretamente aqui. Essa aqui é a nossa vou até colocar aqui, off server e aqui session e cook daqui a pouquinho a gente vai ver que ele faz o refresh depois para poder acessar o barra protected. Então, esse aqui seria um lugar para que eu possa renovar, mas eu posso também, em toda chamada que eu fizer, por isso que eu fiz esse make request aqui, para receber essa informação de requires-alpha, eu requero que essa chamada seja autenticada.

**[05:08]** Então, primeiro, verifico se eu tenho o token de acesso, se eu não tiver, vai estourar um erro. E aí eu tenho esse método estático para poder verificar se ele está expirando. Então, eu pego o meu token e decodifico ele. Aqui eu estou usando o A2B, que pode ser usado para o JavaScript pego o payload aí eu multiplico aqui para milissegundos para poder fazer a minha verificação tenho a data corrente então data até expiração vai ser em milissegundos menos a minha data corrente, porque esse date now aqui eu consigo pegar o timestamp. Então eu vejo se a data, o tempo até expirar é menor ou igual a 30 segundos, a ideia é essa. Então eu já, eu não deixo ele expirar para ter alguma chamada que vai ter um erro de expediçãoçar uma chamada HTTP.

**[06:06]** Eu já faço a minha renovação. Então essa aqui é uma lógica de se antecipar. Então aqui eu já faço o Refresh Token. Então na hora que eu atualizar aqui, por algum motivo, ele não tem Refresh fresh token avaliado, provavelmente eu coloquei errado aqui. Vamos fazer o login novamente. Ou ele quebrou totalmente? Acho que ele quebrou, preciso fazer um save. Aí pronto, voltou. Bato essa seçãozinha aqui.

**[06:55]** Então pronto. Então sempre me antecipo E ainda depois se eu receber Um 401 como eu tinha explicado na última aula Eu poderia verificar ainda Se é um erro somente do tipo Token expired, porque senão eu não preciso fazer Uma retentativa Aí isso aqui já deveria Me lançar Aqui um erro, que eu nem fiz esse tipo de tratamento Mas a gente já viu como fazer isso Já entendeu a lógica Se eu tiver um erro desse tipo aqui Deveria me desencadear que eu nem fiz esse tipo de tratamento, mas a gente já viu como fazer isso, já entendeu a lógica. Se eu tiver um erro desse tipo aqui, deveria me desencadear a destruição da sessão. Inclusive, eu até fiz essa parte aqui abaixo. Se eu tentei verificar o token e não deu certo, não é erro de expiração, eu faço um destroy e retorno para o login.

**[07:49]** Em qualquer lugar aqui da minha aplicação, eu poderia até mesmo criar um ponto de tratamento global para que eu retorne o usuário para o login, destruindo a minha sessão se aconteceu alguma coisa de errado, eu não consegui nem fazer o refresh. Então, vamos fazer aqui a atualização. Vamos fazer aqui a atualização. Tem algum errinho Tem algum errinho, que ele não está conseguindo ter o refresh token. Vamos dar uma olhada. Aqui, ó. Aqui faltou. Eu achei que eu tinha passado. Tinha que passar ele aqui, senão ele não vai conseguir fazer o refresh. Nesse caso aqui até o access token não é necessário.

**[08:45]** Vamos fazer aqui o login novamente, aí daqui a pouco a gente faz um novo teste. Então tem vários modos da gente trabalhar com esse refresh, vários momentos que a gente poderia colocar. O ponto é você entender o momento. Eu vejo que aqui no middle é muito importante, antes de cada chamada também é importante, e depois de cada chamada, quando você recebe um 401 e o token é expirado também é muito importante. Mas você pode ter cenários, por exemplo, que você tem múltiplas chamadas sendo feitas ao mesmo tempo. Vamos supor que esse serviço aqui poderia ser até um single toda vida. Aí eu poderia ter múltiplos Refresh Tokens daquele usuário em si ali dá pra gente poder centralizar se eu já estou fazendo Refresh Tokens, deixa eu esperar pra poder ver se deu certo, se não deu certo, eu não preciso retentar outro, enfim aí seriam várias melhorias pra tornar esse serviço mais eficiente.

**[09:49]** Beleza, acho que já deu tempo aqui, então eu tenho aqui todos os dois ali, vai dar para ver o log, e por algum motivo, ele não consegue... pera aí, eu passei errado aqui, né? Aqui o access token, na hora que eu estou fazendo o refresh, eu verifico o refresh token que o seu não tem, mas aqui até que ele não dê o erro. Eu vou verificar exatamente qual é o problema. O problema era porque quando eu faço o refresh acabou acontecendo o erro exatamente nessa linha aqui e eu não tenho o Rack User estabelecido.

**[10:40]** Então eu tenho que estabelecer ele aqui, eu posso fazer o decode eu já tinha falado dele, que ele não faz a verificação do token, ele só faz o... Ele vai fazer ali o base64 decode do payload, então eu tenho que jogar aqui ele novamente, porque o erro que estava acontecendo é que como o usuário não estava estabelecido ele tentava pegar o name de undefined, que era esse valor que não tinha estabelecido ele aí ele acabava dando um erro. Agora a gente pode ver aqui eu fiz um save isso até é um costume porque quando a gente está trabalhando com sessão, pelo menos em desenvolvimento, a gente acaba armazenando em arquivo, aqui está sendo armazenado apenas na memória então toda vez que você salva que a gente acaba armazenando em arquivo, aqui está sendo armazenado apenas na memória.

**[11:31]** Então toda vez que você salva, ele vai matar o servidor aqui da aplicação da sessão, da outra aplicação também, mas a sessão vai ser quebrada. Então na hora que você fizer isso, mesmo que você esteja autenticado, ele vai voltar para a tela de login de novo. Inclusive até uma outra coisa que eu fiz, nos lugares que estava redirect para login, eu posso até colocar redirect para logout, porque no logout eu estou forçando a seção ser destruída também. Então, até aqui nesse session destroy, eu poderia fazer um res redirect para logout. Aí ficaria menos código. Aqui se eu tentar fazer na hora que eu renovei, se eu não conseguir, faço também para logout.

**[12:21]** Então quando eu salvei ele quebrou tudo de novo. Vamos fazer aqui o login. Agora eu não posso fazer um save em momento nenhum para poder fazer esse teste. Aí o Protected conseguiu pegar a informação lá da API, e a gente já vai ver funcionando o refresh. Foi bom ter colocado aqueles logs das requests porque a gente sabe quando está ok. Continuando a fazer as chamadas aqui, por enquanto, aqui eu não recebi nada de refresh, aqui também ele não fez nada de refresh e como não teve mudança nenhuma lá na API, Não teve mudança nenhuma lá na API, acaba se retornando um 304, que é o not modified, que acaba ajudando que a gente não tem que trafegar os dados de novo.

**[13:15]** Isso é a implementação do próprio Express. Vou fazer mais alguns aqui. Isso é bom ser lembrado, porque às vezes você pode ficar... aqui já aconteceu, tá vendo? Aqui o refresh. Agora eu posso fazer novas chamadas. A gente vai ver que essas chamadas, elas não desencadearam em refresh. Aqui eu não consigo ver o refresh, tem que ser no offset estou fazendo novas e eu tenho que lembrar que antes de 30 segundos de expirar que ele faz o refresh não preciso esperar um minuto também daqui a pouco a gente vai ter outro refresh aqui então se lembre desses detalhes para você não achar na hora que você testar a aplicação que, poxa, o que eu fiz?

**[14:09]** A gente tem todas as mazelas de desenvolvimento. Aqui fez já o Refresh Token. Então pronto, temos aqui a nossa renovação com a nossa aplicação de sessão e cookie funcionando.

---

← [Sessão e cookie - processo de login](../m05-jwt-em-clientes-backend/f428-m05-a04-sessao-e-cookie-processo-de-login.md) · [Sessão e cookie - logout](../m05-jwt-em-clientes-backend/f428-m05-a06-sessao-e-cookie-logout.md) →
