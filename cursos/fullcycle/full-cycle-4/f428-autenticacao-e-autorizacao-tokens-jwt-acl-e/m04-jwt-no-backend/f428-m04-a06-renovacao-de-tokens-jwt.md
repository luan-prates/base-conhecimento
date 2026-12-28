---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT no backend"
aula: 6
titulo: "Renovação de tokens JWT"
duracao: "19:36"
status: transcrita
conteudo_id: 15659
video_id: "b2cd2ff5-fda7-4190-9368-025035c91363"
temas: []
---

# Renovação de tokens JWT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT no backend](f428-m04-jwt-no-backend.md)

← [Expiração do token JWT](../m04-jwt-no-backend/f428-m04-a05-expiracao-do-token-jwt.md) · [Separação do erro de expiração do token](../m04-jwt-no-backend/f428-m04-a07-separacao-do-erro-de-expiracao-do-token.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre renovação de tokens JWT. Na última aula nós falamos sobre expiração. Vimos que em um cenário mais comum, um token JWT vai ter uma expiração, uma expiração pequena para que a gente tenha mais segurança. Se um atacante conseguir capturar o token, ele não vai conseguir usá-lo durante muito tempo. Ou talvez quando ele capturou, o token já tenha sido expirado. Mas o que acontece com o cliente idôneo que está fazendo a comunicação, é que uma vez que o token expirou, ele vai ter que fazer o login novamente? Não, nós podemos fazer a operação de renovação desse token, ou nós podemos chamar isso também de refresh token. A gente está escrevendo aqui, né? RefreshToken. Na verdade, eu estou até escrevendo aqui, né?

**[00:47]** RefreshToken. Que é a geração de um novo token para que a gente tenha mais tempo de expiração para poder continuar utilizando a API. Então, vamos modelar como que seria a requisição. Como que seria a requisição? Vou ter um post para http://localhost na porta 3000, refresh token, ou qualquer nome que a gente quiser. Aí nós podemos passar o token de acesso como referência. Posso passar dessa forma. Ou pode-se passar no Borrow também.

**[01:35]** E aqui já vai uma dica muito importante. Em ambiente de desenvolvimento Usamos o HTTP, não tem problema nenhum Mas em produção O HTTPS é padrão Porque senão Todo Todo o texto aqui do HTTP Ele é Interceptado e visto por qualquer Atacante no meio Fazendo o ataque em Man in the Mirror. E aí a gente está, de fato, lascado, podemos dizer assim. Então sempre usar HTTPS, mas eu posso usar o token dessa forma ou dessa forma. Você já entendeu a questão, mas aqui tem um problema, que às vezes alguns sistemas podem usar e é um risco, tudo é questão de risco.

**[02:29]** A gente pode falar assim que na vida você faz as suas escolhas com base nos riscos, você faz uma aquisição, uma escolha, uma decisão com base no risco de você se prejudicar. E aqui no caso do sistema, com o JWT, vai ser a mesma coisa. Se nós estivermos utilizando o token de acesso para que ele seja o escopo da renovação, então imaginando que esse token tem o tempo de expiração que a gente determinou, 5 minutos, e pegando o caso de um front-end, o front-end não vai poder esperar os 5 minutos para poder fazer a renovação.

**[03:19]** Ele vai ter que fazer a renovação seria pelo menos importante no 4 minutos e 30, para ele ter 30 segundos para poder fazer essa renovação. Aí sim ele pode fazer a operação, renovar eu tenho mais 5 minutos de novo, então antes do tempo de expiração eu faço essa renovação. Mas veja só, se eu tenho um sistema e eu quero manter o usuário de expiração eu faço essa renovação, mas veja só se eu tenho um sistema e eu quero manter o usuário mais tempo logado aqui eu não consigo porque se o usuário passar na verdade ele pode até deixar a aba aberta, mas se ele fechou a aba ali do browser e ficou 10 minutos fora quando ele voltar novamente, ele tem que fazer o login às vezes pode ser o cenário mas também isso aqui envolve mais o risco que se você está usando o token de acesso para ele ser o escopo da renovação então se um atacante capturar o access token ele pode renovar isso indefinidamente, veja só a gente está trabalhando de forma totalmente stateless.

**[04:30]** Eu não estou armazenando esse token em lugar nenhum. Então, como que eu bloqueio esse cara? Uma vez que eu tenho ali a minha chave secreta, só se eu mudasse essa chave secreta ou bloqueasse o usuário para poder estancar a sangria. Então, percebe o que é a questão do risco? É isso que eu quero esclarecer. Eu posso ter um cenário que eu posso usar o próprio token de acesso para ele ir fazendo a renovação, mas desde que você saiba das questões que vão ter. Não tem nada de errado nisso. Mas o que normalmente vai acontecer é que na hora que eu faço aqui o meu login, eu tenho o token de acesso que tem um tempo de vida um pouco menor e o refresh token, que vai ser um outro token JWT, que vai ter um tempo de vida maior, que esse sim vai ser usado somente para a operação de refresh token.

**[05:28]** Porque aí, fazendo essa separação, se um atacante pegar o token de acesso, ele não vai conseguir renovar, ele vai ficar ali só até o tempo de expiração, se já não tiver expirado. E aí, esse refresh token, nós fazemos uma proteção maior nele. Podemos até fazer uma lista desses tokens quando o usuário fizer um logout, eu coloco ele numa lista de tokens que não podem ser utilizados, mas para poder fazer a renovação e tem várias outras estratégias para permitir a renovação. Então essa separação entre token de acesso e Refresh Token traz mais segurança para as nossas aplicações. Então vamos fazer aqui a implementação disso. Como que vai ser? Será que eu deixei esses comentários aqui, né?

**[06:16]** A gente falando até de vida. Eu vou fazer aqui a duplicação desse generate accessoken, já que a gente já tem esse código. Então, eu tenho o Refresh Token. Agora fica mais fácil, porque a gente já tem o código. Então, o Refresh Token pode ter também no payload as informações idênticas do Access Token e pode ter outras informações pertinentes. Aí é você que escolhe com base na sua necessidade. Também nós vamos usar uma chave secreta. Eu posso criar uma chave secreta diferente para o Refresh Token e outra para o Access Token também, uma outra forma de trabalhar. Mas o tempo de expiração agora, nós temos que ter ciência que é diferente para os dois. Então aqui eu vou ter o JWT access token expired in e o refresh token expired in. Aqui eu posso colocar, por exemplo, 10 horas, 7 dias ou algo que eu quiser.

**[07:30]** E isso aqui que vamos considerar que em uma aplicação convencional com sessão em cookie que mantém ali o tempo de vida do cookie, o tempo de vida do Refresh Token que vai garantir que a gente tenha renovação desse token sempre. E aí quando eu renovo também vem o par, eu gero também o novo RefreshToken que a gente vai ver daqui a pouco. Então está aqui o RefreshToken, aí o que eu for gerar aqui, eu vou falar que eu tenho um access token, que é uma string, e refresh token, também que é uma string. aqui o meu accessToken e o meu refreshToken, que a diferença exatamente vai ser o tempo de vida entre eles, né?

**[08:33]** E que eu passo o usuário também da mesma forma. Então, no final das contas, a gente retorna accessToken, vai ser o accessToken, e o refreshToken vai ser o refresh token, refresh token vai ser o refresh token. Ótimo. Então, já fizemos essa parte aqui, tudo ok. Então, agora, deixa eu ver se eu estou rodando a minha aplicação, quando eu fizer o login, o que que faltou? Ah, já sei Eu me apressei aqui, né? Aqui vai ser isso E aqui vai ser isso Porque eu não dei o nome da variável Aí o valor ficou indefinido ali E a biblioteca fez a validação. É importante também a biblioteca fazer essa validação, se passa um tempo de expira eu posso retornar apenas esses tokens.

**[09:49]** Então, fazendo login novamente, estão aí os meus dois tokens. Então pegando aqui o refreshToken, por algum motivo, acho que eu colei, abriu alguma coisa que não devia aqui da Microsoft, mas olha só, aqui ele tem um tempo bem maior porque o outro é só um minuto. Então como que seria essa operação de RefreshToken. Primeiro, vamos fazer a verificação do RefreshToken, então vou criar um outro método estático aqui. Então, Verify RefreshToken eu coloquei...

**[10:43]** Ah, está certo. Então eu passo aqui, até coloquei esse sub, depois a gente vai falar disso. Deixa eu tirar esse sub daqui, esse sub a gente nem tem ele ainda no momento. Então aqui eu só passo o token, mas depois a gente pode já fazer a separação de uma chave secreta, isso pode trazer mais segurança também, então o método já organiza isso aqui para a gente. Então agora, vamos fazer, eu posso fazer aqui um async refresh token recebendo o refresh token, se eu colocar, vou colocar somente token aqui, Acho que é bom colocar refresh token. Exatamente em Zip.

**[11:46]** Aqui eu estou recebendo o refresh token. Aí nós podemos fazer a verificação. Então, eu vou colocar um try catch para fazer o authentication service e verificar refresh token passando FreshToken. A gente já sabe que isso aqui retorna o payload. Beleza. Então, se não der erro, a gente pode até fazer uma consulta do usuário. Vai, sei lá, que o usuário não existe, foi desativado ou algo do tipo. Eu posso fazer aqui um find one, where. Aqui eu não tenho o ID dele, a gente vai falar disso depois.

**[12:35]** Eu vou deixar essa consulta aqui comentada. Se eu não tiver o usuário, aí eu posso até lançar um erro aqui de not found, vou colocar só para que a gente não esqueça. Beleza, isso aqui eu vou deixar comentado. Certo? Então quando eu estou fazendo refresh token, eu gero essa nova duplinha aqui de novo. Então eu vou copiar esse trecho para cá. Aí aqui eu coloco catch, error. Se acontecer aqui, vai ser um... Vou pegar aqui, errors. Invalid.

**[13:26]** Refresh token. Aí aqui, refresh token aqui refresh token e aqui refresh token aí eu posso passar aqui esse erro e aconteceu um erro ali eu passo a causa dele para poder... na verdade aqui é ele só, é o e, e eu tenho que importar isso aqui. Aqui eu não tenho usuário, poderia pelo menos consultar o usuário por e-mail, né? Vou fazer isso aqui, senão vai quebrar aqui os dois métodos. Vamos deixar aqui por enquanto por e-mail. Melhor, payload e-mail.

**[14:19]** Ok. Agora aqui o problema é o nome, né? Da variável, porque... eu vou colocar assim, doRefreshToken... aí aqui é... new, vou colocar assim, new, aqui new aqui para não ter colisão de variável... aí pronto, aqui eu passei o usuário. Ele está falando que pode não existir, porque o findOne pode retornar no. Então aqui vem o new access token, new refresh token. Ok, o método foi pequeno, mas deu um certo trabalhinho para poder criar. Então agora aqui eu faço um app post barra refresh traz token.

**[15:15]** Posso até copiar isso aqui, na verdade. Aqui eu já tenho o meu authentication service, e aí a questão é como que eu vou passar esse token. Eu posso deixar de várias formas, posso passar no authorization, ou posso passar no BORI. Tanto faz, você vai pegar aplicações que têm essa variedade. Vamos fazer de forma diversa porque acho que vai ficar melhor, porque a gente pode ir entendendo variações de como as coisas vão acontecer. Então a gente pode colocar assim, olha só.

**[16:06]** Token vai ser igual, posso pegar de hackbore.token ou de hackheadersauthorization, interrogação, replace, aí eu coloco aquele barrier espaço mais vazio. Vai ser de uma forma ou de outra. Nós podemos já fazer aquela verificação aqui com next, fazendo um new token not provided, já fizemos isso, agora fica mais fácil, retorno aqui para não continuar o processamento.

**[16:53]** Beleza. Então agora eu peguei o meu serviço de autenticação, faço um do refresh token, passando o meu token. Posso até chamar ele aqui de freshToken. E aí a mesma história, ele gero aqui os meus dois tokens, agora eu posso passar esse camaradinha aqui, aqui primeiro. Vamos passar no authorization barrier.

**[17:42]** Consegui gerar uma nova turminha. Então aqui, como ele tem um tempo de vida grande, eu não preciso me preocupar. Application JSON. Aí a gente definiu ele como foi como token, né? Aqui seria interessante, na verdade, colocar refresh token. Então eu passo aqui, refresh token, mais o valor. Não tem problema nenhum passar isso aqui no borrower. Aqui é a operação, eu não tenho mais nada para passar, eu passo o próprio token. Uma vez que você está usando o HTTPS, está seguro, porque toda a comunicação é criptografada.

**[18:29]** Então eu tenho aqui a nova geração. Então você tem lá o seu front-end, passa-se, você tem ali um minuto aqui no caso, 5 minutos, quatro minutos, quatro minutos e trinta, você pega o Refresh Token e reúsa para poder renovar. Aí vem uma nova dupla, você armazena, a gente vai conversar sobre isso ainda, mas o CERN é exatamente esse. Então, isso aqui é muito esclarecedor para entender como que é a dinâmica, porque nós temos que manter uma experiência legal para o usuário, para que ele continue autenticado, sem ter que fazer o login novamente. Pode ser que alguma aplicação muito específica, você não queira fazer esse refresh token, mas é assim que a gente faz.

**[19:16]** A questão depois vai ser o armazenamento e como a gente vai lidar com isso. O armazenamento também envolve preocupações, porque você pode expor o seu token principalmente no browser, a gente vai falar disso depois, mas não é o momento agora, é só o momento da gente saber mesmo desse Refresh Token

---

← [Expiração do token JWT](../m04-jwt-no-backend/f428-m04-a05-expiracao-do-token-jwt.md) · [Separação do erro de expiração do token](../m04-jwt-no-backend/f428-m04-a07-separacao-do-erro-de-expiracao-do-token.md) →
