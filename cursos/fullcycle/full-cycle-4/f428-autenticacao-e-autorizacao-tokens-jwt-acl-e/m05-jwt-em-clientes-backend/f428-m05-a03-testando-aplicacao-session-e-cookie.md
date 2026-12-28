---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes backend"
aula: 3
titulo: "Testando aplicação session e cookie"
duracao: "06:36"
status: transcrita
conteudo_id: 15726
video_id: "1795f2c6-bfee-40f7-b080-84a150c3883d"
temas: []
---

# Testando aplicação session e cookie

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes backend](f428-m05-jwt-em-clientes-backend.md)

← [Overview de aplicação sessão e cookie](../m05-jwt-em-clientes-backend/f428-m05-a02-overview-de-aplicacao-sessao-e-cookie.md) · [Sessão e cookie - processo de login](../m05-jwt-em-clientes-backend/f428-m05-a04-sessao-e-cookie-processo-de-login.md) →

## Transcrição

**[00:00]** Esse aqui é um exemplo de uma aplicação Sessão e Cookie que vai usar a nossa autenticação lá da outra API. Então, são duas aplicações diferentes se comunicando. Já tem um formulário aqui de login bem fácil para a gente poder testar. Eu quero que você observe o network que vai aparecer daqui a pouco, mas logo de cara aqui em Application Cookie, eu já tenho um cookie da autenticação, que obviamente a informação do cookie aqui é assinada, mas eu não tenho lá na seção os tokens ainda. A área protegida dessa aplicação é o barra Protected, e ele vai redirecionar para o login de volta. Olha só. de volta, olha só, somente quando eu autenticar que vai estar de fato apto a acessar o protected, então eu vou fazer aqui o login. Ele vai fazer um response redirect com 302, mas ele retorna mais uma vez aqui o offSession, que é o nome do nosso cookie de autenticação.

**[01:07]** E a gente consegue vê-lo aqui. Criar um cookie com as informações corretas para o seu contexto é muito importante. para o seu contexto é muito importante. Esse cookie está criado com o HTTP only, que é esse cara aqui. Então, nem via JavaScript eu consigo acessar. Se alguém tentar fazer um ataque de XSS, que a gente vai ver depois, ele não vai conseguir pegar. Ele somente é enviado quando for feito novas chamadas aqui por esse mesmo endereço lá para o servidor. E também nós temos o sameSite que define se esse cookie pode ser enviado para terceiros, o strict é a mais restritiva de todas. Então, esse cookie só pode ser enviado para esse mesmo domínio.

**[02:14]** Se alguém tentar fazer aqui algum ataque, não vai conseguir capturar esse cookie de forma nenhuma, a não ser que ele pegue aqui dessa forma como a gente está fazendo. Então, essas seriam as mínimas informações corretas. O security teria que estar marcado também, mas nós não estamos trabalhando com HTTPS aqui em desenvolvimento, mas em produção seria importante. Então pronto, já estamos autenticados com esse cookie. Vamos dar uma olhada como que está aqui a nossa aplicação. Eu fiz uma mudança, pegando toda aquela parte que a gente tinha para não confundir com esses clients back-end. Então, toda a nossa aplicação agora está em off-server.

**[03:01]** Só o lib que eu deixei aqui fora, que tem o nosso serviço http, que está fazendo as chamadas para a nossa aplicação. Então, aqui no package.json, eu tenho a mudança do dev, que agora está off-server, e para poder rodar essa nova aplicação que está rodando na porta 3001, faz um node.mo apenas apontando para o outro arquivo. Inclusive, eu até adicionei aqui um arquivo de testes, se você quiser rodar testes do arquivo que eu não vou mostrar agora. Inclusive são testes usando apenas o próprio Node, que é o novo TestRunner, se você se interessar. Mas o que é mais importante é a configuração de cookies que eu quero falar a princípio. É uma aplicação apenas de 137 linhas, muito pequena, usa os mesmos princípios da outra, mas ela está usando o Express Session, que é uma lib separada para fazer o Express lidar com sessão eCook.

**[04:00]** Então essa lib tem que ser instalada aqui em Dependence e a tipagem dela é separada também. A configuração da sessão é feita no middleware. Então a gente passa esse session que foi importado aqui, qual é o nome da sessão, que vai ser o nome do cookie que vai ficar gravado lá no browser. É importante que esse cookie é assinado. A gente vai armazenar lá na seção que está no servidor o access token e o refresh token, mas aqui é apenas um ID assinado. Se alguém tentar fazer qualquer mudança, etc., o servidor não vai conseguir validar logo de cara porque eu tenho a chave secreta, aquele mesmo princípio que a gente tem com os tokens JWT.

**[04:49]** Eu tenho a chave secreta aqui que está assinando ali o... Não é um JWT, né? Estou fazendo apenas uma criptografia para poder assinar o conteúdo do cookie que está lá, mas no conteúdo não tem esses tokens. do cookie que está lá, mas no conteúdo não tem esses tokens. Eu tenho a informação para não fazer esse session ser salvo automaticamente, porque a gente pode fazer mudanças nele, e aí ele já salva quando eu vou devolver a resposta HTTP, eu quero fazer o salvamento manual, mas quando eu tiver uma nova chamada aqui, eu posso ir renovando o tempo de vida do cookie, porque ele tem um tempo de vida aqui de 7 dias. Aí aqui é a informação se ele é seguro ou não, se tiver um Node.env production. Em tese, eu estaria rodando HTTP.

**[05:38]** Aqui o max-age, que a gente coloca... Coloquei multiplicado para que fique fácil fazer mudanças, e o same site strict, que o KUK só pode ser enviado para o mesmo domínio, isso aqui garante mais segurança para a nossa aplicação. Aí tem aqui o log e request, que eu aproveitei lá da lib, aí tem o midor, que vai garantir que nós estejamos autenticados, eu não vou mostrar ele aqui agora, mas é aqui que eu vejo se a sessão está ok. Aí, se eu tiver o access token, inclusive aqui eu já faço o refresh token, vou mostrar isso depois, então isso aqui é legal. Então aqui é o meu formulário de login, tem a parte do get do login que mostra um formulário, muito simples, e a parte que faz aqui o salvamento da sessão, tem a parte protegida e o logout.

**[06:25]** Nós vamos ver isso nas próximas aulas, tá? Mas esse aqui é um exemplo de uma aplicação que poderia ser cliente da nossa aplicação. Isso é um cenário muito comum.

---

← [Overview de aplicação sessão e cookie](../m05-jwt-em-clientes-backend/f428-m05-a02-overview-de-aplicacao-sessao-e-cookie.md) · [Sessão e cookie - processo de login](../m05-jwt-em-clientes-backend/f428-m05-a04-sessao-e-cookie-processo-de-login.md) →
