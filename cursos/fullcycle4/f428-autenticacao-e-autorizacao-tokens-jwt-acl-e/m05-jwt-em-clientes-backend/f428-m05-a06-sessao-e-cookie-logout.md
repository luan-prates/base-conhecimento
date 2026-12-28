---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes backend"
aula: 6
titulo: "Sessão e cookie - logout"
duracao: "04:10"
status: transcrita
conteudo_id: 15729
video_id: "21ff9bc3-ae2b-45b0-b693-c559e0cfe58e"
temas: []
---

# Sessão e cookie - logout

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes backend](f428-m05-jwt-em-clientes-backend.md)

← [Sessão e cookie - renovação dos tokens](../m05-jwt-em-clientes-backend/f428-m05-a05-sessao-e-cookie-renovacao-dos-tokens.md) · [Sessão stateless](../m05-jwt-em-clientes-backend/f428-m05-a07-sessao-stateless.md) →

## Transcrição

**[00:00]** E para finalizar a nossa sessão e cookie, a nossa parte da sessão e cookie, vamos para o logout. Nós já entendemos que o que garante a princípio que o usuário esteja autenticado é a sessão no servidor e o cookie no browser. Depois que o middle aqui da aplicação que vai verificar se o token de acesso é válido, se ele está expirado, enfim. Então para poder deslogar o usuário basta que a gente destrua a sessão. Vamos aqui para o browser. Uma vez que eu loguei, eu tenho a minha sessão bonitinha ali. Na verdade, é importante que a gente sempre fale de forma correta. Eu tenho o meu cookie que identifica a sessão no servidor.

**[00:45]** A gente vê até que ele mudou em relação ao que estava antes. Quando eu fizer o logout, eu olho aqui para o cookie e falo assim, poxa, mas o id do cookie, olhando finalzinho, não mudou. O cookie ainda continua, mas quem foi destruído foi a sessão lá no servidor. Se eu tentar fazer aqui um barra protected, ele vai me redirecionar para o login de novo. Está vendo? Eu continuo aqui com esse cara. Se eu fizer o login novamente, aí sim ele vai gerar lá uma outra sessão. E o ponto é que quando ele devolve a resposta aqui junto com o redirect, aí ele retorna um novo setCookie, que desencadeia com que o browser armazene esse cookie.

**[01:31]** Se eu quiser fazer um logout completo, tem aqui o resclearCookie, ao session, que na verdade ele está apenas abstraindo para a gente o setCookie. que na verdade ele está apenas abstraindo para a gente o setCook, o que vai acontecer agora? Por enquanto, quando lembrar, quando eu salvar a aplicação ele vai quebrar. Vamos fazer aqui o login novamente. Então eu tenho esse novo cookie aqui. Aí se eu faço logout, qual vai ser a resposta do browser? Ele vai falar assim, set cookie off session vazio.

**[02:20]** Isso aqui reverte ao, se a gente fosse manipular cookies de forma manual. Tem como a gente fazer isso de forma manual? Tem. Em cada linguagem você vai ter aí o seu objeto de cookie, eu pegando da própria... da própria estrutura, você vai passar o cookie bonitinho, tem como você fazer exatamente como está ali, off-session, igual a vazio, enfim, colocar o max-age, blá, blá, blá e tal. Mas aqui o browser vai acabar excluindo, porque o valor do cookie é vazio, então ele acaba fazendo a remoção total. Então, removi aqui, não tem problema nenhum. Perdi lá o meu access token e o meu refresh token.

**[03:09]** Agora, essa aqui é uma seção que se tivesse sendo administrada em arquivo, ele poderia excluir o arquivo ali e não teria mais. Agora, tem a questão do banco de dados. M, muitas vezes não se exclui a seção totalmente do banco, aí ficaria lá o token de acesso e o fresh token, aí você teria que ver políticas de como gerenciar isso, porque, enfim, se alguém conseguisse acesso ao banco ali, poderia continuar fazendo os testes aí com o access token e o fresh token, ao banco ali, poderia continuar fazendo os testes aí com o Access Token e o Fresh Token, porque a princípio eles não tem revocação eles tem a data de validade deles a data de expiração, eles continuam valendo enquanto o XP não tiver chegado lá na data limite, mas aí, aqui simplesmente a gente fecha aqui com o nosso logout e assim que seria uma aplicação sessão e cookie para administrar comunicando com a

---

← [Sessão e cookie - renovação dos tokens](../m05-jwt-em-clientes-backend/f428-m05-a05-sessao-e-cookie-renovacao-dos-tokens.md) · [Sessão stateless](../m05-jwt-em-clientes-backend/f428-m05-a07-sessao-stateless.md) →
