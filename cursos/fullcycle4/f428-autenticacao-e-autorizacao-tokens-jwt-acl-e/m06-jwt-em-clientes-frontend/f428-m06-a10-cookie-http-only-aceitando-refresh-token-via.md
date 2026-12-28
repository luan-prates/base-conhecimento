---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 10
titulo: "Cookie http only - aceitando refresh token via cookie"
duracao: "03:41"
status: transcrita
conteudo_id: 15740
video_id: "46a02e3a-50af-40fe-937f-6faa4fbed315"
temas: []
---

# Cookie http only - aceitando refresh token via cookie

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Cookie http only - aceitando access token via cookie](../m06-jwt-em-clientes-frontend/f428-m06-a09-cookie-http-only-aceitando-access-token-via-cookie.md) · [Cookie http only - login no front-end](../m06-jwt-em-clientes-frontend/f428-m06-a11-cookie-http-only-login-no-front-end.md) →

## Transcrição

**[00:00]** Uma vez que nós estamos aceitando o token de acesso via cookie, nós vamos fazer a mesma transformação também para o refresh token. Então, eu já tenho o cookie parciado, entre aspas. Eu já posso fazer a mudança aqui. Eu tento pegar o refresh token do BORI, do AUTHORIZATION BEARER ou do POOK. Então, é assim no estilo QMLCASE, cuidado para não errar. Daqui para baixo não vai mudar nada, exceto que nós temos que gerar a nova duplinha de novo. exceto que nós temos que gerar a nova duplinha de novo.

**[00:51]** Depois que eu fiz a geração dos tokens, antes de fazer o envio do JSON, eu uso as duas funções mais uma vez. Está vendo como as funções ajudaram? Porque senão a gente ia ter que ficar replicando o código e ficar bem feio. Então só foram acrescentadas duas linhas. Vamos fazer aqui o npm rundev. Então, temos aqui o login, pegar aqui o refrashtore. Na verdade nem precisa se pegar, a gente tem que lembrar pela política que a própria extensão já trabalha com o cookies, então se eu tentar fazer um post refresh, aí, eu achei que eu tinha escrito access com um C só.

**[01:50]** Aí consigo fazer aqui a renovação. Então, a gente já vê que a vantagem de usar esse HTTP only é de não ter que passar. Mas nem tudo é tão simples assim. Às vezes você pode ter... A gente vem falando de risco, né? Isso vale de forma geral para qualquer coisa que você vai fazer, não somente programação, enfim, para a vida. Se você tem algo que é muito flexível, isso tende a ter menos segurança. Tende, né? A gente tem que falar tende. Uma regra, porque quando você aplica a programação, não significa necessariamente que é. Mas quando você quer mais segurança, tem menos flexibilidade e mais burocracia. O cookie, por ser, já ter sido visado e atacado de várias formas ao longo dos anos da web, os browsers foram implementando várias políticas ali por trás, tem essas opções que ajudam a fazer o cookie mais seguro, mas os browsers atualizados e tudo mais têm políticas de seguranças melhores.

**[02:59]** Então, essa flexibilidade, a gente já vai pensando que existe a vulnerabilidade do CSRF Token que a gente vai ter que lidar depois. Se você implementar um HTTP only, achando lindo e maravilhoso, está tudo seguro, você até faz alguns testes lá no... ah, não estou conseguindo acessar o cookie, mas um outro atacante consegue, porque se você envia o cookie de forma automática, você pode forçar uma operação não autorizada pelo usuário. Já vá pensando nisso. Mas pronto, já fizemos aqui a nossa implementação.

---

← [Cookie http only - aceitando access token via cookie](../m06-jwt-em-clientes-frontend/f428-m06-a09-cookie-http-only-aceitando-access-token-via-cookie.md) · [Cookie http only - login no front-end](../m06-jwt-em-clientes-frontend/f428-m06-a11-cookie-http-only-login-no-front-end.md) →
