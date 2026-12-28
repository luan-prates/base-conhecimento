---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 8
titulo: "Cookie http only - criação do cookie pelo backend"
duracao: "05:51"
status: transcrita
conteudo_id: 15738
video_id: "2aeb6f60-137e-445f-bb15-20cedd1c5db9"
temas: []
---

# Cookie http only - criação do cookie pelo backend

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Explicação sobre as opções de criação de cookies](../m06-jwt-em-clientes-frontend/f428-m06-a07-explicacao-sobre-as-opcoes-de-criacao-de-cookies.md) · [Cookie http only - aceitando access token via cookie](../m06-jwt-em-clientes-frontend/f428-m06-a09-cookie-http-only-aceitando-access-token-via-cookie.md) →

## Transcrição

**[00:00]** Vamos fazer a mudança na API de autenticação para que ela gere os cookies como eu expliquei na última aula. Aí para que a gente vá organizando a aplicação de uma forma melhor, eu separei aqui a parte do login e de refresh token no novo arquivo. Então peguei aqui a barra login e refresh token, coloquei aqui no alphouter, então é a mesma coisa, porém está no arquivo aqui dentro da pasta de router, né, e coloquei aqui esse roteamento, inclusive aqui em cima não preciso mais desse serviço. E agora nós podemos criar aqui o nosso cookie no login. Como o cookie são várias configurações e a gente tem que fazer isso para access token eToken, podemos fazer uma função que vai ficar mais dividida.

**[00:47]** Então, vou fazer aqui um generateAccessToken hook. Para criar o hook, nós vamos precisar da resposta HTTP e do valor do token. Vai ser uma string. Esse response é bom colocar a tipagem dele aqui para que a gente tenha auto-complete mais confiança. Então aqui vem res cookie. Passo o nome do cookie. Eu vou utilizar o estilo KML case, como eu estou fazendo para o local storage. Aí eu passo o nome do cookie, vou utilizar o estilo KMLCase, como estou fazendo para o local storage, aí eu passo o valor e agora vem a hora das configurações. A gente tem aqui um aranhado de configurações.

**[01:33]** Primeira coisa, HTTP only como true, como nós já falamos. A parte do security tem que colocar para dois tipos de ambientes, em desenvolvimento, a não ser que a gente queira testar com o HTTPS, mas é bom deixar que pelo menos essa variável de ambiente Node-Env, para ver se o valor dela é production, para poder ativar o secure, porque se eu colocar true, o browser já não vai aceitar. O same site não pode ser strict, ele tem que ser none, porque eu estou rodando a aplicação localhost na porta 5.173 e vou fazer uma request para localhost na porta 3000, Então eu não posso ter o nonia que ele desabilita, que faz com que eu permita fazer esse envio entre dois sites.

**[02:32]** Por isso, aí o browser vai exigir que o Sequeiro seja igual a true. Após colocar aqui o max age de... A gente está com um minuto, né? Então aqui vai ser 60 mil segundos, que é o tempo de vida do token, posso colocar o mesmo tempo de vida, e o path com barra. Isso significa que esse cookie vai ser enviado para todos os endereços que eu tiver na minha API. Maravilha. Então vou pegar aqui e fazer para o refresh. Então, aqui eu mudo para refresh token e aqui também.

**[03:25]** Mesma coisa, http only, secure no gem for production, same site Aqui já são 7 dias Se não me engano, acho que são 6 milhões, alguma coisa 6 milhões É exatamente isso aqui que a IA está me apontando vou colocar aqui 7 dias e aqui que está o ponto eu não preciso ficar enviando esse Refresh Token sempre, se eu deixar a path barra, ele vai ser enviado qual que é o endereço que eu preciso de fato receber esse Refresh Token então já estou adiantando aqui de fato receber esse Refresh Token. Então, já estou adiantando aqui. É o barra Refresh Token, então a gente vai colocar o mesmo endereço.

**[04:15]** O domain não precisa ser preenchido, ele vai ser omitido. O browser já vai entender que, como sou eu, localhost na porta 3000, ele vai colocar o domain como localhost, ou colocaria o domain como o domain real da aplicação quando ela estiver rodando em produção. Então o que eu vou fazer aqui agora? Depois que eu tenho os tokens na mão, eu faço, passo aqui o accessToken e passo o refreshToken. tá? a gente vai fazer isso depois para o refresh token mesmo, mas não precisa fazer isso agora então vamos abrir aqui a aplicação npm run dev e vamos fazer a nossa chamada aqui para o login então ele vai retornar o header set cookie com os dois cookies aqui para o login. Então ele vai retornar o headerSetCookie com os dois cookies. Aqui começa o RefreshToken.

**[05:09]** AccessToken, RefreshToken. Beleza. Então, com isso aqui feito, nós já temos os tokens sendo criados. Vamos verificar as opções. Está vendo que é o path, é barra refresh token, mas tem aqui o max age com o path, o expire, aquilo coloca quando ele vai expirar, http only, same site, none e non secure, porque senão ele vai exigir o https. Então nós estamos fazendo aqui a criação do token.

---

← [Explicação sobre as opções de criação de cookies](../m06-jwt-em-clientes-frontend/f428-m06-a07-explicacao-sobre-as-opcoes-de-criacao-de-cookies.md) · [Cookie http only - aceitando access token via cookie](../m06-jwt-em-clientes-frontend/f428-m06-a09-cookie-http-only-aceitando-access-token-via-cookie.md) →
